# HSBC Direct Proprietary run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md](HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `hsbc_direct_proprietary` (main run, 373 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [hsbc_direct_proprietary](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-354508f78a` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-026732](#tc-026732), [TC-026762](#tc-026762), [TC-026670](#tc-026670), [TC-026792](#tc-026792), [TC-027083](#tc-027083), [TC-027085](#tc-027085), [TC-026881](#tc-026881), [TC-026894](#tc-026894), [TC-026659](#tc-026659), [TC-026686](#tc-026686), [TC-026690](#tc-026690), [TC-026782](#tc-026782), [TC-026671](#tc-026671), [TC-026951](#tc-026951), [TC-026978](#tc-026978) |
| AI result | FAIL 15 |
| Readiness | 15 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (373 test cases, 663 test data files: FAIL 372 · BLOCKED 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `hsbc_direct_proprietary:main:20261130-171729-a8a385`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (373 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 22 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 103 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 269 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 80 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 136 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 22 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 0 | **fixed** |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 372 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 0 | **fixed** |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 50 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 373 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 31 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 68 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 8 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 10 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 6 | fewer |

New in this run: **D-16**. Gone: D-13, I-04, Q-02, Q-04.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,231 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 98 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 791 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 440 |
| D-16 | `FIELD_12` | awaiting_client_value | D-16 (kept) | 98 |

## Defects in this sheet

**In the run** = test cases of the whole run (373) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 80 | 3 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 103 | 8 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 22 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 372 | 15 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 269 | 7 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 31 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed](#d7) | 10 | 1 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (10 test cases)) | Medium |
| [8. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d8) | 373 | 15 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [9. Expiry format for stored credentials (entry mode 10) not stated](#d9) | 68 | 3 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [10. Totals Request device versions are generated placeholders](#d10) | 50 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [11. Totals: Authorization Only (AO) bucket after the flow](#d11) | 8 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [12. Expected Response Code not stated for a step, or several codes accepted](#d12) | 136 | 3 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [13. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d13) | 6 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [14. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d14) | 22 | 3 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (80 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 80 test cases of the run with this defect (click to expand)</summary>

[TC-026732](#tc-026732), [TC-026733](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L68), [TC-026734](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L69), [TC-026735](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L70), [TC-026740](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L74), [TC-026741](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L75), [TC-026742](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L76), [TC-026743](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L77), [TC-026744](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L78), [TC-026745](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L79), [TC-026746](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L80), [TC-026747](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L81), [TC-026762](#tc-026762), [TC-026763](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L95), [TC-026764](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L96), [TC-026765](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L97), [TC-026770](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L101), [TC-026771](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L102), [TC-026772](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L103), [TC-026773](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L104), [TC-026774](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L105), [TC-026775](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L106), [TC-026776](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L107), [TC-026777](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L108), [TC-026792](#tc-026792), [TC-026793](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L122), [TC-026794](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L123), [TC-026795](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L124), [TC-026798](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L127), [TC-026799](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L128), [TC-026800](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L129), [TC-026801](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L130), [TC-026802](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L131), [TC-026803](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L132), [TC-026804](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L133), [TC-026805](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L134), [TC-026842](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L166), [TC-026844](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L168), [TC-026845](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L169), [TC-026846](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L170), [TC-026847](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L171), [TC-026849](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L173), [TC-026850](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L174), [TC-026851](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L175), [TC-026852](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L176), [TC-026853](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L177), [TC-026854](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L178), [TC-026859](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L181), [TC-026860](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L182), [TC-026861](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L183), [TC-026862](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L184), [TC-026864](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L186), [TC-026865](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L187), [TC-026866](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L188), [TC-026867](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L189), [TC-026868](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L190), [TC-026869](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L191), [TC-026903](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L220), [TC-026904](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L221), [TC-026916](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L231), [TC-026917](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L232), [TC-026929](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L242), [TC-026930](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L243), [TC-026991](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L294), [TC-026992](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L295), [TC-026993](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L296), [TC-026994](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L297), [TC-026995](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L298), [TC-027000](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L301), [TC-027001](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L302), [TC-027002](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L303), [TC-027003](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L304), [TC-027004](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L305), [TC-027009](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L308), [TC-027010](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L309), [TC-027011](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L310), [TC-027012](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L311), [TC-027013](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L312), [TC-027060](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L343), [TC-027063](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L345)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026732](#tc-026732) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026732.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json), [TD-TC-026732.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json) |
| [TC-026762](#tc-026762) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026762.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json), [TD-TC-026762.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json) |
| [TC-026792](#tc-026792) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026792.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json), [TD-TC-026792.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026732 | 2 | [TD-TC-026732.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0930` | Card Discretionary Block Data is not valid |
| TC-026762 | 2 | [TD-TC-026762.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0527` | Card Discretionary Block Data is not valid |
| TC-026792 | 2 | [TD-TC-026792.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0230` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `3009` - the expiry as YYMM (the original's MMYY `0930` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Note: test_data_meta/TD-TC-026732.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0930' (September 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3009'; the file repeats '0930', which read as YYMM is month '30' - not a valid month.
- Note: test_data_meta/TD-TC-026762.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0527' (May 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2705'; the file repeats '0527', which read as YYMM is month '27' - not a valid month.
- Note: test_data_meta/TD-TC-026792.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0230' (February 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3002'; the file repeats '0230', which read as YYMM is month '30' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-026732](#tc-026732), step 2, `TD-TC-026732.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0930",
// expected
"CardDiscretionaryBlockData": "3009",  // INFO: the wire message sends AccountNumber '=' this value: 5569052975148746=0930; D-16: expiry as YYMM - the original's MMYY 0930 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (103 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 103 test cases of the run with this defect (click to expand)</summary>

[TC-026670](#tc-026670), [TC-026671](#tc-026671), [TC-026672](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L13), [TC-026673](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L14), [TC-026680](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L20), [TC-026681](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L21), [TC-026691](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L30), [TC-026702](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L40), [TC-026703](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L41), [TC-026704](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L42), [TC-026705](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L43), [TC-026712](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L49), [TC-026713](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L50), [TC-026732](#tc-026732), [TC-026733](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L68), [TC-026734](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L69), [TC-026735](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L70), [TC-026742](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L76), [TC-026743](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L77), [TC-026762](#tc-026762), [TC-026763](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L95), [TC-026764](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L96), [TC-026765](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L97), [TC-026772](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L103), [TC-026773](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L104), [TC-026792](#tc-026792), [TC-026793](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L122), [TC-026794](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L123), [TC-026795](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L124), [TC-026800](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L129), [TC-026801](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L130), [TC-026822](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L148), [TC-026823](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L149), [TC-026824](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L150), [TC-026825](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L151), [TC-026832](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L157), [TC-026833](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L158), [TC-026844](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L168), [TC-026845](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L169), [TC-026846](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L170), [TC-026847](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L171), [TC-026851](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L175), [TC-026852](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L176), [TC-026859](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L181), [TC-026860](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L182), [TC-026861](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L183), [TC-026862](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L184), [TC-026866](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L188), [TC-026867](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L189), [TC-026874](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L195), [TC-026875](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L196), [TC-026884](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L204), [TC-026887](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L206), [TC-026888](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L207), [TC-026897](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L215), [TC-026900](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L217), [TC-026901](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L218), [TC-026910](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L226), [TC-026913](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L228), [TC-026914](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L229), [TC-026923](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L237), [TC-026926](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L239), [TC-026927](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L240), [TC-026935](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L248), [TC-026938](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L250), [TC-026939](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L251), [TC-026948](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L259), [TC-026951](#tc-026951), [TC-026952](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L262), [TC-026957](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L266), [TC-026959](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L267), [TC-026960](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L268), [TC-026961](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L269), [TC-026962](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L270), [TC-026964](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L272), [TC-026965](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L273), [TC-026969](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L277), [TC-026973](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L280), [TC-026974](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L281), [TC-026976](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L283), [TC-026982](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L287), [TC-026983](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L288), [TC-026985](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L290), [TC-026991](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L294), [TC-026992](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L295), [TC-026994](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L297), [TC-027000](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L301), [TC-027001](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L302), [TC-027003](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L304), [TC-027009](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L308), [TC-027010](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L309), [TC-027012](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L311), [TC-027017](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L315), [TC-027018](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L316), [TC-027020](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L318), [TC-027054](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L339), [TC-027057](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L341), [TC-027060](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L343), [TC-027063](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L345), [TC-027066](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L347), [TC-027083](#tc-027083), [TC-027084](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L359), [TC-027085](#tc-027085)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026732](#tc-026732) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026732.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json), [TD-TC-026732.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json) |
| [TC-026762](#tc-026762) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026762.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json), [TD-TC-026762.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json) |
| [TC-026670](#tc-026670) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L11)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026670.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json), [TD-TC-026670.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json) |
| [TC-026792](#tc-026792) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026792.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json), [TD-TC-026792.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json) |
| [TC-027083](#tc-027083) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-027083.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json) |
| [TC-027085](#tc-027085) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-027085.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json) |
| [TC-026671](#tc-026671) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L12)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-026671.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step1.purchase.json), [TD-TC-026671.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json) |
| [TC-026951](#tc-026951) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L261)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-026951.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step1.moto-auth-only.json), [TD-TC-026951.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026732 | 1 | [TD-TC-026732.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026732 | 2 | [TD-TC-026732.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026762 | 1 | [TD-TC-026762.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026762 | 2 | [TD-TC-026762.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026670 | 1 | [TD-TC-026670.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026670 | 2 | [TD-TC-026670.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026792 | 1 | [TD-TC-026792.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026792 | 1 | [TD-TC-026792.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-026792 | 2 | [TD-TC-026792.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026792 | 2 | [TD-TC-026792.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-027083 | 1 | [TD-TC-027083.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L10) → `Standard Message Data Segment → PromptCode` | `7050` | Prompt Code is not valid |
| TC-027083 | 1 | [TD-TC-027083.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-027083 | 1 | [TD-TC-027083.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-027085 | 1 | [TD-TC-027085.json line 24](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json#L24) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-026671 | 1 | [TD-TC-026671.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026671 | 2 | [TD-TC-026671.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026951 | 1 | [TD-TC-026951.step1.moto-auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step1.moto-auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `B050` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E.
- Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.
- Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- 021
- A value that meets: Transaction Type 'B' = Mail/Phone Authorization Only; Card Type '050' = see Appendix E.

### Why this is a defect

- '0050' has Card Type '050', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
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
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." ([ATL105 text line 30379](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30379))
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "B Mail/Phone Authorization Only Mail/Telephone authorization only" ([ATL105 text line 29436](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29436))

**Test data excerpt - [TC-026732](#tc-026732), step 1, `TD-TC-026732.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (22 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 22 test cases of the run with this defect (click to expand)</summary>

[TC-026881](#tc-026881), [TC-026882](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L203), [TC-026894](#tc-026894), [TC-026895](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L214), [TC-026907](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L224), [TC-026908](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L225), [TC-026920](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L235), [TC-026921](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L236), [TC-026933](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L246), [TC-026934](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L247), [TC-026945](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L257), [TC-026946](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L258), [TC-026954](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L264), [TC-026955](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L265), [TC-026967](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L275), [TC-026968](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L276), [TC-026977](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L284), [TC-026986](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L291), [TC-026995](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L298), [TC-027004](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L305), [TC-027013](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L312), [TC-027021](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L319)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026881](#tc-026881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026881.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json), [TD-TC-026881.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json), [TD-TC-026881.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json) |
| [TC-026894](#tc-026894) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026894.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json), [TD-TC-026894.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json), [TD-TC-026894.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026881 | 3 | [TD-TC-026881.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-026894 | 3 | [TD-TC-026894.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-026881](#tc-026881), step 3, `TD-TC-026881.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (372 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 372 test cases of the run with this defect (click to expand)</summary>

[TC-026659](#tc-026659), [TC-026660](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L2), [TC-026661](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L3), [TC-026662](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L4), [TC-026663](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L5), [TC-026664](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L6), [TC-026666](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L7), [TC-026667](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L8), [TC-026668](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L9), [TC-026669](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L10), [TC-026670](#tc-026670), [TC-026671](#tc-026671), [TC-026672](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L13), [TC-026673](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L14), [TC-026674](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L15), [TC-026676](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L16), [TC-026677](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L17), [TC-026678](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L18), [TC-026679](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L19), [TC-026680](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L20), [TC-026681](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L21), [TC-026682](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L22), [TC-026683](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L23), [TC-026684](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L24), [TC-026685](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L25), [TC-026686](#tc-026686), [TC-026687](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L27), [TC-026688](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L28), [TC-026690](#tc-026690), [TC-026691](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L30), [TC-026692](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L31), [TC-026693](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L32), [TC-026694](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L33), [TC-026695](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L34), [TC-026696](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L35), [TC-026698](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L36), [TC-026699](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L37), [TC-026700](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L38), [TC-026701](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L39), [TC-026702](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L40), [TC-026703](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L41), [TC-026704](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L42), [TC-026705](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L43), [TC-026706](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L44), [TC-026708](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L45), [TC-026709](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L46), [TC-026710](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L47), [TC-026711](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L48), [TC-026712](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L49), [TC-026713](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L50), [TC-026714](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L51), [TC-026715](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L52), [TC-026716](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L53), [TC-026717](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L54), [TC-026718](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L55), [TC-026719](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L56), [TC-026720](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L57), [TC-026722](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L58), [TC-026723](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L59), [TC-026724](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L60), [TC-026725](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L61), [TC-026726](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L62), [TC-026728](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L63), [TC-026729](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L64), [TC-026730](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L65), [TC-026731](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L66), [TC-026732](#tc-026732), [TC-026733](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L68), [TC-026734](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L69), [TC-026735](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L70), [TC-026736](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L71), [TC-026738](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L72), [TC-026739](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L73), [TC-026740](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L74), [TC-026741](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L75), [TC-026742](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L76), [TC-026743](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L77), [TC-026744](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L78), [TC-026745](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L79), [TC-026746](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L80), [TC-026747](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L81), [TC-026748](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L82), [TC-026749](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L83), [TC-026750](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L84), [TC-026752](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L85), [TC-026753](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L86), [TC-026754](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L87), [TC-026755](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L88), [TC-026756](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L89), [TC-026758](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L90), [TC-026759](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L91), [TC-026760](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L92), [TC-026761](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L93), [TC-026762](#tc-026762), [TC-026763](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L95), [TC-026764](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L96), [TC-026765](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L97), [TC-026766](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L98), [TC-026768](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L99), [TC-026769](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L100), [TC-026770](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L101), [TC-026771](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L102), [TC-026772](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L103), [TC-026773](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L104), [TC-026774](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L105), [TC-026775](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L106), [TC-026776](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L107), [TC-026777](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L108), [TC-026778](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L109), [TC-026779](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L110), [TC-026780](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L111), [TC-026782](#tc-026782), [TC-026783](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L113), [TC-026784](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L114), [TC-026785](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L115), [TC-026786](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L116), [TC-026788](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L117), [TC-026789](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L118), [TC-026790](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L119), [TC-026791](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L120), [TC-026792](#tc-026792), [TC-026793](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L122), [TC-026794](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L123), [TC-026795](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L124), [TC-026796](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L125), [TC-026797](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L126), [TC-026798](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L127), [TC-026799](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L128), [TC-026800](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L129), [TC-026801](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L130), [TC-026802](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L131), [TC-026803](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L132), [TC-026804](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L133), [TC-026805](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L134), [TC-026806](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L135), [TC-026807](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L136), [TC-026808](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L137), [TC-026811](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L138), [TC-026812](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L139), [TC-026813](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L140), [TC-026814](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L141), [TC-026815](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L142), [TC-026816](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L143), [TC-026818](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L144), [TC-026819](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L145), [TC-026820](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L146), [TC-026821](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L147), [TC-026822](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L148), [TC-026823](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L149), [TC-026824](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L150), [TC-026825](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L151), [TC-026826](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L152), [TC-026828](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L153), [TC-026829](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L154), [TC-026830](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L155), [TC-026831](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L156), [TC-026832](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L157), [TC-026833](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L158), [TC-026834](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L159), [TC-026835](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L160), [TC-026836](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L161), [TC-026837](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L162), [TC-026838](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L163), [TC-026839](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L164), [TC-026840](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L165), [TC-026842](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L166), [TC-026843](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L167), [TC-026844](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L168), [TC-026845](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L169), [TC-026846](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L170), [TC-026847](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L171), [TC-026848](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L172), [TC-026849](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L173), [TC-026850](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L174), [TC-026851](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L175), [TC-026852](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L176), [TC-026853](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L177), [TC-026854](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L178), [TC-026855](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L179), [TC-026858](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L180), [TC-026859](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L181), [TC-026860](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L182), [TC-026861](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L183), [TC-026862](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L184), [TC-026863](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L185), [TC-026864](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L186), [TC-026865](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L187), [TC-026866](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L188), [TC-026867](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L189), [TC-026868](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L190), [TC-026869](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L191), [TC-026870](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L192), [TC-026872](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L193), [TC-026873](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L194), [TC-026874](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L195), [TC-026875](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L196), [TC-026876](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L197), [TC-026877](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L198), [TC-026878](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L199), [TC-026879](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L200), [TC-026880](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L201), [TC-026881](#tc-026881), [TC-026882](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L203), [TC-026884](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L204), [TC-026886](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L205), [TC-026887](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L206), [TC-026888](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L207), [TC-026889](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L208), [TC-026890](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L209), [TC-026891](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L210), [TC-026892](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L211), [TC-026893](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L212), [TC-026894](#tc-026894), [TC-026895](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L214), [TC-026897](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L215), [TC-026899](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L216), [TC-026900](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L217), [TC-026901](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L218), [TC-026902](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L219), [TC-026903](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L220), [TC-026904](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L221), [TC-026905](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L222), [TC-026906](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L223), [TC-026907](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L224), [TC-026908](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L225), [TC-026910](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L226), [TC-026912](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L227), [TC-026913](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L228), [TC-026914](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L229), [TC-026915](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L230), [TC-026916](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L231), [TC-026917](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L232), [TC-026918](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L233), [TC-026919](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L234), [TC-026920](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L235), [TC-026921](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L236), [TC-026923](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L237), [TC-026925](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L238), [TC-026926](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L239), [TC-026927](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L240), [TC-026928](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L241), [TC-026929](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L242), [TC-026930](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L243), [TC-026931](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L244), [TC-026932](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L245), [TC-026933](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L246), [TC-026934](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L247), [TC-026935](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L248), [TC-026937](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L249), [TC-026938](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L250) and 122 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026732](#tc-026732) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026732.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json), [TD-TC-026732.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json) |
| [TC-026762](#tc-026762) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026762.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json), [TD-TC-026762.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json) |
| [TC-026670](#tc-026670) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L11)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026670.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json), [TD-TC-026670.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json) |
| [TC-026792](#tc-026792) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026792.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json), [TD-TC-026792.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json) |
| [TC-027083](#tc-027083) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-027083.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json) |
| [TC-027085](#tc-027085) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-027085.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json) |
| [TC-026881](#tc-026881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026881.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json), [TD-TC-026881.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json), [TD-TC-026881.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json) |
| [TC-026894](#tc-026894) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026894.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json), [TD-TC-026894.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json), [TD-TC-026894.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json) |
| [TC-026659](#tc-026659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-026659.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json), [TD-TC-026659.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json) |
| [TC-026686](#tc-026686) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-026686.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json), [TD-TC-026686.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step2.totals.json) |
| [TC-026690](#tc-026690) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-026690.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json) |
| [TC-026782](#tc-026782) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-026782.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json) |
| + 3 more: [TC-026671](#tc-026671), [TC-026951](#tc-026951), [TC-026978](#tc-026978) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026732 | - | [TD-TC-026732.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L9), [TD-TC-026732.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026762 | - | [TD-TC-026762.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json#L9), [TD-TC-026762.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026670 | - | [TD-TC-026670.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json#L9), [TD-TC-026670.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026792 | - | [TD-TC-026792.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L9), [TD-TC-026792.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-027083 | - | [TD-TC-027083.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-027085 | - | [TD-TC-027085.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `KC47645707001` | The Terminal Identifier is a placeholder |
| TC-026881 | - | [TD-TC-026881.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json#L9), [TD-TC-026881.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026894 | - | [TD-TC-026894.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json#L9), [TD-TC-026894.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026659 | - | [TD-TC-026659.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json#L9), [TD-TC-026659.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026686 | - | [TD-TC-026686.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026690 | - | [TD-TC-026690.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026782 | - | [TD-TC-026782.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026671 | - | [TD-TC-026671.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026951 | - | [TD-TC-026951.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step1.moto-auth-only.json#L9), [TD-TC-026951.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026978 | - | [TD-TC-026978.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

### Expected behavior

- Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.

### Why it matters

- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.
- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'KC47645707001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '47' = Tennessee (TN), United States.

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

**Test data excerpt - [TC-026732](#tc-026732), step 1, `TD-TC-026732.step1.purchase.json` (selected fields, actual then expected):**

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

<a id="d5"></a>

## Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 7 shown (269 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 269 test cases of the run with this defect (click to expand)</summary>

[TC-026659](#tc-026659), [TC-026660](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L2), [TC-026661](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L3), [TC-026662](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L4), [TC-026663](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L5), [TC-026664](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L6), [TC-026666](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L7), [TC-026667](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L8), [TC-026668](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L9), [TC-026669](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L10), [TC-026674](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L15), [TC-026676](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L16), [TC-026677](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L17), [TC-026678](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L18), [TC-026679](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L19), [TC-026682](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L22), [TC-026683](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L23), [TC-026684](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L24), [TC-026685](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L25), [TC-026686](#tc-026686), [TC-026687](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L27), [TC-026688](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L28), [TC-026690](#tc-026690), [TC-026692](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L31), [TC-026693](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L32), [TC-026694](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L33), [TC-026695](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L34), [TC-026696](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L35), [TC-026698](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L36), [TC-026699](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L37), [TC-026700](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L38), [TC-026701](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L39), [TC-026706](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L44), [TC-026708](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L45), [TC-026709](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L46), [TC-026710](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L47), [TC-026711](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L48), [TC-026714](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L51), [TC-026715](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L52), [TC-026716](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L53), [TC-026717](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L54), [TC-026718](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L55), [TC-026719](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L56), [TC-026720](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L57), [TC-026722](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L58), [TC-026723](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L59), [TC-026724](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L60), [TC-026725](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L61), [TC-026726](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L62), [TC-026728](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L63), [TC-026729](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L64), [TC-026730](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L65), [TC-026731](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L66), [TC-026736](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L71), [TC-026738](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L72), [TC-026739](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L73), [TC-026740](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L74), [TC-026741](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L75), [TC-026744](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L78), [TC-026745](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L79), [TC-026746](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L80), [TC-026747](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L81), [TC-026748](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L82), [TC-026749](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L83), [TC-026750](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L84), [TC-026752](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L85), [TC-026753](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L86), [TC-026754](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L87), [TC-026755](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L88), [TC-026756](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L89), [TC-026758](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L90), [TC-026759](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L91), [TC-026760](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L92), [TC-026761](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L93), [TC-026766](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L98), [TC-026768](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L99), [TC-026769](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L100), [TC-026770](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L101), [TC-026771](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L102), [TC-026774](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L105), [TC-026775](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L106), [TC-026776](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L107), [TC-026777](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L108), [TC-026778](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L109), [TC-026779](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L110), [TC-026780](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L111), [TC-026782](#tc-026782), [TC-026783](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L113), [TC-026784](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L114), [TC-026785](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L115), [TC-026786](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L116), [TC-026788](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L117), [TC-026789](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L118), [TC-026790](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L119), [TC-026791](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L120), [TC-026796](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L125), [TC-026797](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L126), [TC-026798](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L127), [TC-026799](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L128), [TC-026802](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L131), [TC-026803](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L132), [TC-026804](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L133), [TC-026805](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L134), [TC-026806](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L135), [TC-026807](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L136), [TC-026808](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L137), [TC-026811](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L138), [TC-026812](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L139), [TC-026813](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L140), [TC-026814](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L141), [TC-026815](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L142), [TC-026816](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L143), [TC-026818](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L144), [TC-026819](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L145), [TC-026820](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L146), [TC-026821](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L147), [TC-026826](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L152), [TC-026828](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L153), [TC-026829](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L154), [TC-026830](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L155), [TC-026831](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L156), [TC-026834](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L159), [TC-026835](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L160), [TC-026836](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L161), [TC-026837](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L162), [TC-026838](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L163), [TC-026839](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L164), [TC-026840](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L165), [TC-026842](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L166), [TC-026843](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L167), [TC-026848](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L172), [TC-026849](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L173), [TC-026850](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L174), [TC-026853](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L177), [TC-026854](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L178), [TC-026855](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L179), [TC-026858](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L180), [TC-026863](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L185), [TC-026864](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L186), [TC-026865](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L187), [TC-026868](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L190), [TC-026869](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L191), [TC-026870](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L192), [TC-026872](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L193), [TC-026873](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L194), [TC-026876](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L197), [TC-026877](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L198), [TC-026878](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L199), [TC-026879](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L200), [TC-026880](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L201), [TC-026881](#tc-026881), [TC-026882](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L203), [TC-026886](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L205), [TC-026889](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L208), [TC-026890](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L209), [TC-026891](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L210), [TC-026892](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L211), [TC-026893](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L212), [TC-026894](#tc-026894), [TC-026895](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L214), [TC-026899](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L216), [TC-026902](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L219), [TC-026903](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L220), [TC-026904](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L221), [TC-026905](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L222), [TC-026906](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L223), [TC-026907](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L224), [TC-026908](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L225), [TC-026912](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L227), [TC-026915](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L230), [TC-026916](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L231), [TC-026917](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L232), [TC-026918](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L233), [TC-026919](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L234), [TC-026920](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L235), [TC-026921](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L236), [TC-026925](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L238), [TC-026928](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L241), [TC-026929](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L242), [TC-026930](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L243), [TC-026931](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L244), [TC-026932](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L245), [TC-026933](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L246), [TC-026934](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L247), [TC-026937](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L249), [TC-026940](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L252), [TC-026941](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L253), [TC-026942](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L254), [TC-026943](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L255), [TC-026944](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L256), [TC-026945](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L257), [TC-026946](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L258), [TC-026950](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L260), [TC-026953](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L263), [TC-026954](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L264), [TC-026955](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L265), [TC-026963](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L271), [TC-026966](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L274), [TC-026967](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L275), [TC-026968](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L276), [TC-026971](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L278), [TC-026972](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L279), [TC-026975](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L282), [TC-026977](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L284), [TC-026978](#tc-026978), [TC-026981](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L286), [TC-026984](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L289), [TC-026986](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L291), [TC-026987](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L292), [TC-026990](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L293), [TC-026993](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L296), [TC-026995](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L298), [TC-026996](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L299), [TC-026999](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L300), [TC-027002](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L303), [TC-027004](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L305), [TC-027005](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L306), [TC-027008](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L307), [TC-027011](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L310), [TC-027013](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L312), [TC-027014](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L313), [TC-027016](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L314), [TC-027019](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L317), [TC-027021](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L319), [TC-027022](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L320), [TC-027025](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L321), [TC-027026](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L322), [TC-027029](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L323), [TC-027030](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L324), [TC-027033](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L325), [TC-027034](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L326), [TC-027037](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L327), [TC-027038](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L328), [TC-027041](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L329), [TC-027042](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L330), [TC-027044](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L331), [TC-027045](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L332), [TC-027048](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L333), [TC-027049](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L334), [TC-027050](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L335), [TC-027051](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L336), [TC-027052](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L337), [TC-027053](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L338), [TC-027056](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L340), [TC-027059](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L342), [TC-027062](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L344), [TC-027065](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L346), [TC-027068](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L348), [TC-027070](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L349), [TC-027072](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L350) and 19 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026881](#tc-026881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026881.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json), [TD-TC-026881.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json), [TD-TC-026881.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json) |
| [TC-026894](#tc-026894) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026894.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json), [TD-TC-026894.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json), [TD-TC-026894.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json) |
| [TC-026659](#tc-026659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-026659.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json), [TD-TC-026659.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json) |
| [TC-026686](#tc-026686) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-026686.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json), [TD-TC-026686.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step2.totals.json) |
| [TC-026690](#tc-026690) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-026690.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json) |
| [TC-026782](#tc-026782) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-026782.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json) |
| [TC-026978](#tc-026978) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-026978.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json), [TD-TC-026978.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026881 | 1 | [TD-TC-026881.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3050` | Prompt Code is not valid |
| TC-026881 | 2 | [TD-TC-026881.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026881 | 3 | [TD-TC-026881.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |
| TC-026894 | 1 | [TD-TC-026894.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3050` | Prompt Code is not valid |
| TC-026894 | 2 | [TD-TC-026894.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026894 | 3 | [TD-TC-026894.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |
| TC-026659 | 1 | [TD-TC-026659.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026659 | 2 | [TD-TC-026659.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026686 | 1 | [TD-TC-026686.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026686 | 2 | [TD-TC-026686.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |
| TC-026690 | 1 | [TD-TC-026690.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L10) → `Standard Message Data Segment → PromptCode` | `S050` | Prompt Code is not valid |
| TC-026690 | 1 | [TD-TC-026690.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `(empty)` | Approval Number is empty |
| TC-026782 | 1 | [TD-TC-026782.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026782 | 1 | [TD-TC-026782.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-026978 | 1 | [TD-TC-026978.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7050` | Prompt Code is not valid |
| TC-026978 | 2 | [TD-TC-026978.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |

### Expected behavior

- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
- A value that meets: Transaction Type 'S' = Cancellation; Card Type '050' = see Appendix E.
- Populate Approval Number.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E.

### Why this is a defect

- '3050' has Card Type '050', not 020 (Credit).
- 'PR  ' is not the CC bucket of a MasterCard Credit card.
- The field is empty, but the Approval Number is required on a cancellation.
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
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ([ATL105 text line 29448](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29448))
- Section 10.1.2.2 Authorization Only Reversal Transaction, PDF p.85 (printed 10-6): "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." ([ATL105 text line 4184](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4184))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Fixed length of six alphanumeric characters; space-filled" ([ATL105 text line 21567](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21567))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))

**Test data excerpt - [TC-026881](#tc-026881), step 1, `TD-TC-026881.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (31 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 31 test cases of the run with this defect (click to expand)</summary>

[TC-026671](#tc-026671), [TC-026673](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L14), [TC-026703](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L41), [TC-026705](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L43), [TC-026733](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L68), [TC-026735](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L70), [TC-026763](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L95), [TC-026765](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L97), [TC-026793](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L122), [TC-026795](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L124), [TC-026823](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L149), [TC-026825](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L151), [TC-026845](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L169), [TC-026847](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L171), [TC-026860](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L182), [TC-026862](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L184), [TC-026875](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L196), [TC-026888](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L207), [TC-026901](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L218), [TC-026914](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L229), [TC-026927](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L240), [TC-026939](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L251), [TC-026952](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L262), [TC-026965](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L273), [TC-026974](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L281), [TC-026983](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L288), [TC-026992](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L295), [TC-027001](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L302), [TC-027010](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L309), [TC-027018](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L316), [TC-027084](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L359)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026671](#tc-026671) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L12)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-026671.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step1.purchase.json), [TD-TC-026671.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026671 | 2 | [TD-TC-026671.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-026671](#tc-026671), step 2, `TD-TC-026671.step2.reversal.json` (selected fields, actual then expected):**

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

## Defect 7: Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (10 in the run) · **Defect id:** S-05 (also in 27-11 (10 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-026951](#tc-026951), [TC-026952](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L262), [TC-026953](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L263), [TC-026954](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L264), [TC-026957](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L266), [TC-026964](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L272), [TC-026965](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L273), [TC-026966](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L274), [TC-026967](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L275), [TC-026969](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L277)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026951](#tc-026951) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L261)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-026951.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step1.moto-auth-only.json), [TD-TC-026951.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026951 | 2 | [TD-TC-026951.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `6050` | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm |

### Expected behavior

- Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.

### Why it matters

- Step 2 completes the Mail/Phone Authorization Only (Transaction Type B) of step 1 with Prompt Code '6050' (Transaction Type 6 = Mail/Phone Purchase) and the Approval Number. Appendix G names a completion code only for POS (0 = point-of-sale purchase/preauthorized completion) and customer-activated (4) purchases; Element 5 says a Purchase Request carrying an Approval Number is preauthorized. ATL105 does not say which Transaction Type completes a Mail/Phone Authorization Only.

**BA explanation:** "The completion of a Mail/Phone Authorization Only is sent as a Mail/Phone Purchase (6) with the Approval Number. ATL105 names completion codes only for POS (0) and customer-activated (4) purchases, so BUYPASS must confirm the code before these tests can be trusted."

### Acceptance criteria

- BUYPASS confirms the Transaction Type that completes a Mail/Phone Authorization Only, and the tests use it.

**Specification reference (ATL105, word for word):**

- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

**Test data excerpt - [TC-026951](#tc-026951), step 2, `TD-TC-026951.step2.completion.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
```

<a id="d8"></a>

## Defect 8: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (373 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 373 test cases of the run with this defect (click to expand)</summary>

[TC-026659](#tc-026659), [TC-026660](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L2), [TC-026661](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L3), [TC-026662](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L4), [TC-026663](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L5), [TC-026664](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L6), [TC-026666](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L7), [TC-026667](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L8), [TC-026668](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L9), [TC-026669](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L10), [TC-026670](#tc-026670), [TC-026671](#tc-026671), [TC-026672](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L13), [TC-026673](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L14), [TC-026674](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L15), [TC-026676](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L16), [TC-026677](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L17), [TC-026678](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L18), [TC-026679](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L19), [TC-026680](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L20), [TC-026681](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L21), [TC-026682](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L22), [TC-026683](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L23), [TC-026684](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L24), [TC-026685](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L25), [TC-026686](#tc-026686), [TC-026687](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L27), [TC-026688](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L28), [TC-026690](#tc-026690), [TC-026691](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L30), [TC-026692](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L31), [TC-026693](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L32), [TC-026694](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L33), [TC-026695](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L34), [TC-026696](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L35), [TC-026698](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L36), [TC-026699](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L37), [TC-026700](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L38), [TC-026701](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L39), [TC-026702](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L40), [TC-026703](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L41), [TC-026704](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L42), [TC-026705](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L43), [TC-026706](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L44), [TC-026708](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L45), [TC-026709](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L46), [TC-026710](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L47), [TC-026711](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L48), [TC-026712](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L49), [TC-026713](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L50), [TC-026714](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L51), [TC-026715](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L52), [TC-026716](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L53), [TC-026717](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L54), [TC-026718](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L55), [TC-026719](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L56), [TC-026720](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L57), [TC-026722](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L58), [TC-026723](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L59), [TC-026724](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L60), [TC-026725](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L61), [TC-026726](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L62), [TC-026728](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L63), [TC-026729](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L64), [TC-026730](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L65), [TC-026731](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L66), [TC-026732](#tc-026732), [TC-026733](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L68), [TC-026734](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L69), [TC-026735](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L70), [TC-026736](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L71), [TC-026738](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L72), [TC-026739](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L73), [TC-026740](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L74), [TC-026741](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L75), [TC-026742](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L76), [TC-026743](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L77), [TC-026744](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L78), [TC-026745](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L79), [TC-026746](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L80), [TC-026747](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L81), [TC-026748](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L82), [TC-026749](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L83), [TC-026750](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L84), [TC-026752](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L85), [TC-026753](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L86), [TC-026754](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L87), [TC-026755](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L88), [TC-026756](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L89), [TC-026758](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L90), [TC-026759](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L91), [TC-026760](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L92), [TC-026761](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L93), [TC-026762](#tc-026762), [TC-026763](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L95), [TC-026764](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L96), [TC-026765](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L97), [TC-026766](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L98), [TC-026768](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L99), [TC-026769](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L100), [TC-026770](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L101), [TC-026771](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L102), [TC-026772](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L103), [TC-026773](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L104), [TC-026774](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L105), [TC-026775](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L106), [TC-026776](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L107), [TC-026777](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L108), [TC-026778](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L109), [TC-026779](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L110), [TC-026780](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L111), [TC-026782](#tc-026782), [TC-026783](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L113), [TC-026784](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L114), [TC-026785](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L115), [TC-026786](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L116), [TC-026788](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L117), [TC-026789](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L118), [TC-026790](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L119), [TC-026791](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L120), [TC-026792](#tc-026792), [TC-026793](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L122), [TC-026794](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L123), [TC-026795](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L124), [TC-026796](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L125), [TC-026797](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L126), [TC-026798](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L127), [TC-026799](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L128), [TC-026800](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L129), [TC-026801](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L130), [TC-026802](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L131), [TC-026803](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L132), [TC-026804](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L133), [TC-026805](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L134), [TC-026806](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L135), [TC-026807](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L136), [TC-026808](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L137), [TC-026811](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L138), [TC-026812](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L139), [TC-026813](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L140), [TC-026814](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L141), [TC-026815](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L142), [TC-026816](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L143), [TC-026818](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L144), [TC-026819](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L145), [TC-026820](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L146), [TC-026821](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L147), [TC-026822](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L148), [TC-026823](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L149), [TC-026824](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L150), [TC-026825](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L151), [TC-026826](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L152), [TC-026828](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L153), [TC-026829](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L154), [TC-026830](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L155), [TC-026831](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L156), [TC-026832](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L157), [TC-026833](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L158), [TC-026834](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L159), [TC-026835](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L160), [TC-026836](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L161), [TC-026837](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L162), [TC-026838](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L163), [TC-026839](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L164), [TC-026840](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L165), [TC-026842](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L166), [TC-026843](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L167), [TC-026844](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L168), [TC-026845](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L169), [TC-026846](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L170), [TC-026847](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L171), [TC-026848](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L172), [TC-026849](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L173), [TC-026850](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L174), [TC-026851](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L175), [TC-026852](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L176), [TC-026853](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L177), [TC-026854](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L178), [TC-026855](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L179), [TC-026858](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L180), [TC-026859](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L181), [TC-026860](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L182), [TC-026861](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L183), [TC-026862](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L184), [TC-026863](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L185), [TC-026864](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L186), [TC-026865](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L187), [TC-026866](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L188), [TC-026867](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L189), [TC-026868](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L190), [TC-026869](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L191), [TC-026870](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L192), [TC-026872](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L193), [TC-026873](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L194), [TC-026874](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L195), [TC-026875](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L196), [TC-026876](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L197), [TC-026877](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L198), [TC-026878](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L199), [TC-026879](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L200), [TC-026880](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L201), [TC-026881](#tc-026881), [TC-026882](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L203), [TC-026884](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L204), [TC-026886](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L205), [TC-026887](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L206), [TC-026888](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L207), [TC-026889](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L208), [TC-026890](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L209), [TC-026891](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L210), [TC-026892](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L211), [TC-026893](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L212), [TC-026894](#tc-026894), [TC-026895](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L214), [TC-026897](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L215), [TC-026899](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L216), [TC-026900](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L217), [TC-026901](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L218), [TC-026902](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L219), [TC-026903](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L220), [TC-026904](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L221), [TC-026905](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L222), [TC-026906](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L223), [TC-026907](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L224), [TC-026908](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L225), [TC-026910](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L226), [TC-026912](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L227), [TC-026913](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L228), [TC-026914](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L229), [TC-026915](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L230), [TC-026916](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L231), [TC-026917](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L232), [TC-026918](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L233), [TC-026919](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L234), [TC-026920](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L235), [TC-026921](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L236), [TC-026923](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L237), [TC-026925](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L238), [TC-026926](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L239), [TC-026927](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L240), [TC-026928](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L241), [TC-026929](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L242), [TC-026930](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L243), [TC-026931](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L244), [TC-026932](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L245), [TC-026933](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L246), [TC-026934](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L247), [TC-026935](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L248), [TC-026937](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L249), [TC-026938](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L250) and 123 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026732](#tc-026732) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026732.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json), [TD-TC-026732.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json) |
| [TC-026762](#tc-026762) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026762.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json), [TD-TC-026762.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json) |
| [TC-026670](#tc-026670) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L11)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026670.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json), [TD-TC-026670.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json) |
| [TC-026792](#tc-026792) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026792.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json), [TD-TC-026792.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json) |
| [TC-027083](#tc-027083) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-027083.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json) |
| [TC-027085](#tc-027085) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-027085.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json) |
| [TC-026881](#tc-026881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026881.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json), [TD-TC-026881.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json), [TD-TC-026881.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json) |
| [TC-026894](#tc-026894) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026894.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json), [TD-TC-026894.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json), [TD-TC-026894.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json) |
| [TC-026659](#tc-026659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-026659.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json), [TD-TC-026659.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json) |
| [TC-026686](#tc-026686) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-026686.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json), [TD-TC-026686.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step2.totals.json) |
| [TC-026690](#tc-026690) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-026690.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json) |
| [TC-026782](#tc-026782) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-026782.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json) |
| + 3 more: [TC-026671](#tc-026671), [TC-026951](#tc-026951), [TC-026978](#tc-026978) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026732 | 1 | [TD-TC-026732.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5569052975148746` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026732 | 1 | [TD-TC-026732.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0930` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026732 | 2 | [TD-TC-026732.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5569052975148746` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026732 | 2 | [TD-TC-026732.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0930` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026762 | 1 | [TD-TC-026762.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532499918160821` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026762 | 1 | [TD-TC-026762.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0527` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026762 | 2 | [TD-TC-026762.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532499918160821` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026762 | 2 | [TD-TC-026762.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0527` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026670 | 1 | [TD-TC-026670.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533547230860046` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026670 | 1 | [TD-TC-026670.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32011011582066699810` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026670 | 2 | [TD-TC-026670.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533547230860046` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026670 | 2 | [TD-TC-026670.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3201` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026792 | 1 | [TD-TC-026792.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565312926034666` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026792 | 1 | [TD-TC-026792.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0230` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026792 | 2 | [TD-TC-026792.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565312926034666` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026792 | 2 | [TD-TC-026792.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0230` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-027083 | 1 | [TD-TC-027083.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568488672317351` | Declared stand-in (awaiting_client_value): Account Number |
| TC-027083 | 1 | [TD-TC-027083.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0232` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-027085 | 1 | [TD-TC-027085.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json#L11) → `Standard Message Data Segment → AccountNumber` | `5560985905318526` | Declared stand-in (awaiting_client_value): Account Number |
| TC-027085 | 1 | [TD-TC-027085.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `30081016192945922910` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026881 | 1 | [TD-TC-026881.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560940611400464` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026881 | 1 | [TD-TC-026881.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `30011018045090866610` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026881 | 2 | [TD-TC-026881.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560940611400464` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026881 | 2 | [TD-TC-026881.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3001` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| + 8 more with the same kind of finding: [TC-026894](#tc-026894), [TC-026659](#tc-026659), [TC-026686](#tc-026686), [TC-026690](#tc-026690), [TC-026782](#tc-026782), [TC-026671](#tc-026671), [TC-026951](#tc-026951), [TC-026978](#tc-026978) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-026732.step1.purchase.meta.json lists AccountNumber = '5569052975148746' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569052975148746'.
- Declared stand-in: test_data_meta/TD-TC-026732.step1.purchase.meta.json lists CardDiscretionaryBlockData = '0930' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0930'.
- Declared stand-in: test_data_meta/TD-TC-026732.step2.reversal.meta.json lists AccountNumber = '5569052975148746' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569052975148746'.
- Declared stand-in: test_data_meta/TD-TC-026732.step2.reversal.meta.json lists CardDiscretionaryBlockData = '0930' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0930'.
- Declared stand-in: test_data_meta/TD-TC-027083.meta.json lists AccountNumber = '5568488672317351' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568488672317351'.
- Declared stand-in: test_data_meta/TD-TC-027083.meta.json lists CardDiscretionaryBlockData = '0232' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0232'.
- Declared stand-in: test_data_meta/TD-TC-026881.step1.auth-only.meta.json lists AccountNumber = '5560940611400464' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560940611400464'.
- Declared stand-in: test_data_meta/TD-TC-026881.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '30011018045090866610' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '30011018045090866610'.
- Declared stand-in: test_data_meta/TD-TC-026881.step2.completion.meta.json lists AccountNumber = '5560940611400464' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560940611400464'.
- Declared stand-in: test_data_meta/TD-TC-026881.step2.completion.meta.json lists CardDiscretionaryBlockData = '3001' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3001'.
- Declared stand-in: test_data_meta/TD-TC-026690.meta.json lists CardDiscretionaryBlockData = '2909' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2909'.
- Declared stand-in: test_data_meta/TD-TC-026951.step1.moto-auth-only.meta.json lists AccountNumber = '5563222560594135' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5563222560594135'.
- Declared stand-in: test_data_meta/TD-TC-026951.step1.moto-auth-only.meta.json lists CardDiscretionaryBlockData = '1231' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1231'.
- Declared stand-in: test_data_meta/TD-TC-026978.step1.return.meta.json lists AccountNumber = '5560941388925758' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560941388925758'.
- Declared stand-in: test_data_meta/TD-TC-026978.step1.return.meta.json lists CardDiscretionaryBlockData = '32021018971634188110' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '32021018971634188110'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-026732](#tc-026732), step 1, `TD-TC-026732.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5569052975148746",
// expected
"AccountNumber": "5569052975148746",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "0930",
// expected
"CardDiscretionaryBlockData": "0930",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (68 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 68 test cases of the run with this defect (click to expand)</summary>

[TC-026782](#tc-026782), [TC-026783](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L113), [TC-026784](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L114), [TC-026785](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L115), [TC-026786](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L116), [TC-026788](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L117), [TC-026789](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L118), [TC-026790](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L119), [TC-026791](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L120), [TC-026792](#tc-026792), [TC-026793](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L122), [TC-026794](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L123), [TC-026795](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L124), [TC-026796](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L125), [TC-026797](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L126), [TC-026798](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L127), [TC-026799](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L128), [TC-026800](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L129), [TC-026801](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L130), [TC-026802](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L131), [TC-026803](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L132), [TC-026804](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L133), [TC-026805](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L134), [TC-026806](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L135), [TC-026807](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L136), [TC-026808](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L137), [TC-026811](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L138), [TC-026858](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L180), [TC-026859](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L181), [TC-026860](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L182), [TC-026861](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L183), [TC-026862](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L184), [TC-026863](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L185), [TC-026864](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L186), [TC-026865](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L187), [TC-026866](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L188), [TC-026867](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L189), [TC-026868](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L190), [TC-026869](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L191), [TC-026870](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L192), [TC-026925](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L238), [TC-026926](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L239), [TC-026927](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L240), [TC-026928](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L241), [TC-026929](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L242), [TC-026930](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L243), [TC-026931](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L244), [TC-026932](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L245), [TC-026933](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L246), [TC-026934](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L247), [TC-026935](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L248), [TC-026963](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L271), [TC-026964](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L272), [TC-026965](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L273), [TC-026966](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L274), [TC-026967](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L275), [TC-026968](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L276), [TC-026969](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L277), [TC-027008](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L307), [TC-027009](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L308), [TC-027010](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L309), [TC-027011](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L310), [TC-027012](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L311), [TC-027013](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L312), [TC-027014](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L313), [TC-027041](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L329), [TC-027042](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L330), [TC-027083](#tc-027083)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026792](#tc-026792) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026792.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json), [TD-TC-026792.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json) |
| [TC-027083](#tc-027083) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-027083.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json) |
| [TC-026782](#tc-026782) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-026782.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026792 | - | Card Discretionary Block Data (entry mode 10 steps) | `0230` | Expiry format for stored credentials is not stated |
| TC-027083 | - | Card Discretionary Block Data (entry mode 10 steps) | `0232` | Expiry format for stored credentials is not stated |
| TC-026782 | - | Card Discretionary Block Data (entry mode 10 steps) | `0230` | Expiry format for stored credentials is not stated |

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

## Defect 10: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (50 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 50 test cases of the run with this defect (click to expand)</summary>

[TC-026685](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L25), [TC-026686](#tc-026686), [TC-026717](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L54), [TC-026718](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L55), [TC-026747](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L81), [TC-026748](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L82), [TC-026777](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L108), [TC-026778](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L109), [TC-026805](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L134), [TC-026806](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L135), [TC-026837](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L162), [TC-026838](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L163), [TC-026854](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L178), [TC-026855](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L179), [TC-026869](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L191), [TC-026870](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L192), [TC-026881](#tc-026881), [TC-026882](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L203), [TC-026894](#tc-026894), [TC-026895](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L214), [TC-026907](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L224), [TC-026908](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L225), [TC-026920](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L235), [TC-026921](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L236), [TC-026933](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L246), [TC-026934](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L247), [TC-026945](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L257), [TC-026946](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L258), [TC-026954](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L264), [TC-026955](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L265), [TC-026967](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L275), [TC-026968](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L276), [TC-026977](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L284), [TC-026978](#tc-026978), [TC-026986](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L291), [TC-026987](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L292), [TC-026995](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L298), [TC-026996](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L299), [TC-027004](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L305), [TC-027005](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L306), [TC-027013](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L312), [TC-027014](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L313), [TC-027021](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L319), [TC-027022](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L320), [TC-027026](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L322), [TC-027030](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L324), [TC-027034](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L326), [TC-027038](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L328), [TC-027042](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L330), [TC-027045](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L332)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026881](#tc-026881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026881.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json), [TD-TC-026881.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json), [TD-TC-026881.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json) |
| [TC-026894](#tc-026894) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026894.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json), [TD-TC-026894.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json), [TD-TC-026894.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json) |
| [TC-026686](#tc-026686) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-026686.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json), [TD-TC-026686.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step2.totals.json) |
| [TC-026978](#tc-026978) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-026978.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json), [TD-TC-026978.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026881 | 3 | [TD-TC-026881.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L5) → `Totals Data Segment` | `YID7QJ0B, Z6CDEBNP, UM4KUGMC` | The device version fields of the Totals Request are generated values |
| TC-026894 | 3 | [TD-TC-026894.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json#L5) → `Totals Data Segment` | `QCVU3SC3, 35JJLZUF, BPIMQ6ZO` | The device version fields of the Totals Request are generated values |
| TC-026686 | 2 | [TD-TC-026686.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step2.totals.json#L5) → `Totals Data Segment` | `60JA5WSK, T5NXTDN8, F1589P3Z` | The device version fields of the Totals Request are generated values |
| TC-026978 | 2 | [TD-TC-026978.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json#L5) → `Totals Data Segment` | `SBOBCPDN, KLVF5BA6, LNSAECTH` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-026881](#tc-026881), step 3, `TD-TC-026881.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d11"></a>

## Defect 11: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (8 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-026881](#tc-026881), [TC-026894](#tc-026894), [TC-026907](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L224), [TC-026920](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L235), [TC-026933](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L246), [TC-026945](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L257), [TC-026954](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L264), [TC-026967](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L275)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026881](#tc-026881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026881.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json), [TD-TC-026881.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json), [TD-TC-026881.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json) |
| [TC-026894](#tc-026894) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026894.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json), [TD-TC-026894.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json), [TD-TC-026894.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026881 | 3 | [TD-TC-026881.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L5) → `Totals Data Segment` | `PR  ` | The Authorization Only step has no AO bucket in the totals |
| TC-026894 | 3 | [TD-TC-026894.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json#L5) → `Totals Data Segment` | `PR  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the PR bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-026881](#tc-026881), step 3, `TD-TC-026881.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d12"></a>

## Defect 12: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 3 shown (136 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 136 test cases of the run with this defect (click to expand)</summary>

[TC-026659](#tc-026659), [TC-026678](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L18), [TC-026679](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L19), [TC-026680](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L20), [TC-026682](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L22), [TC-026683](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L23), [TC-026684](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L24), [TC-026685](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L25), [TC-026690](#tc-026690), [TC-026710](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L47), [TC-026711](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L48), [TC-026712](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L49), [TC-026714](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L51), [TC-026715](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L52), [TC-026716](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L53), [TC-026717](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L54), [TC-026740](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L74), [TC-026741](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L75), [TC-026742](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L76), [TC-026744](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L78), [TC-026745](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L79), [TC-026746](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L80), [TC-026747](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L81), [TC-026770](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L101), [TC-026771](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L102), [TC-026772](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L103), [TC-026774](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L105), [TC-026775](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L106), [TC-026776](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L107), [TC-026777](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L108), [TC-026798](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L127), [TC-026799](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L128), [TC-026800](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L129), [TC-026802](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L131), [TC-026803](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L132), [TC-026804](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L133), [TC-026805](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L134), [TC-026830](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L155), [TC-026831](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L156), [TC-026832](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L157), [TC-026834](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L159), [TC-026835](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L160), [TC-026836](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L161), [TC-026837](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L162), [TC-026842](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L166), [TC-026849](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L173), [TC-026850](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L174), [TC-026851](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L175), [TC-026852](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L176), [TC-026853](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L177), [TC-026854](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L178), [TC-026864](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L186), [TC-026865](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L187), [TC-026866](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L188), [TC-026867](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L189), [TC-026868](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L190), [TC-026869](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L191), [TC-026877](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L198), [TC-026878](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L199), [TC-026890](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L209), [TC-026891](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L210), [TC-026903](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L220), [TC-026904](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L221), [TC-026916](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L231), [TC-026917](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L232), [TC-026929](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L242), [TC-026930](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L243), [TC-026941](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L253), [TC-026942](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L254), [TC-026971](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L278), [TC-026972](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L279), [TC-026973](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L280), [TC-026974](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L281), [TC-026975](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L282), [TC-026976](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L283), [TC-026977](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L284), [TC-026978](#tc-026978), [TC-026981](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L286), [TC-026982](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L287), [TC-026983](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L288), [TC-026984](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L289), [TC-026985](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L290), [TC-026986](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L291), [TC-026987](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L292), [TC-026990](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L293), [TC-026991](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L294), [TC-026992](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L295), [TC-026993](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L296), [TC-026994](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L297), [TC-026995](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L298), [TC-026996](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L299), [TC-026999](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L300), [TC-027000](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L301), [TC-027001](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L302), [TC-027002](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L303), [TC-027003](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L304), [TC-027004](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L305), [TC-027005](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L306), [TC-027008](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L307), [TC-027009](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L308), [TC-027010](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L309), [TC-027011](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L310), [TC-027012](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L311), [TC-027013](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L312), [TC-027014](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L313), [TC-027016](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L314), [TC-027017](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L315), [TC-027018](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L316), [TC-027019](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L317), [TC-027020](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L318), [TC-027021](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L319), [TC-027022](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L320), [TC-027025](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L321), [TC-027026](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L322), [TC-027029](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L323), [TC-027030](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L324), [TC-027033](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L325), [TC-027034](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L326), [TC-027037](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L327), [TC-027038](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L328), [TC-027041](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L329), [TC-027042](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L330), [TC-027044](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L331), [TC-027045](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L332), [TC-027054](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L339), [TC-027057](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L341), [TC-027060](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L343), [TC-027063](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L345), [TC-027066](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L347), [TC-027078](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L353), [TC-027079](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L354), [TC-027080](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L355), [TC-027081](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L356), [TC-027082](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L357), [TC-027090](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L363), [TC-027096](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L369)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026659](#tc-026659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-026659.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json), [TD-TC-026659.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json) |
| [TC-026690](#tc-026690) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-026690.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json) |
| [TC-026978](#tc-026978) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-026978.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json), [TD-TC-026978.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026659 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-026690 | - | test case record [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L29) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |
| TC-026978 | - | test case record [test_cases.jsonl line 285](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L285) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
- State the expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the cancellation step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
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

[TC-026978](#tc-026978), [TC-026987](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L292), [TC-026996](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L299), [TC-027005](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L306), [TC-027014](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L313), [TC-027022](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L320)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026978](#tc-026978) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-026978.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json), [TD-TC-026978.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026978 | 2 | [TD-TC-026978.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-026978](#tc-026978), step 2, `TD-TC-026978.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d14"></a>

## Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 3 shown (22 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 22 test cases of the run with this defect (click to expand)</summary>

[TC-026660](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L2), [TC-026666](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L7), [TC-026674](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L15), [TC-026692](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L31), [TC-026698](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L36), [TC-026706](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L44), [TC-026722](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L58), [TC-026728](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L63), [TC-026736](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L71), [TC-026752](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L85), [TC-026758](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L90), [TC-026766](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L98), [TC-026782](#tc-026782), [TC-026788](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L117), [TC-026796](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L125), [TC-026812](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L139), [TC-026818](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L144), [TC-026826](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L152), [TC-027083](#tc-027083), [TC-027084](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L359), [TC-027085](#tc-027085), [TC-027086](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L361)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-027083](#tc-027083) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-027083.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json) |
| [TC-027085](#tc-027085) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-027085.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json) |
| [TC-026782](#tc-026782) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-026782.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-027083 | - | test case record [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L358) → `spec_basis[6]` | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | The quote cited for p.409 is not word-for-word in ATL105 |
| TC-027085 | - | test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L360) → `spec_basis[2]` | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | The quote cited for p.400 is not word-for-word in ATL105 |
| TC-026782 | - | test case record [test_cases.jsonl line 112](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L112) → `spec_basis[1]` | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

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
- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-026732](#tc-026732), [TC-026762](#tc-026762), [TC-026670](#tc-026670), [TC-026792](#tc-026792), [TC-026881](#tc-026881), [TC-026894](#tc-026894), [TC-026659](#tc-026659), [TC-026690](#tc-026690), [TC-026671](#tc-026671), [TC-026951](#tc-026951) | `5569052975148746 / 0930` | [TD-TC-026732.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L14), [TD-TC-026732.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569052975148746=0930. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-026732](#tc-026732), [TC-026762](#tc-026762), [TC-026670](#tc-026670), [TC-026792](#tc-026792), [TC-026951](#tc-026951) | `000002` | [TD-TC-026732.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `267321`). |
| Intended violation of a negative test (correct) | Sequence Number is empty | [TC-027083](#tc-027083), [TC-027085](#tc-027085) | `(empty)` | [TD-TC-027083.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-026671](#tc-026671) | `JX41894821002` | [TD-TC-026671.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| AI validator rule not applicable - value checked and correct | Card Discretionary Block Data is not valid | [TC-026951](#tc-026951) | `1231` | [TD-TC-026951.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-026732"></a>

### TC-026732 (BR35_TS3_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 67](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L67) · **Every field against ATL105:** [Result_MD_Folder/TC-026732.md](Result_MD_Folder/TC-026732.md) · **Step-by-step guide:** [TC-026732-Manual-Validation.md](Manual%20Validation/TC-026732-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026732.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026732.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0930` | [TD-TC-026732.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3009` - the expiry as YYMM (the original's MMYY `0930` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026732.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L9), [TD-TC-026732.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569052975148746` | [TD-TC-026732.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0930` | [TD-TC-026732.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569052975148746` | [TD-TC-026732.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0930` | [TD-TC-026732.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-026732.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `267321`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569052975148746 / 0930` | [TD-TC-026732.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L14), [TD-TC-026732.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569052975148746=0930. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026732.step1.purchase.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5569052975148746",
      "CardDiscretionaryBlockData": "0930",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "267321",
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

<details open><summary>Test data - expected, step 1: TD-TC-026732.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5569052975148746",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0930",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "267321",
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

<details><summary>Test data - actual, step 2: TD-TC-026732.step2.reversal.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5569052975148746",
      "CardDiscretionaryBlockData": "0930",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "E3GVFU",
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

<details open><summary>Test data - expected, step 2: TD-TC-026732.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5569052975148746",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3009",  // INFO: the wire message sends AccountNumber '=' this value: 5569052975148746=0930; D-16: expiry as YYMM - the original's MMYY 0930 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('267321') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "E3GVFU",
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

<a id="tc-026762"></a>

### TC-026762 (BR35_TS4_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 94](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L94) · **Every field against ATL105:** [Result_MD_Folder/TC-026762.md](Result_MD_Folder/TC-026762.md) · **Step-by-step guide:** [TC-026762-Manual-Validation.md](Manual%20Validation/TC-026762-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026762.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026762.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0527` | [TD-TC-026762.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2705` - the expiry as YYMM (the original's MMYY `0527` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026762.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json#L9), [TD-TC-026762.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532499918160821` | [TD-TC-026762.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0527` | [TD-TC-026762.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532499918160821` | [TD-TC-026762.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0527` | [TD-TC-026762.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-026762.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `267621`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532499918160821 / 0527` | [TD-TC-026762.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L14), [TD-TC-026762.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532499918160821=0527. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026762.step1.purchase.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5532499918160821",
      "CardDiscretionaryBlockData": "0527",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "267621",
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

<details open><summary>Test data - expected, step 1: TD-TC-026762.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5532499918160821",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0527",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "267621",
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

<details><summary>Test data - actual, step 2: TD-TC-026762.step2.reversal.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5532499918160821",
      "CardDiscretionaryBlockData": "0527",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "AFPTKD",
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

<details open><summary>Test data - expected, step 2: TD-TC-026762.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5532499918160821",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2705",  // INFO: the wire message sends AccountNumber '=' this value: 5532499918160821=0527; D-16: expiry as YYMM - the original's MMYY 0527 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('267621') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "AFPTKD",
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

<a id="tc-026670"></a>

### TC-026670 (BR35_TS1_TC11) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 11](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L11) · **Every field against ATL105:** [Result_MD_Folder/TC-026670.md](Result_MD_Folder/TC-026670.md) · **Step-by-step guide:** [TC-026670-Manual-Validation.md](Manual%20Validation/TC-026670-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026670.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026670.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026670.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json#L9), [TD-TC-026670.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533547230860046` | [TD-TC-026670.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32011011582066699810` | [TD-TC-026670.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533547230860046` | [TD-TC-026670.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3201` | [TD-TC-026670.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-026670.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `266701`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533547230860046 / 3201` | [TD-TC-026670.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L14), [TD-TC-026670.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533547230860046=3201. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026670.step1.purchase.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5533547230860046",
      "CardDiscretionaryBlockData": "32011011582066699810",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266701",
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

<details open><summary>Test data - expected, step 1: TD-TC-026670.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5533547230860046",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32011011582066699810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266701",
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

<details><summary>Test data - actual, step 2: TD-TC-026670.step2.reversal.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5533547230860046",
      "CardDiscretionaryBlockData": "3201",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "WRNBQY",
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

<details open><summary>Test data - expected, step 2: TD-TC-026670.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5533547230860046",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3201",  // INFO: the wire message sends AccountNumber '=' this value: 5533547230860046=3201; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('266701') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "WRNBQY",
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

<a id="tc-026792"></a>

### TC-026792 (BR35_TS5_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 121](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L121) · **Every field against ATL105:** [Result_MD_Folder/TC-026792.md](Result_MD_Folder/TC-026792.md) · **Step-by-step guide:** [TC-026792-Manual-Validation.md](Manual%20Validation/TC-026792-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026792.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-026792.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026792.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0230` | [TD-TC-026792.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3002` - the expiry as YYMM (the original's MMYY `0230` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-026792.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026792.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L9), [TD-TC-026792.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565312926034666` | [TD-TC-026792.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0230` | [TD-TC-026792.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565312926034666` | [TD-TC-026792.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0230` | [TD-TC-026792.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0230` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-026792.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `267921`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565312926034666 / 0230` | [TD-TC-026792.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L14), [TD-TC-026792.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565312926034666=0230. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026792.step1.purchase.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5565312926034666",
      "CardDiscretionaryBlockData": "0230",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "267921",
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

<details open><summary>Test data - expected, step 1: TD-TC-026792.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5565312926034666",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0230",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "267921",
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

<details><summary>Test data - actual, step 2: TD-TC-026792.step2.reversal.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5565312926034666",
      "CardDiscretionaryBlockData": "0230",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "WROJMZ",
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

<details open><summary>Test data - expected, step 2: TD-TC-026792.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5565312926034666",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3002",  // INFO: the wire message sends AccountNumber '=' this value: 5565312926034666=0230; D-16: expiry as YYMM - the original's MMYY 0230 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('267921') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "WROJMZ",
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

<a id="tc-027083"></a>

### TC-027083 (BR35_TS21_TC1) - Required field Sequence Number sent empty

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined. **What the test does:** step 1 sends `7050` (Merchandise return), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L358) · **Every field against ATL105:** [Result_MD_Folder/TC-027083.md](Result_MD_Folder/TC-027083.md) · **Step-by-step guide:** [TC-027083-Manual-Validation.md](Manual%20Validation/TC-027083-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `7050` | [TD-TC-027083.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-027083.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-027083.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.409 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | test case record [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L358) → `spec_basis[6]` | Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-027083.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568488672317351` | [TD-TC-027083.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0232` | [TD-TC-027083.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0232` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Sequence Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-027083.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |

<details><summary>Test data - actual, step 1: TD-TC-027083.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "066",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "050"
      },
      "AccountNumber": "5568488672317351",
      "CardDiscretionaryBlockData": "0232",
      "EncryptedPINBlockData": "",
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

<details open><summary>Test data - expected, step 1: TD-TC-027083.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "066",  // I-01: recalculate: 053 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E.
        "TransactionType": "7",
        "CardType": "050"
      },
      "AccountNumber": "5568488672317351",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0232",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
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

<a id="tc-027085"></a>

### TC-027085 (BR35_TS89_TC1) - Required field Prompt Code omitted

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L360) · **Every field against ATL105:** [Result_MD_Folder/TC-027085.md](Result_MD_Folder/TC-027085.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-027085.json line 24](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json#L24) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L360) → `spec_basis[2]` | Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `KC47645707001` | [TD-TC-027085.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560985905318526` | [TD-TC-027085.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30081016192945922910` | [TD-TC-027085.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-027085.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |

<details><summary>Test data - actual, step 1: TD-TC-027085.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "084",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": "",
      "AccountNumber": "5560985905318526",
      "CardDiscretionaryBlockData": "30081016192945922910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "270851",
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

<details open><summary>Test data - expected, step 1: TD-TC-027085.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "084",  // I-01: recalculate: 071 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": "",  // N-01: different from step None ('Populate Prompt Code.') on purpose - the rule this negative test breaks; keep
      "AccountNumber": "5560985905318526",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30081016192945922910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "270851",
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

<a id="tc-026881"></a>

### TC-026881 (BR35_TS9_TC10) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3050` (POS Authorization Only), expected Response Code `2`; step 2 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 202](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202) · **Every field against ATL105:** [Result_MD_Folder/TC-026881.md](Result_MD_Folder/TC-026881.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3050` | [TD-TC-026881.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026881.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-026881.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-026881.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `YID7QJ0B, Z6CDEBNP, UM4KUGMC` | [TD-TC-026881.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026881.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json#L9), [TD-TC-026881.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560940611400464` | [TD-TC-026881.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30011018045090866610` | [TD-TC-026881.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560940611400464` | [TD-TC-026881.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3001` | [TD-TC-026881.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `PR  ` | [TD-TC-026881.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560940611400464 / 3001` | [TD-TC-026881.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json#L14), [TD-TC-026881.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560940611400464=3001. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026881.step1.auth-only.json (click to expand)</summary>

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
        "TransactionType": "3",
        "CardType": "050"
      },
      "AccountNumber": "5560940611400464",
      "CardDiscretionaryBlockData": "30011018045090866610",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "268811",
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

<details open><summary>Test data - expected, step 1: TD-TC-026881.step1.auth-only.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
        "TransactionType": "3",
        "CardType": "050"
      },
      "AccountNumber": "5560940611400464",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30011018045090866610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "268811",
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

<details><summary>Test data - actual, step 2: TD-TC-026881.step2.completion.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5560940611400464",
      "CardDiscretionaryBlockData": "3001",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "268811",
      "ApprovalNumber": "FHS0GY",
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

<details open><summary>Test data - expected, step 2: TD-TC-026881.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5560940611400464",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3001",  // INFO: the wire message sends AccountNumber '=' this value: 5560940611400464=3001; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "268811",
      "ApprovalNumber": "FHS0GY",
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

<details><summary>Test data - actual, step 3: TD-TC-026881.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "YID7QJ0B",
      "SoftwareVersion": "Z6CDEBNP",
      "FirmwareVersion": "UM4KUGMC",
      "SequenceNumber": "268812",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-026881.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "YID7QJ0B",
      "SoftwareVersion": "Z6CDEBNP",
      "FirmwareVersion": "UM4KUGMC",
      "SequenceNumber": "268812",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-026894"></a>

### TC-026894 (BR35_TS10_TC9) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3050` (POS Authorization Only), expected Response Code `2`; step 2 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 213](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L213) · **Every field against ATL105:** [Result_MD_Folder/TC-026894.md](Result_MD_Folder/TC-026894.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3050` | [TD-TC-026894.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026894.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-026894.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-026894.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `QCVU3SC3, 35JJLZUF, BPIMQ6ZO` | [TD-TC-026894.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026894.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json#L9), [TD-TC-026894.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561137505461178` | [TD-TC-026894.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32072019407738523610` | [TD-TC-026894.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561137505461178` | [TD-TC-026894.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3207` | [TD-TC-026894.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `PR  ` | [TD-TC-026894.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5561137505461178 / 3207` | [TD-TC-026894.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json#L14), [TD-TC-026894.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5561137505461178=3207. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026894.step1.auth-only.json (click to expand)</summary>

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
        "TransactionType": "3",
        "CardType": "050"
      },
      "AccountNumber": "5561137505461178",
      "CardDiscretionaryBlockData": "32072019407738523610",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "268941",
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

<details open><summary>Test data - expected, step 1: TD-TC-026894.step1.auth-only.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
        "TransactionType": "3",
        "CardType": "050"
      },
      "AccountNumber": "5561137505461178",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32072019407738523610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "268941",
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

<details><summary>Test data - actual, step 2: TD-TC-026894.step2.completion.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5561137505461178",
      "CardDiscretionaryBlockData": "3207",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "268941",
      "ApprovalNumber": "TVF3UU",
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

<details open><summary>Test data - expected, step 2: TD-TC-026894.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5561137505461178",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3207",  // INFO: the wire message sends AccountNumber '=' this value: 5561137505461178=3207; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "268941",
      "ApprovalNumber": "TVF3UU",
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

<details><summary>Test data - actual, step 3: TD-TC-026894.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "QCVU3SC3",
      "SoftwareVersion": "35JJLZUF",
      "FirmwareVersion": "BPIMQ6ZO",
      "SequenceNumber": "268942",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-026894.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "QCVU3SC3",
      "SoftwareVersion": "35JJLZUF",
      "FirmwareVersion": "BPIMQ6ZO",
      "SequenceNumber": "268942",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-026659"></a>

### TC-026659 (BR35_TS1_TC1) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-026659.md](Result_MD_Folder/TC-026659.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026659.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026659.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026659.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json#L9), [TD-TC-026659.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560907341832951` | [TD-TC-026659.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27041016374370407210` | [TD-TC-026659.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560907341832951` | [TD-TC-026659.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2704` | [TD-TC-026659.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560907341832951 / 2704` | [TD-TC-026659.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json#L14), [TD-TC-026659.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560907341832951=2704. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026659.step1.purchase.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5560907341832951",
      "CardDiscretionaryBlockData": "27041016374370407210",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266591",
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

<details open><summary>Test data - expected, step 1: TD-TC-026659.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5560907341832951",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27041016374370407210",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266591",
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

<details><summary>Test data - actual, step 2: TD-TC-026659.step2.reversal.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5560907341832951",
      "CardDiscretionaryBlockData": "2704",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266591",
      "ApprovalNumber": "IKXLKR",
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

<details open><summary>Test data - expected, step 2: TD-TC-026659.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5560907341832951",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2704",  // INFO: the wire message sends AccountNumber '=' this value: 5560907341832951=2704; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266591",
      "ApprovalNumber": "IKXLKR",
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

<a id="tc-026686"></a>

### TC-026686 (BR35_TS1_TC26) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 26](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L26) · **Every field against ATL105:** [Result_MD_Folder/TC-026686.md](Result_MD_Folder/TC-026686.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026686.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-026686.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `60JA5WSK, T5NXTDN8, F1589P3Z` | [TD-TC-026686.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026686.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561240067618886` | [TD-TC-026686.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28051019026531410110` | [TD-TC-026686.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-026686.step1.purchase.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5561240067618886",
      "CardDiscretionaryBlockData": "28051019026531410110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266861",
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

<details open><summary>Test data - expected, step 1: TD-TC-026686.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5561240067618886",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28051019026531410110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266861",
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

<details><summary>Test data - actual, step 2: TD-TC-026686.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "60JA5WSK",
      "SoftwareVersion": "T5NXTDN8",
      "FirmwareVersion": "F1589P3Z",
      "SequenceNumber": "266862",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "PR  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-026686.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "60JA5WSK",
      "SoftwareVersion": "T5NXTDN8",
      "FirmwareVersion": "F1589P3Z",
      "SequenceNumber": "266862",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "PR  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-026690"></a>

### TC-026690 (BR35_TS1_TC29) - Happy path: Cancellation as described on p.85 (support to confirm)

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved. **What the test does:** step 1 sends `S050` (Cancellation), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L29) · **Every field against ATL105:** [Result_MD_Folder/TC-026690.md](Result_MD_Folder/TC-026690.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `S050` | [TD-TC-026690.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'S' = Cancellation; Card Type '050' = see Appendix E. |
| D-11 | Approval Number is empty | Test data defect | `(empty)` | [TD-TC-026690.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Populate Approval Number. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L29) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026690.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532379779617814` | [TD-TC-026690.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2909` | [TD-TC-026690.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532379779617814 / 2909` | [TD-TC-026690.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L14), [TD-TC-026690.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532379779617814=2909. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026690.json (click to expand)</summary>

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
        "TransactionType": "S",
        "CardType": "050"
      },
      "AccountNumber": "5532379779617814",
      "CardDiscretionaryBlockData": "2909",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266901",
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

<details open><summary>Test data - expected, step 1: TD-TC-026690.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type 'S' = Cancellation; Card Type '050' = see Appendix E.
        "TransactionType": "S",
        "CardType": "050"
      },
      "AccountNumber": "5532379779617814",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2909",  // INFO: the wire message sends AccountNumber '=' this value: 5532379779617814=2909; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266901",
      "ApprovalNumber": "",  // D-11: Populate Approval Number.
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

<a id="tc-026782"></a>

### TC-026782 (BR35_TS5_TC1) - Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved. **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 112](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L112) · **Every field against ATL105:** [Result_MD_Folder/TC-026782.md](Result_MD_Folder/TC-026782.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026782.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-026782.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 112](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L112) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026782.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533403249175028` | [TD-TC-026782.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0230` | [TD-TC-026782.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0230` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-026782.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5533403249175028",
      "CardDiscretionaryBlockData": "0230",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "267821",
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

<details open><summary>Test data - expected, step 1: TD-TC-026782.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5533403249175028",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0230",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "267821",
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

<a id="tc-026671"></a>

### TC-026671 (BR35_TS1_TC12) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 12](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L12) · **Every field against ATL105:** [Result_MD_Folder/TC-026671.md](Result_MD_Folder/TC-026671.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026671.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026671.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026671.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533694048324110` | [TD-TC-026671.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27011017361321702110` | [TD-TC-026671.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533694048324110` | [TD-TC-026671.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2701` | [TD-TC-026671.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-026671.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-026671.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533694048324110 / 2701` | [TD-TC-026671.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L14), [TD-TC-026671.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533694048324110=2701. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026671.step1.purchase.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5533694048324110",
      "CardDiscretionaryBlockData": "27011017361321702110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266711",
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

<details open><summary>Test data - expected, step 1: TD-TC-026671.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5533694048324110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27011017361321702110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266711",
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

<details><summary>Test data - actual, step 2: TD-TC-026671.step2.reversal.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5533694048324110",
      "CardDiscretionaryBlockData": "2701",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266711",
      "ApprovalNumber": "9XP3IZ",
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

<details open><summary>Test data - expected, step 2: TD-TC-026671.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5533694048324110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2701",  // INFO: the wire message sends AccountNumber '=' this value: 5533694048324110=2701; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266711",
      "ApprovalNumber": "9XP3IZ",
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

<a id="tc-026951"></a>

### TC-026951 (BR35_TS15_TC2) - Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `B050` (Mail/Phone Authorization Only), expected Response Code `2`; step 2 sends `6050` (Mail/Phone Purchase), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 261](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L261) · **Every field against ATL105:** [Result_MD_Folder/TC-026951.md](Result_MD_Folder/TC-026951.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `B050` | [TD-TC-026951.step1.moto-auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step1.moto-auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'B' = Mail/Phone Authorization Only; Card Type '050' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026951.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step1.moto-auth-only.json#L9), [TD-TC-026951.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563222560594135` | [TD-TC-026951.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1231` | [TD-TC-026951.step1.moto-auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step1.moto-auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563222560594135` | [TD-TC-026951.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1231` | [TD-TC-026951.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm | To confirm with BUYPASS / SME | `6050` | [TD-TC-026951.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-026951.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `269511`). |
| V-01 | Card Discretionary Block Data is not valid | AI validator rule not applicable - value checked and correct | `1231` | [TD-TC-026951.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5563222560594135 / 1231` | [TD-TC-026951.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L14), [TD-TC-026951.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5563222560594135=1231. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026951.step1.moto-auth-only.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5563222560594135",
      "CardDiscretionaryBlockData": "1231",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "269511",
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

<details open><summary>Test data - expected, step 1: TD-TC-026951.step1.moto-auth-only.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'B' = Mail/Phone Authorization Only; Card Type '050' = see Appendix E.
        "TransactionType": "B",
        "CardType": "050"
      },
      "AccountNumber": "5563222560594135",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1231",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "269511",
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

<details><summary>Test data - actual, step 2: TD-TC-026951.step2.completion.json (click to expand)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5563222560594135",
      "CardDiscretionaryBlockData": "1231",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "K30MCX",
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

<details open><summary>Test data - expected, step 2: TD-TC-026951.step2.completion.json (changed lines end with //)</summary>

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
        "CardType": "050"
      },
      "AccountNumber": "5563222560594135",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1231",  // INFO: the wire message sends AccountNumber '=' this value: 5563222560594135=1231; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('269511') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "K30MCX",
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

<a id="tc-026978"></a>

### TC-026978 (BR35_TS17_TC8) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7050` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 285](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L285) · **Every field against ATL105:** [Result_MD_Folder/TC-026978.md](Result_MD_Folder/TC-026978.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7050` | [TD-TC-026978.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-026978.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 285](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L285) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `SBOBCPDN, KLVF5BA6, LNSAECTH` | [TD-TC-026978.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026978.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560941388925758` | [TD-TC-026978.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32021018971634188110` | [TD-TC-026978.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-026978.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-026978.step1.return.json (click to expand)</summary>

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
        "TransactionType": "7",
        "CardType": "050"
      },
      "AccountNumber": "5560941388925758",
      "CardDiscretionaryBlockData": "32021018971634188110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "269781",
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

<details open><summary>Test data - expected, step 1: TD-TC-026978.step1.return.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E.
        "TransactionType": "7",
        "CardType": "050"
      },
      "AccountNumber": "5560941388925758",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32021018971634188110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "269781",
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

<details><summary>Test data - actual, step 2: TD-TC-026978.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "SBOBCPDN",
      "SoftwareVersion": "KLVF5BA6",
      "FirmwareVersion": "LNSAECTH",
      "SequenceNumber": "269782",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-026978.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "SBOBCPDN",
      "SoftwareVersion": "KLVF5BA6",
      "FirmwareVersion": "LNSAECTH",
      "SequenceNumber": "269782",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-026732](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-026732.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0930`; expected: `CardDiscretionaryBlockData` = `3009` - the expiry as YYMM (the original's MMYY `0930` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-026732](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-026732.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0050`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-026881](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-026881.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-026732](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-026732.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L9), [TD-TC-026732.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-026881](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-026881.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3050`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-026671](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L12) and read the test name and objective, then open [TD-TC-026671.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
7. **Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed** - open [TC-026951](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L261) and read the test name and objective, then open [TD-TC-026951.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode`: actual `6050`; expected: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-026732](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-026732.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5569052975148746`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-026792](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L121) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0230`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
10. **Totals Request device versions are generated placeholders** - open [TC-026881](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-026881.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L5) → `Totals Data Segment`: actual `YID7QJ0B, Z6CDEBNP, UM4KUGMC`; expected: Use the versions of the certified device that runs the test.
11. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-026881](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-026881.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L5) → `Totals Data Segment`: actual `PR  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-026659](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-026978](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L285) and read the test name and objective, then open [TD-TC-026978.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-027083](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L358) and read the test name and objective, then open test case record [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L358) → `spec_basis[6]`: actual `spec_basis[6]` = `p.409: "Sequence Number: N max 6"`; expected: Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.".

## Summary for BA

**14 defects in 15 of the 15 test cases; 5 of them are high priority.**

High priority:

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 3 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 8 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 15 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 7 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (1); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (15); Expiry format for stored credentials (entry mode 10) not stated (3); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (3); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (3).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 80 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 103 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 22 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| I-01 | Terminal Identifier is a generated placeholder | 372 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 269 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 31 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| S-05 | Other points to confirm | 10 | - | - | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 136 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 373 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 50 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 68 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 8 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 6 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 22 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (613), 105 (50), 111 (613). Appendix I tables sent in Segment 111: 003 (6), 004 (1), 005 (613), 006 (6), 007 (6), 012 (6), 014 (6), 018 (6), 028 (4), 029 (4), 030 (116), 031 (613), 032 (116), 041 (6), 042 (6), 049 (116), 055 (6), 060 (6), 082 (8).

13 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [new in v2026-5]: "Discover Original/Estimated Auth and all subsequent txns (Incremental Auths, partial/full reversals, IA completions) → Table 082 Terminal Transaction Number (length 004) mandatory (new v2026-5) pI-87–pI-88" - about info table I-082
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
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
Run key `hsbc_direct_proprietary:main:20261130-171729-a8a385` - 31 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: NEEDS_SME 16 · REJECTED 6 · COMPLIANT 5 · CONFIRMED 4. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `66b4da67` | **COMPLIANT** | TC-026659 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-026659.step1.purchase.json, TD-TC-026659.step2.reversal.json and its sidecar. The test case is a Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier (BR35_TS1_TC1), not an Incremental Authorization s | copilot |
| 2 | `0ced2abb` | **COMPLIANT** | TC-026659 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-026659.step1.purchase.json, TD-TC-026659.step2.reversal.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `460c6f4b` | **COMPLIANT** | TC-026677 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 6821` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-026677.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR35_TS1_TC17) request sends Table 082 with length 004 (6821, an awaited client value). The mandate is for Discover only; the HSBC Direct Proprietary request carries the ta | copilot |
| 4 | `0d234201` | **NEEDS_SME** | TC-026677 | NONE | Segment 111 -> Table 082 | `6821; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-026677.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `22da7754` | **COMPLIANT** | TC-026677 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 6821` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-026677.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the HSBC Direct Proprietary request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `c7499d7c` | **COMPLIANT** | TC-026782 | NONE | Segment 111 -> Table 032 | `08001C` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-026782.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `c9807761` | **NEEDS_SME** | TC-026782 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A7: Opened TD-TC-026782.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `a053f433` | **NEEDS_SME** | TC-026782 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A8: Opened TD-TC-026782.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `3af2044d` | **NEEDS_SME** | TC-026782 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A9: Opened TD-TC-026782.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `398956be` | **NEEDS_SME** | TC-026782 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A10: Opened TD-TC-026782.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `49c8e1ec` | **NEEDS_SME** | TC-026782 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A11: Opened TD-TC-026782.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 12 | `462e9a9f` | **NEEDS_SME** | TC-026782 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A12: Opened TD-TC-026782.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 13 | `a342426e` | **NEEDS_SME** | TC-026782 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A13: Opened TD-TC-026782.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 14 | `6dc60084` | **NEEDS_SME** | TC-026732 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0930 (step 1 keyed MMYY 0930; Table 005=011)` | BUYPASS-confirmed follow-on card data format for HSBC Direct Proprietary (if YYMM as for credit, debit and stored value: 3009) | - | medium | Worklist main C1: Opened TD-TC-026732.step1.purchase.json and TD-TC-026732.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0930) and repeats 0930, which read in the storage format YYMM is month 30 - not a valid month. ATL105 states the YYMM f | copilot |
| 15 | `003b64d4` | **REJECTED** | TC-026670 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0050 (card type 050)` | An Appendix E-2b financial card type of the proprietary card family (050 is listed as '050 Valero Energy Corporation Proprietary'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-026670.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a HSBC Direct Proprietary test and Appendix E-2b lists 050 as a financial Prompt Code card type of the proprietary card family; the 'not 020' finding is a framework f | copilot |
| 16 | `0ae0baf7` | **CONFIRMED** | TC-026881 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `PR count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 17 | `6c1027a1` | **REJECTED** | TC-026659 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0050 (card type 050)` | An Appendix E-2b financial card type of the proprietary card family (050 is listed as '050 Valero Energy Corporation Proprietary'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-026659.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a HSBC Direct Proprietary test and Appendix E-2b lists 050 as a financial Prompt Code card type of the proprietary card family; the 'not 020' finding is a framework f | copilot |
| 18 | `f57000fa` | **REJECTED** | TC-026671 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C5: Opened TD-TC-026671.step1.purchase.json, TD-TC-026671.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 19 | `03596a46` | **NEEDS_SME** | TC-026951 | S-05 (X_MOTO_COMPLETION_CODE) | Step 2 Segment 100 -> PromptCode | `6050` | BUYPASS-confirmed Mail/Phone completion Transaction Type | - | medium | Worklist main C6: Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-026951.step1.moto-auth-only.json | copilot |
| 20 | `6eff80e2` | **NEEDS_SME** | TC-026659 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-026659.step1.purchase. | copilot |
| 21 | `5afca90b` | **NEEDS_SME** | TC-026782 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0230` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C8: Opened TD-TC-026782.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 22 | `6fcb5e72` | **NEEDS_SME** | TC-026881 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `PR  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C9: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-026881.step1.aut | copilot |
| 23 | `b17e6d64` | **NEEDS_SME** | TC-026978 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C10: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-026978.step1.return.json, TD-TC-026978.step2.totals.json. | copilot |
| 24 | `e8dd10a9` | **CONFIRMED** | TC-026659 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560907341832951` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-026659.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 25 | `cb12c2a7` | **CONFIRMED** | TC-026670 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5533547230860046` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-026670.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 26 | `0a8173bd` | **NEEDS_SME** | TC-026732 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0930 (step 1 keyed MMYY 0930; Table 005=011)` | BUYPASS-confirmed follow-on card data format for HSBC Direct Proprietary (if YYMM as for credit, debit and stored value: 3009) | - | medium | Worklist main E3: Opened TD-TC-026732.step1.purchase.json and TD-TC-026732.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0930) and repeats 0930, which read in the storage format YYMM is month 30 - not a valid month. ATL105 states the YYMM f | copilot |
| 27 | `278deaff` | **NEEDS_SME** | TC-026670 | C-05 | Segment 100 -> PromptCode -> CardType | `0050 (050 Valero Energy Corporation Proprietary); card type 050 in 611 of 611 test data files with a financial Prompt Co` | The Appendix E-2b card type BUYPASS uses for HSBC Direct Proprietary | - | medium | Additional review (not in the worklist): opened TD-TC-026670.step1.purchase.json and counted the card types of the network's test data. This is the HSBC Direct Proprietary business requirement (Appendix C authorizer 37 HSBC Direct Proprietary), but its requests use the card type that Appendix E-2b a | copilot |
| 28 | `8cef71f4` | **REJECTED** | TC-026792 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a HSBC Direct Proprietary card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-026792.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 29 | `b57d9589` | **CONFIRMED** | TC-027083 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-027083.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number sent empty') targets another rule, s | copilot |
| 30 | `373e7b94` | **REJECTED** | TC-026782 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a HSBC Direct Proprietary card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-026782.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 31 | `1d9dffb2` | **REJECTED** | TC-026686 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'PR'` | 'PR' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P9 (FIELD_105_13, not in the worklist): opened TD-TC-026686.step1.purchase.json, TD-TC-026686.step2.totals.json. The totals request (line 20) uses the 'PR' category and proprietary card transactions, which Section 9.2 groups under 'PR'. The validator expects the C | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 2]: "carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14"
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [result 3]: "Table 082 Terminal Transaction Number (length 004) mandatory"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 4]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 5]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 6]: "Table 032 sub-table 11 → Reserved"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 7]: "I-049/18 = 0/1 or absent → not returned"
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [result 8]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 9]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [result 10]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 11]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [result 12]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y"
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [result 13]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request"
- **ATL105 2026-3, PDF p.92** [result 14]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **compendium p.274** [result 15]: "050 Valero Energy Corporation Proprietary"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 16]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **compendium p.274** [result 17]: "050 Valero Energy Corporation Proprietary"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 21]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 22]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 23]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.92** [result 26]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **compendium p.274** [result 27]: "050 Valero Energy Corporation Proprietary"
- **ATL105 2026-3, PDF p.142** [result 28]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **VARINFO-RULE-044** (compendium p.258; spec pI-19) [result 29]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars"
- **ATL105 2026-3, PDF p.142** [result 30]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 31]: "PR Proprietary"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,398 files with their SHA-256; 1,398 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_cases/test_cases.jsonl) | `ebe98ec921e67b52…` | yes |
| [test_data/TD-TC-026732.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step1.purchase.json) | `a508a5b6d621c6e3…` | yes |
| [test_data/TD-TC-026732.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json) | `b33ea37705dc88d4…` | yes |
| [test_data/TD-TC-026762.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step1.purchase.json) | `26ff0aa94d8c4d21…` | yes |
| [test_data/TD-TC-026762.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026762.step2.reversal.json) | `905c3a99452d1cf8…` | yes |
| [test_data/TD-TC-026670.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step1.purchase.json) | `2bb5f3e6a347233a…` | yes |
| [test_data/TD-TC-026670.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026670.step2.reversal.json) | `ecc559c86d041e40…` | yes |
| [test_data/TD-TC-026792.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json) | `b2993b5ad9d3dad6…` | yes |
| [test_data/TD-TC-026792.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026792.step2.reversal.json) | `aa7e10b636d2333f…` | yes |
| [test_data/TD-TC-027083.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027083.json) | `30a2ef6342db03be…` | yes |
| [test_data/TD-TC-027085.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-027085.json) | `52038c3eca8367c9…` | yes |
| [test_data/TD-TC-026881.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step1.auth-only.json) | `3d1b68b661884cdb…` | yes |
| [test_data/TD-TC-026881.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step2.completion.json) | `863f6ac9445e9e9f…` | yes |
| [test_data/TD-TC-026881.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json) | `9f5489fdf8776552…` | yes |
| [test_data/TD-TC-026894.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step1.auth-only.json) | `bf6e20230a86a6d2…` | yes |
| [test_data/TD-TC-026894.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step2.completion.json) | `7ab7364d800d4ed0…` | yes |
| [test_data/TD-TC-026894.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026894.step3.totals.json) | `107be9fd92386685…` | yes |
| [test_data/TD-TC-026659.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step1.purchase.json) | `811e0c436e412827…` | yes |
| [test_data/TD-TC-026659.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026659.step2.reversal.json) | `a5ff8d747dc3f95a…` | yes |
| [test_data/TD-TC-026686.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step1.purchase.json) | `15f3b5e8c959856f…` | yes |
| [test_data/TD-TC-026686.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026686.step2.totals.json) | `4a8424d2e99afd75…` | yes |
| [test_data/TD-TC-026690.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026690.json) | `df7238693e9ca614…` | yes |
| [test_data/TD-TC-026782.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026782.json) | `03c5105976e8e265…` | yes |
| [test_data/TD-TC-026671.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step1.purchase.json) | `332d9ea2ca04aa29…` | yes |
| [test_data/TD-TC-026671.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026671.step2.reversal.json) | `4045e3e44a1cb195…` | yes |
| [test_data/TD-TC-026951.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step1.moto-auth-only.json) | `181f3171ce431cdc…` | yes |
| [test_data/TD-TC-026951.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026951.step2.completion.json) | `d72aae1651f73736…` | yes |
| [test_data/TD-TC-026978.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step1.return.json) | `4d86930a600aff76…` | yes |
| [test_data/TD-TC-026978.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hsbc_direct_proprietary/test_data/TD-TC-026978.step2.totals.json) | `22dbfcfa02f9bb77…` | yes |

The other 635 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-026732.md](Result_MD_Folder/TC-026732.md) | BR35_TS3_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026762.md](Result_MD_Folder/TC-026762.md) | BR35_TS4_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026670.md](Result_MD_Folder/TC-026670.md) | BR35_TS1_TC11: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026792.md](Result_MD_Folder/TC-026792.md) | BR35_TS5_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-027083.md](Result_MD_Folder/TC-027083.md) | BR35_TS21_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-027085.md](Result_MD_Folder/TC-027085.md) | BR35_TS89_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026881.md](Result_MD_Folder/TC-026881.md) | BR35_TS9_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026894.md](Result_MD_Folder/TC-026894.md) | BR35_TS10_TC9: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026659.md](Result_MD_Folder/TC-026659.md) | BR35_TS1_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026686.md](Result_MD_Folder/TC-026686.md) | BR35_TS1_TC26: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026690.md](Result_MD_Folder/TC-026690.md) | BR35_TS1_TC29: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026782.md](Result_MD_Folder/TC-026782.md) | BR35_TS5_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026671.md](Result_MD_Folder/TC-026671.md) | BR35_TS1_TC12: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026951.md](Result_MD_Folder/TC-026951.md) | BR35_TS15_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026978.md](Result_MD_Folder/TC-026978.md) | BR35_TS17_TC8: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-026732-Manual-Validation.md](Manual%20Validation/TC-026732-Manual-Validation.md) | BR35_TS3_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-026762-Manual-Validation.md](Manual%20Validation/TC-026762-Manual-Validation.md) | BR35_TS4_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-026670-Manual-Validation.md](Manual%20Validation/TC-026670-Manual-Validation.md) | BR35_TS1_TC11: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-026792-Manual-Validation.md](Manual%20Validation/TC-026792-Manual-Validation.md) | BR35_TS5_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-027083-Manual-Validation.md](Manual%20Validation/TC-027083-Manual-Validation.md) | BR35_TS21_TC1: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\hsbc_direct_proprietary --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\hsbc_direct_proprietary" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 373 test cases of the run; this sheet covers the test cases above.

