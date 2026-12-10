# PULSE PINless run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [PULSE_PINless_Defect_Sheet_Easy_Read.md](PULSE_PINless_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `pulse_pinless_debit` (main run, 280 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [pulse_pinless_debit](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-942519bf44` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-015279](#tc-015279), [TC-015311](#tc-015311), [TC-015297](#tc-015297), [TC-015462](#tc-015462), [TC-015363](#tc-015363), [TC-015267](#tc-015267), [TC-015362](#tc-015362), [TC-015451](#tc-015451), [TC-015280](#tc-015280), [TC-015290](#tc-015290), [TC-015509](#tc-015509) |
| AI result | FAIL 11 |
| Readiness | 11 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (280 test cases, 384 test data files: FAIL 275 · BLOCKED 4 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `pulse_pinless_debit:main:20261130-173303-70ab3d`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (280 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 0 | **fixed** |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 24 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 180 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 55 | more |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 64 | **new** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 68 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 31 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 279 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 86 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 16 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 108 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 9 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 28 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 0 | **fixed** |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 0 | **fixed** |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: **D-16**, **C-02**. Gone: D-01, Q-02, S-02, S-05.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 212 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 109 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 103 |

## Defects in this sheet

**In the run** = test cases of the whole run (280) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 64 | 4 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 24 | 3 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Card read from the chip or stripe, but the card data is only an MMYY expiry](#d3) | 55 | 5 | Test data defect | D-13 (also in 27-11 (4 test cases)) | High |
| [4. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d4) | 1 | 1 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [5. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d5) | 279 | 11 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [6. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d6) | 180 | 3 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [7. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d7) | 9 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [8. EMV chip data is generated, not captured from a card or simulator](#d8) | 86 | 7 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [9. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d9) | 108 | 7 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [10. Expiry format for stored credentials (entry mode 10) not stated](#d10) | 28 | 2 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [11. Expected Response Code not stated for a step, or several codes accepted](#d11) | 68 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [12. Totals Request device versions are generated placeholders](#d12) | 16 | 2 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [13. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d13) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [14. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d14) | 32 | 1 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 4 shown (64 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 64 test cases of the run with this defect (click to expand)</summary>

[TC-015279](#tc-015279), [TC-015280](#tc-015280), [TC-015284](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L18), [TC-015285](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L19), [TC-015286](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L20), [TC-015287](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L21), [TC-015288](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L22), [TC-015289](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L23), [TC-015311](#tc-015311), [TC-015312](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L46), [TC-015317](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L51), [TC-015318](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L52), [TC-015319](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L53), [TC-015320](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L54), [TC-015321](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L55), [TC-015322](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L56), [TC-015341](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L73), [TC-015342](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L74), [TC-015346](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L77), [TC-015347](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L78), [TC-015348](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L79), [TC-015349](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L80), [TC-015350](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L81), [TC-015351](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L82), [TC-015378](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L106), [TC-015379](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L107), [TC-015383](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L110), [TC-015384](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L111), [TC-015385](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L112), [TC-015386](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L113), [TC-015387](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L114), [TC-015388](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L115), [TC-015406](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L130), [TC-015407](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L131), [TC-015411](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L134), [TC-015412](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L135), [TC-015413](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L136), [TC-015414](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L137), [TC-015415](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L138), [TC-015416](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L139), [TC-015434](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L154), [TC-015435](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L155), [TC-015439](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L158), [TC-015440](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L159), [TC-015441](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L160), [TC-015442](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L161), [TC-015443](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L162), [TC-015444](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L163), [TC-015462](#tc-015462), [TC-015463](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L179), [TC-015466](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L182), [TC-015467](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L183), [TC-015468](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L184), [TC-015469](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L185), [TC-015470](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L186), [TC-015471](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L187), [TC-015491](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L203), [TC-015492](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L204), [TC-015496](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L207), [TC-015497](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L208), [TC-015498](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L209), [TC-015499](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L210), [TC-015500](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L211), [TC-015501](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L212)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015279](#tc-015279) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015279.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json), [TD-TC-015279.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json) |
| [TC-015311](#tc-015311) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L45)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015311.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json), [TD-TC-015311.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json) |
| [TC-015462](#tc-015462) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L178)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015462.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json), [TD-TC-015462.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json) |
| [TC-015280](#tc-015280) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-015280.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json), [TD-TC-015280.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015279 | 2 | [TD-TC-015279.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0330` | Card Discretionary Block Data is not valid |
| TC-015311 | 2 | [TD-TC-015311.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0331` | Card Discretionary Block Data is not valid |
| TC-015462 | 2 | [TD-TC-015462.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0832` | Card Discretionary Block Data is not valid |
| TC-015280 | 2 | [TD-TC-015280.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0232` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `3003` - the expiry as YYMM (the original's MMYY `0330` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0330' (March 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3003'; the file repeats '0330', which read as YYMM is month '30' - not a valid month.
- Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0832' (August 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3208'; the file repeats '0832', which read as YYMM is month '32' - not a valid month.
- Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0232' (February 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3202'; the file repeats '0232', which read as YYMM is month '32' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-015279](#tc-015279), step 2, `TD-TC-015279.step2.timeout-reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0330",
// expected
"CardDiscretionaryBlockData": "3003",  // INFO: the wire message sends AccountNumber '=' this value: 5532709877015216=0330; D-16: expiry as YYMM - the original's MMYY 0330 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (24 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 24 test cases of the run with this defect (click to expand)</summary>

[TC-015297](#tc-015297), [TC-015328](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L62), [TC-015356](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L87), [TC-015361](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L91), [TC-015363](#tc-015363), [TC-015365](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L95), [TC-015393](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L120), [TC-015421](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L144), [TC-015449](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L168), [TC-015462](#tc-015462), [TC-015463](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L179), [TC-015467](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L183), [TC-015468](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L184), [TC-015476](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L191), [TC-015506](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L217), [TC-015511](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L221), [TC-015515](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L225), [TC-015518](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L228), [TC-015521](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L231), [TC-015524](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L234), [TC-015527](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L237), [TC-015530](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L240), [TC-015533](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L243), [TC-015573](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L280)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015297](#tc-015297) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L31)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined | Response / oracle check: Purchase/Capture -> declined (issuer decline) | [TD-TC-015297.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json) |
| [TC-015462](#tc-015462) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L178)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015462.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json), [TD-TC-015462.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json) |
| [TC-015363](#tc-015363) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L93)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PULSE PINless POS Debit card (transaction not supported) -> declined | [TD-TC-015363.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015297 | 1 | [TD-TC-015297.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-015462 | 1 | [TD-TC-015462.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-015462 | 2 | [TD-TC-015462.step2.timeout-reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-015363 | 1 | [TD-TC-015363.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json#L10) → `Standard Message Data Segment → PromptCode` | `C001` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '001' = see Appendix E.

### Why this is a defect

- '0001' has Card Type '001', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))

**Test data excerpt - [TC-015297](#tc-015297), step 1, `TD-TC-015297.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
```

<a id="d3"></a>

## Defect 3: Card read from the chip or stripe, but the card data is only an MMYY expiry

**Priority:** High · **Kind:** Test data defect · **Test cases:** 5 shown (55 in the run) · **Defect id:** D-13 (also in 27-11 (4 test cases))

<details><summary>All 55 test cases of the run with this defect (click to expand)</summary>

[TC-015279](#tc-015279), [TC-015280](#tc-015280), [TC-015284](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L18), [TC-015285](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L19), [TC-015286](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L20), [TC-015287](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L21), [TC-015288](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L22), [TC-015289](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L23), [TC-015290](#tc-015290), [TC-015311](#tc-015311), [TC-015312](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L46), [TC-015317](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L51), [TC-015318](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L52), [TC-015319](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L53), [TC-015320](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L54), [TC-015321](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L55), [TC-015322](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L56), [TC-015323](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L57), [TC-015341](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L73), [TC-015342](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L74), [TC-015346](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L77), [TC-015347](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L78), [TC-015348](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L79), [TC-015349](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L80), [TC-015350](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L81), [TC-015351](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L82), [TC-015352](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L83), [TC-015378](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L106), [TC-015379](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L107), [TC-015383](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L110), [TC-015384](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L111), [TC-015385](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L112), [TC-015386](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L113), [TC-015387](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L114), [TC-015388](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L115), [TC-015389](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L116), [TC-015491](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L203), [TC-015492](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L204), [TC-015496](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L207), [TC-015497](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L208), [TC-015498](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L209), [TC-015499](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L210), [TC-015500](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L211), [TC-015501](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L212), [TC-015502](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L213), [TC-015509](#tc-015509), [TC-015513](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L223), [TC-015517](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L227), [TC-015520](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L230), [TC-015532](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L242), [TC-015564](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L274), [TC-015565](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L275), [TC-015566](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L276), [TC-015569](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L277), [TC-015570](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L278)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015279](#tc-015279) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015279.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json), [TD-TC-015279.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json) |
| [TC-015311](#tc-015311) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L45)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015311.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json), [TD-TC-015311.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json) |
| [TC-015280](#tc-015280) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-015280.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json), [TD-TC-015280.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json) |
| [TC-015290](#tc-015290) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L24)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-015290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json), [TD-TC-015290.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step2.totals.json) |
| [TC-015509](#tc-015509) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015509.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json), [TD-TC-015509.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015279 | 1 | [TD-TC-015279.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0330` | Card Discretionary Block Data is not valid |
| TC-015311 | 1 | [TD-TC-015311.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0331` | Card Discretionary Block Data is not valid |
| TC-015280 | 1 | [TD-TC-015280.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0232` | Card Discretionary Block Data is not valid |
| TC-015290 | 1 | [TD-TC-015290.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0730` | Card Discretionary Block Data is not valid |
| TC-015509 | 1 | [TD-TC-015509.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0427` | Card Discretionary Block Data is not valid |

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

**Test data excerpt - [TC-015279](#tc-015279), step 1, `TD-TC-015279.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// actual - line 15
"CardDiscretionaryBlockData": "0330",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 3003 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3003 (YYMM), service code, discretionary data - from the client's test card
```

<a id="d4"></a>

## Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-015363](#tc-015363)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015363](#tc-015363) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L93)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PULSE PINless POS Debit card (transaction not supported) -> declined | [TD-TC-015363.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015363 | - | test case record [test_cases.jsonl line 93](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L93) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PULSE PINless POS Debit card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-015363](#tc-015363), step 1, `TD-TC-015363.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d5"></a>

## Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 11 shown (279 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 279 test cases of the run with this defect (click to expand)</summary>

[TC-015267](#tc-015267), [TC-015268](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L2), [TC-015269](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L3), [TC-015270](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L4), [TC-015271](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L5), [TC-015272](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L6), [TC-015273](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L7), [TC-015274](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L8), [TC-015275](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L9), [TC-015276](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L10), [TC-015277](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L11), [TC-015278](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L12), [TC-015279](#tc-015279), [TC-015280](#tc-015280), [TC-015281](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L15), [TC-015282](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L16), [TC-015283](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L17), [TC-015284](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L18), [TC-015285](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L19), [TC-015286](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L20), [TC-015287](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L21), [TC-015288](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L22), [TC-015289](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L23), [TC-015290](#tc-015290), [TC-015291](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L25), [TC-015292](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L26), [TC-015293](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L27), [TC-015294](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L28), [TC-015295](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L29), [TC-015296](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L30), [TC-015297](#tc-015297), [TC-015298](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L32), [TC-015299](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L33), [TC-015300](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L34), [TC-015301](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L35), [TC-015302](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L36), [TC-015303](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L37), [TC-015304](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L38), [TC-015305](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L39), [TC-015306](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L40), [TC-015307](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L41), [TC-015308](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L42), [TC-015309](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L43), [TC-015310](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L44), [TC-015311](#tc-015311), [TC-015312](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L46), [TC-015313](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L47), [TC-015314](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L48), [TC-015315](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L49), [TC-015316](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L50), [TC-015317](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L51), [TC-015318](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L52), [TC-015319](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L53), [TC-015320](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L54), [TC-015321](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L55), [TC-015322](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L56), [TC-015323](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L57), [TC-015324](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L58), [TC-015325](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L59), [TC-015326](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L60), [TC-015327](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L61), [TC-015328](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L62), [TC-015329](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L63), [TC-015330](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L64), [TC-015332](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L65), [TC-015333](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L66), [TC-015334](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L67), [TC-015335](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L68), [TC-015337](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L69), [TC-015338](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L70), [TC-015339](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L71), [TC-015340](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L72), [TC-015341](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L73), [TC-015342](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L74), [TC-015343](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L75), [TC-015345](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L76), [TC-015346](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L77), [TC-015347](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L78), [TC-015348](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L79), [TC-015349](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L80), [TC-015350](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L81), [TC-015351](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L82), [TC-015352](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L83), [TC-015353](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L84), [TC-015354](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L85), [TC-015355](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L86), [TC-015356](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L87), [TC-015358](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L88), [TC-015359](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L89), [TC-015360](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L90), [TC-015361](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L91), [TC-015362](#tc-015362), [TC-015363](#tc-015363), [TC-015364](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L94), [TC-015365](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L95), [TC-015366](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L96), [TC-015367](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L97), [TC-015369](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L98), [TC-015370](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L99), [TC-015371](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L100), [TC-015372](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L101), [TC-015374](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L102), [TC-015375](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L103), [TC-015376](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L104), [TC-015377](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L105), [TC-015378](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L106), [TC-015379](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L107), [TC-015380](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L108), [TC-015382](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L109), [TC-015383](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L110), [TC-015384](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L111), [TC-015385](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L112), [TC-015386](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L113), [TC-015387](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L114), [TC-015388](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L115), [TC-015389](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L116), [TC-015390](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L117), [TC-015391](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L118), [TC-015392](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L119), [TC-015393](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L120), [TC-015395](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L121), [TC-015397](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L122), [TC-015398](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L123), [TC-015399](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L124), [TC-015400](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L125), [TC-015402](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L126), [TC-015403](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L127), [TC-015404](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L128), [TC-015405](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L129), [TC-015406](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L130), [TC-015407](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L131), [TC-015408](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L132), [TC-015410](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L133), [TC-015411](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L134), [TC-015412](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L135), [TC-015413](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L136), [TC-015414](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L137), [TC-015415](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L138), [TC-015416](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L139), [TC-015417](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L140), [TC-015418](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L141), [TC-015419](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L142), [TC-015420](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L143), [TC-015421](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L144), [TC-015423](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L145), [TC-015425](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L146), [TC-015426](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L147), [TC-015427](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L148), [TC-015428](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L149), [TC-015430](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L150), [TC-015431](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L151), [TC-015432](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L152), [TC-015433](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L153), [TC-015434](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L154), [TC-015435](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L155), [TC-015436](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L156), [TC-015438](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L157), [TC-015439](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L158), [TC-015440](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L159), [TC-015441](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L160), [TC-015442](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L161), [TC-015443](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L162), [TC-015444](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L163), [TC-015445](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L164), [TC-015446](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L165), [TC-015447](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L166), [TC-015448](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L167), [TC-015449](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L168), [TC-015451](#tc-015451), [TC-015453](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L170), [TC-015454](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L171), [TC-015455](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L172), [TC-015456](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L173), [TC-015458](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L174), [TC-015459](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L175), [TC-015460](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L176), [TC-015461](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L177), [TC-015462](#tc-015462), [TC-015463](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L179), [TC-015464](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L180), [TC-015465](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L181), [TC-015466](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L182), [TC-015467](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L183), [TC-015468](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L184), [TC-015469](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L185), [TC-015470](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L186), [TC-015471](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L187), [TC-015472](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L188), [TC-015473](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L189), [TC-015474](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L190), [TC-015476](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L191), [TC-015478](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L192), [TC-015479](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L193), [TC-015480](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L194), [TC-015482](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L195), [TC-015483](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L196), [TC-015484](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L197), [TC-015485](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L198), [TC-015487](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L199), [TC-015488](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L200), [TC-015489](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L201), [TC-015490](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L202), [TC-015491](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L203), [TC-015492](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L204), [TC-015493](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L205), [TC-015495](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L206), [TC-015496](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L207), [TC-015497](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L208), [TC-015498](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L209), [TC-015499](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L210), [TC-015500](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L211), [TC-015501](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L212), [TC-015502](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L213), [TC-015503](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L214), [TC-015504](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L215), [TC-015505](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L216), [TC-015506](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L217), [TC-015508](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L218), [TC-015509](#tc-015509), [TC-015510](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L220), [TC-015511](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L221), [TC-015512](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L222), [TC-015513](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L223), [TC-015514](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L224), [TC-015515](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L225), [TC-015516](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L226), [TC-015517](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L227), [TC-015518](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L228), [TC-015519](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L229), [TC-015520](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L230), [TC-015521](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L231), [TC-015522](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L232), [TC-015523](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L233), [TC-015524](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L234), [TC-015525](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L235), [TC-015526](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L236), [TC-015527](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L237), [TC-015528](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L238), [TC-015529](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L239), [TC-015530](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L240), [TC-015531](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L241), [TC-015532](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L242), [TC-015533](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L243), [TC-015534](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L244), [TC-015535](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L245), [TC-015536](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L246), [TC-015537](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L247), [TC-015538](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L248), [TC-015539](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L249), [TC-015540](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L250) and 29 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015279](#tc-015279) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015279.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json), [TD-TC-015279.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json) |
| [TC-015311](#tc-015311) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L45)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015311.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json), [TD-TC-015311.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json) |
| [TC-015297](#tc-015297) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L31)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined | Response / oracle check: Purchase/Capture -> declined (issuer decline) | [TD-TC-015297.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json) |
| [TC-015462](#tc-015462) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L178)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015462.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json), [TD-TC-015462.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json) |
| [TC-015363](#tc-015363) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L93)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PULSE PINless POS Debit card (transaction not supported) -> declined | [TD-TC-015363.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json) |
| [TC-015267](#tc-015267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015267.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json) |
| [TC-015362](#tc-015362) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L92)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved | Happy path: Purchase Reversal as described on p.86 (support to confirm) | [TD-TC-015362.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json) |
| [TC-015451](#tc-015451) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015451.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json) |
| [TC-015280](#tc-015280) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-015280.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json), [TD-TC-015280.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json) |
| [TC-015290](#tc-015290) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L24)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-015290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json), [TD-TC-015290.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step2.totals.json) |
| [TC-015509](#tc-015509) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015509.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json), [TD-TC-015509.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015279 | - | [TD-TC-015279.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L9), [TD-TC-015279.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015311 | - | [TD-TC-015311.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L9), [TD-TC-015311.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015297 | - | [TD-TC-015297.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015462 | - | [TD-TC-015462.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json#L9), [TD-TC-015462.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015363 | - | [TD-TC-015363.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015267 | - | [TD-TC-015267.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015362 | - | [TD-TC-015362.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015451 | - | [TD-TC-015451.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015280 | - | [TD-TC-015280.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015290 | - | [TD-TC-015290.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015509 | - | [TD-TC-015509.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-015279](#tc-015279), step 1, `TD-TC-015279.step1.purchase.json` (selected fields, actual then expected):**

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

## Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (180 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 180 test cases of the run with this defect (click to expand)</summary>

[TC-015267](#tc-015267), [TC-015268](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L2), [TC-015269](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L3), [TC-015270](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L4), [TC-015271](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L5), [TC-015272](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L6), [TC-015273](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L7), [TC-015274](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L8), [TC-015275](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L9), [TC-015276](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L10), [TC-015277](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L11), [TC-015278](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L12), [TC-015281](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L15), [TC-015282](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L16), [TC-015283](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L17), [TC-015291](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L25), [TC-015292](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L26), [TC-015293](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L27), [TC-015294](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L28), [TC-015295](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L29), [TC-015296](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L30), [TC-015298](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L32), [TC-015299](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L33), [TC-015300](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L34), [TC-015301](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L35), [TC-015302](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L36), [TC-015303](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L37), [TC-015304](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L38), [TC-015305](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L39), [TC-015306](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L40), [TC-015307](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L41), [TC-015308](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L42), [TC-015309](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L43), [TC-015310](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L44), [TC-015313](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L47), [TC-015314](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L48), [TC-015315](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L49), [TC-015316](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L50), [TC-015324](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L58), [TC-015325](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L59), [TC-015326](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L60), [TC-015327](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L61), [TC-015329](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L63), [TC-015330](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L64), [TC-015332](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L65), [TC-015333](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L66), [TC-015334](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L67), [TC-015335](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L68), [TC-015337](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L69), [TC-015338](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L70), [TC-015339](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L71), [TC-015340](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L72), [TC-015343](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L75), [TC-015345](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L76), [TC-015353](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L84), [TC-015354](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L85), [TC-015355](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L86), [TC-015358](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L88), [TC-015359](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L89), [TC-015360](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L90), [TC-015362](#tc-015362), [TC-015364](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L94), [TC-015366](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L96), [TC-015367](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L97), [TC-015369](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L98), [TC-015370](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L99), [TC-015371](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L100), [TC-015372](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L101), [TC-015374](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L102), [TC-015375](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L103), [TC-015376](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L104), [TC-015377](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L105), [TC-015380](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L108), [TC-015382](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L109), [TC-015390](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L117), [TC-015391](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L118), [TC-015392](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L119), [TC-015395](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L121), [TC-015397](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L122), [TC-015398](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L123), [TC-015399](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L124), [TC-015400](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L125), [TC-015402](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L126), [TC-015403](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L127), [TC-015404](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L128), [TC-015405](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L129), [TC-015408](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L132), [TC-015410](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L133), [TC-015418](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L141), [TC-015419](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L142), [TC-015420](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L143), [TC-015423](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L145), [TC-015425](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L146), [TC-015426](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L147), [TC-015427](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L148), [TC-015428](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L149), [TC-015430](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L150), [TC-015431](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L151), [TC-015432](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L152), [TC-015433](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L153), [TC-015436](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L156), [TC-015438](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L157), [TC-015446](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L165), [TC-015447](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L166), [TC-015448](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L167), [TC-015451](#tc-015451), [TC-015453](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L170), [TC-015454](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L171), [TC-015455](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L172), [TC-015456](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L173), [TC-015458](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L174), [TC-015459](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L175), [TC-015460](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L176), [TC-015461](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L177), [TC-015464](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L180), [TC-015465](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L181), [TC-015466](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L182), [TC-015469](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L185), [TC-015470](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L186), [TC-015471](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L187), [TC-015472](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L188), [TC-015473](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L189), [TC-015474](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L190), [TC-015478](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L192), [TC-015479](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L193), [TC-015480](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L194), [TC-015482](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L195), [TC-015483](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L196), [TC-015484](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L197), [TC-015485](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L198), [TC-015487](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L199), [TC-015488](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L200), [TC-015489](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L201), [TC-015490](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L202), [TC-015493](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L205), [TC-015495](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L206), [TC-015503](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L214), [TC-015504](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L215), [TC-015505](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L216), [TC-015508](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L218), [TC-015510](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L220), [TC-015512](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L222), [TC-015514](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L224), [TC-015516](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L226), [TC-015519](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L229), [TC-015522](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L232), [TC-015525](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L235), [TC-015528](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L238), [TC-015529](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L239), [TC-015531](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L241), [TC-015534](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L244), [TC-015535](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L245), [TC-015536](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L246), [TC-015537](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L247), [TC-015538](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L248), [TC-015539](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L249), [TC-015540](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L250), [TC-015541](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L251), [TC-015542](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L252), [TC-015543](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L253), [TC-015544](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L254), [TC-015545](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L255), [TC-015546](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L256), [TC-015547](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L257), [TC-015548](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L258), [TC-015549](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L259), [TC-015550](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L260), [TC-015551](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L261), [TC-015552](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L262), [TC-015553](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L263), [TC-015554](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L264), [TC-015555](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L265), [TC-015556](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L266), [TC-015557](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L267), [TC-015558](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L268), [TC-015559](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L269), [TC-015560](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L270), [TC-015561](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L271), [TC-015562](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L272), [TC-015563](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L273)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015267](#tc-015267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015267.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json) |
| [TC-015362](#tc-015362) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L92)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved | Happy path: Purchase Reversal as described on p.86 (support to confirm) | [TD-TC-015362.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json) |
| [TC-015451](#tc-015451) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015451.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015267 | 1 | [TD-TC-015267.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-015362 | 1 | [TD-TC-015362.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-015362 | 1 | [TD-TC-015362.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `(empty)` | Approval Number is empty |
| TC-015451 | 1 | [TD-TC-015451.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-015451 | 1 | [TD-TC-015451.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
- Populate Approval Number.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Why this is a defect

- '0001' has Card Type '001', not 020 (Credit).
- The field is empty, but the Approval Number is required on a reversal.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Required on reversals for matching information to the original purchase." ([ATL105 text line 21569](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21569))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Fixed length of six alphanumeric characters; space-filled" ([ATL105 text line 21567](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21567))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))

**Test data excerpt - [TC-015267](#tc-015267), step 1, `TD-TC-015267.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
```

<a id="d7"></a>

## Defect 7: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (9 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 9 test cases of the run with this defect (click to expand)</summary>

[TC-015280](#tc-015280), [TC-015312](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L46), [TC-015342](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L74), [TC-015379](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L107), [TC-015407](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L131), [TC-015435](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L155), [TC-015463](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L179), [TC-015492](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L204), [TC-015572](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L279)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015280](#tc-015280) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-015280.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json), [TD-TC-015280.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015280 | 2 | [TD-TC-015280.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-015280](#tc-015280), step 2, `TD-TC-015280.step2.timeout-reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // C-07: recalculate: 059 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821002",
// expected
"TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step 1 ('JX41894821001') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step 1)
```

<a id="d8"></a>

## Defect 8: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 7 shown (86 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 86 test cases of the run with this defect (click to expand)</summary>

[TC-015267](#tc-015267), [TC-015268](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L2), [TC-015269](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L3), [TC-015270](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L4), [TC-015271](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L5), [TC-015272](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L6), [TC-015273](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L7), [TC-015274](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L8), [TC-015275](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L9), [TC-015276](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L10), [TC-015277](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L11), [TC-015278](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L12), [TC-015279](#tc-015279), [TC-015280](#tc-015280), [TC-015281](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L15), [TC-015282](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L16), [TC-015283](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L17), [TC-015284](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L18), [TC-015285](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L19), [TC-015286](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L20), [TC-015287](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L21), [TC-015288](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L22), [TC-015289](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L23), [TC-015290](#tc-015290), [TC-015291](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L25), [TC-015292](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L26), [TC-015293](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L27), [TC-015294](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L28), [TC-015295](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L29), [TC-015296](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L30), [TC-015297](#tc-015297), [TC-015298](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L32), [TC-015299](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L33), [TC-015300](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L34), [TC-015301](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L35), [TC-015302](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L36), [TC-015303](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L37), [TC-015304](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L38), [TC-015305](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L39), [TC-015306](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L40), [TC-015307](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L41), [TC-015308](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L42), [TC-015309](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L43), [TC-015310](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L44), [TC-015311](#tc-015311), [TC-015312](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L46), [TC-015313](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L47), [TC-015314](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L48), [TC-015315](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L49), [TC-015316](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L50), [TC-015317](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L51), [TC-015318](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L52), [TC-015319](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L53), [TC-015320](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L54), [TC-015321](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L55), [TC-015322](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L56), [TC-015323](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L57), [TC-015324](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L58), [TC-015325](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L59), [TC-015326](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L60), [TC-015327](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L61), [TC-015328](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L62), [TC-015329](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L63), [TC-015508](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L218), [TC-015509](#tc-015509), [TC-015510](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L220), [TC-015511](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L221), [TC-015512](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L222), [TC-015513](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L223), [TC-015514](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L224), [TC-015515](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L225), [TC-015534](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L244), [TC-015535](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L245), [TC-015541](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L251), [TC-015542](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L252), [TC-015543](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L253), [TC-015544](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L254), [TC-015550](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L260), [TC-015551](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L261), [TC-015557](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L267), [TC-015558](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L268), [TC-015564](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L274), [TC-015565](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L275), [TC-015566](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L276), [TC-015569](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L277), [TC-015570](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L278)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015279](#tc-015279) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015279.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json), [TD-TC-015279.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json) |
| [TC-015311](#tc-015311) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L45)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015311.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json), [TD-TC-015311.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json) |
| [TC-015297](#tc-015297) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L31)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined | Response / oracle check: Purchase/Capture -> declined (issuer decline) | [TD-TC-015297.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json) |
| [TC-015267](#tc-015267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015267.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json) |
| [TC-015280](#tc-015280) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-015280.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json), [TD-TC-015280.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json) |
| [TC-015290](#tc-015290) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L24)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-015290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json), [TD-TC-015290.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step2.totals.json) |
| [TC-015509](#tc-015509) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015509.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json), [TD-TC-015509.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015279 | - | [TD-TC-015279.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015279 | - | [TD-TC-015279.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=C8F8CC91E0E2FCE1, 9F36=8C58, 9F37=AE1A2599, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015311 | - | [TD-TC-015311.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015311 | - | [TD-TC-015311.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=7A0A8A604DDBB1CB, 9F36=B283, 9F37=44F6913F, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015311 | - | [TD-TC-015311.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-015297 | - | [TD-TC-015297.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015297 | - | [TD-TC-015297.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L85) → `EMV Request Data Segment → EMVChipData` | `9F26=90B09067DF6CAE7A, 9F36=3F06, 9F37=17113762, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015267 | - | [TD-TC-015267.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015267 | - | [TD-TC-015267.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json#L85) → `EMV Request Data Segment → EMVChipData` | `9F26=4B9664D655A0C19E, 9F36=5853, 9F37=5A615FC8, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015280 | - | [TD-TC-015280.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015280 | - | [TD-TC-015280.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=6E3F66C13FF17D3C, 9F36=0DA4, 9F37=93A6EE62, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015290 | - | [TD-TC-015290.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015290 | - | [TD-TC-015290.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=54075DC04C7C8C72, 9F36=955A, 9F37=2EB1C828, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015509 | - | [TD-TC-015509.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015509 | - | [TD-TC-015509.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=EB0540795A4A8C59, 9F36=07E9, 9F37=82EBBA9C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

## Defect 9: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 7 shown (108 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 108 test cases of the run with this defect (click to expand)</summary>

[TC-015279](#tc-015279), [TC-015280](#tc-015280), [TC-015284](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L18), [TC-015285](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L19), [TC-015286](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L20), [TC-015287](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L21), [TC-015288](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L22), [TC-015289](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L23), [TC-015290](#tc-015290), [TC-015291](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L25), [TC-015297](#tc-015297), [TC-015311](#tc-015311), [TC-015312](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L46), [TC-015315](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L49), [TC-015317](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L51), [TC-015318](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L52), [TC-015319](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L53), [TC-015320](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L54), [TC-015321](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L55), [TC-015322](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L56), [TC-015323](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L57), [TC-015328](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L62), [TC-015341](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L73), [TC-015342](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L74), [TC-015346](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L77), [TC-015347](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L78), [TC-015348](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L79), [TC-015349](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L80), [TC-015350](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L81), [TC-015351](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L82), [TC-015352](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L83), [TC-015353](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L84), [TC-015356](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L87), [TC-015378](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L106), [TC-015379](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L107), [TC-015383](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L110), [TC-015384](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L111), [TC-015385](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L112), [TC-015386](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L113), [TC-015387](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L114), [TC-015388](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L115), [TC-015389](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L116), [TC-015390](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L117), [TC-015393](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L120), [TC-015406](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L130), [TC-015407](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L131), [TC-015411](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L134), [TC-015412](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L135), [TC-015413](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L136), [TC-015414](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L137), [TC-015415](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L138), [TC-015416](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L139), [TC-015417](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L140), [TC-015418](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L141), [TC-015421](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L144), [TC-015434](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L154), [TC-015435](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L155), [TC-015439](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L158), [TC-015440](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L159), [TC-015441](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L160), [TC-015442](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L161), [TC-015443](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L162), [TC-015444](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L163), [TC-015445](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L164), [TC-015446](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L165), [TC-015449](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L168), [TC-015462](#tc-015462), [TC-015463](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L179), [TC-015466](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L182), [TC-015467](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L183), [TC-015468](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L184), [TC-015469](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L185), [TC-015470](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L186), [TC-015471](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L187), [TC-015472](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L188), [TC-015476](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L191), [TC-015491](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L203), [TC-015492](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L204), [TC-015496](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L207), [TC-015497](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L208), [TC-015498](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L209), [TC-015499](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L210), [TC-015500](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L211), [TC-015501](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L212), [TC-015502](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L213), [TC-015503](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L214), [TC-015506](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L217), [TC-015509](#tc-015509), [TC-015511](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L221), [TC-015513](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L223), [TC-015515](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L225), [TC-015517](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L227), [TC-015518](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L228), [TC-015520](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L230), [TC-015521](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L231), [TC-015523](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L233), [TC-015524](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L234), [TC-015526](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L236), [TC-015527](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L237), [TC-015529](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L239), [TC-015530](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L240), [TC-015532](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L242), [TC-015533](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L243), [TC-015564](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L274), [TC-015565](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L275), [TC-015566](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L276), [TC-015569](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L277), [TC-015570](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L278)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015279](#tc-015279) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015279.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json), [TD-TC-015279.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json) |
| [TC-015311](#tc-015311) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L45)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015311.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json), [TD-TC-015311.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json) |
| [TC-015297](#tc-015297) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L31)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined | Response / oracle check: Purchase/Capture -> declined (issuer decline) | [TD-TC-015297.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json) |
| [TC-015462](#tc-015462) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L178)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015462.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json), [TD-TC-015462.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json) |
| [TC-015280](#tc-015280) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-015280.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json), [TD-TC-015280.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json) |
| [TC-015290](#tc-015290) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L24)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-015290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json), [TD-TC-015290.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step2.totals.json) |
| [TC-015509](#tc-015509) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015509.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json), [TD-TC-015509.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015279 | 1 | [TD-TC-015279.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532709877015216` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015279 | 2 | [TD-TC-015279.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532709877015216` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015311 | 1 | [TD-TC-015311.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533314580665362` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015311 | 2 | [TD-TC-015311.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533314580665362` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015297 | 1 | [TD-TC-015297.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L14) → `Standard Message Data Segment → AccountNumber` | `5117016198165024` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015297 | 1 | [TD-TC-015297.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `280220111499975` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-015462 | 1 | [TD-TC-015462.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564701884628264` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015462 | 2 | [TD-TC-015462.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564701884628264` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015280 | 1 | [TD-TC-015280.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567116104165996` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015280 | 2 | [TD-TC-015280.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567116104165996` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015290 | 1 | [TD-TC-015290.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567436139208300` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015509 | 1 | [TD-TC-015509.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | `5569613823481454` | Declared stand-in (awaiting_client_value): Account Number |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-015279.step1.purchase.meta.json lists AccountNumber = '5532709877015216' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532709877015216'.
- Declared stand-in: test_data_meta/TD-TC-015279.step2.timeout-reversal.meta.json lists AccountNumber = '5532709877015216' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532709877015216'.
- Declared stand-in: test_data_meta/TD-TC-015297.meta.json lists AccountNumber = '5117016198165024' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5117016198165024'.
- Declared stand-in: test_data_meta/TD-TC-015297.meta.json lists CardDiscretionaryBlockData = '280220111499975' as awaiting_client_value (replaced by client outcome test card (config/test_data/issuer_outcome_profiles.json)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '280220111499975'.
- Declared stand-in: test_data_meta/TD-TC-015509.step1.return.meta.json lists AccountNumber = '5569613823481454' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569613823481454'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-015279](#tc-015279), step 1, `TD-TC-015279.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5532709877015216",
// expected
"AccountNumber": "5532709877015216",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d10"></a>

## Defect 10: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (28 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 28 test cases of the run with this defect (click to expand)</summary>

[TC-015451](#tc-015451), [TC-015453](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L170), [TC-015454](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L171), [TC-015455](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L172), [TC-015456](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L173), [TC-015458](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L174), [TC-015459](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L175), [TC-015460](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L176), [TC-015461](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L177), [TC-015462](#tc-015462), [TC-015463](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L179), [TC-015464](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L180), [TC-015465](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L181), [TC-015466](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L182), [TC-015467](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L183), [TC-015468](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L184), [TC-015469](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L185), [TC-015470](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L186), [TC-015471](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L187), [TC-015472](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L188), [TC-015473](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L189), [TC-015474](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L190), [TC-015476](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L191), [TC-015478](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L192), [TC-015479](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L193), [TC-015528](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L238), [TC-015529](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L239), [TC-015530](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L240)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015462](#tc-015462) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L178)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined | [TD-TC-015462.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json), [TD-TC-015462.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json) |
| [TC-015451](#tc-015451) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015451.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015462 | - | Card Discretionary Block Data (entry mode 10 steps) | `0832` | Expiry format for stored credentials is not stated |
| TC-015451 | - | Card Discretionary Block Data (entry mode 10 steps) | `1127` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d11"></a>

## Defect 11: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (68 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 68 test cases of the run with this defect (click to expand)</summary>

[TC-015284](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L18), [TC-015285](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L19), [TC-015287](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L21), [TC-015288](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L22), [TC-015289](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L23), [TC-015317](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L51), [TC-015318](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L52), [TC-015320](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L54), [TC-015321](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L55), [TC-015322](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L56), [TC-015346](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L77), [TC-015347](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L78), [TC-015349](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L80), [TC-015350](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L81), [TC-015351](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L82), [TC-015362](#tc-015362), [TC-015364](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L94), [TC-015366](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L96), [TC-015383](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L110), [TC-015384](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L111), [TC-015386](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L113), [TC-015387](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L114), [TC-015388](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L115), [TC-015411](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L134), [TC-015412](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L135), [TC-015414](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L137), [TC-015415](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L138), [TC-015416](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L139), [TC-015439](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L158), [TC-015440](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L159), [TC-015442](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L161), [TC-015443](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L162), [TC-015444](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L163), [TC-015466](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L182), [TC-015467](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L183), [TC-015469](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L185), [TC-015470](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L186), [TC-015471](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L187), [TC-015496](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L207), [TC-015497](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L208), [TC-015499](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L210), [TC-015500](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L211), [TC-015501](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L212), [TC-015508](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L218), [TC-015509](#tc-015509), [TC-015510](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L220), [TC-015512](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L222), [TC-015513](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L223), [TC-015514](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L224), [TC-015516](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L226), [TC-015517](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L227), [TC-015519](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L229), [TC-015520](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L230), [TC-015522](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L232), [TC-015523](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L233), [TC-015525](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L235), [TC-015526](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L236), [TC-015528](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L238), [TC-015529](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L239), [TC-015531](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L241), [TC-015532](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L242), [TC-015550](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L260), [TC-015551](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L261), [TC-015552](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L262), [TC-015553](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L263), [TC-015554](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L264), [TC-015555](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L265), [TC-015556](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L266)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015362](#tc-015362) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L92)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved | Happy path: Purchase Reversal as described on p.86 (support to confirm) | [TD-TC-015362.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json) |
| [TC-015509](#tc-015509) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015509.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json), [TD-TC-015509.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015362 | - | test case record [test_cases.jsonl line 92](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L92) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |
| TC-015509 | - | test case record [test_cases.jsonl line 219](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

<a id="d12"></a>

## Defect 12: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 2 shown (16 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 16 test cases of the run with this defect (click to expand)</summary>

[TC-015290](#tc-015290), [TC-015323](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L57), [TC-015352](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L83), [TC-015389](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L116), [TC-015417](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L140), [TC-015445](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L164), [TC-015472](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L188), [TC-015502](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L213), [TC-015509](#tc-015509), [TC-015513](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L223), [TC-015517](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L227), [TC-015520](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L230), [TC-015523](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L233), [TC-015526](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L236), [TC-015529](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L239), [TC-015532](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L242)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015290](#tc-015290) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L24)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-015290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json), [TD-TC-015290.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step2.totals.json) |
| [TC-015509](#tc-015509) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015509.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json), [TD-TC-015509.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015290 | 2 | [TD-TC-015290.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step2.totals.json#L5) → `Totals Data Segment` | `SFBAHVSD, IM90SZIA, XH572LK8` | The device version fields of the Totals Request are generated values |
| TC-015509 | 2 | [TD-TC-015509.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json#L5) → `Totals Data Segment` | `8RXJI81B, GYQUPF4X, RU5JEQX3` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-015290](#tc-015290), step 2, `TD-TC-015290.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
```

<a id="d13"></a>

## Defect 13: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-015509](#tc-015509), [TC-015513](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L223), [TC-015517](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L227), [TC-015520](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L230), [TC-015523](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L233), [TC-015526](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L236), [TC-015529](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L239), [TC-015532](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L242)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015509](#tc-015509) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015509.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json), [TD-TC-015509.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015509 | 2 | [TD-TC-015509.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-015509](#tc-015509), step 2, `TD-TC-015509.step2.totals.json` (selected fields, actual then expected):**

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

[TC-015268](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L2), [TC-015274](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L8), [TC-015275](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L9), [TC-015281](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L15), [TC-015300](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L34), [TC-015306](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L40), [TC-015307](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L41), [TC-015313](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L47), [TC-015330](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L64), [TC-015337](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L69), [TC-015343](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L75), [TC-015367](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L97), [TC-015374](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L102), [TC-015380](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L108), [TC-015395](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L121), [TC-015402](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L126), [TC-015408](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L132), [TC-015423](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L145), [TC-015430](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L150), [TC-015436](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L156), [TC-015451](#tc-015451), [TC-015458](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L174), [TC-015464](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L180), [TC-015480](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L194), [TC-015487](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L199), [TC-015493](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L205), [TC-015564](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L274), [TC-015565](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L275), [TC-015566](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L276), [TC-015569](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L277), [TC-015570](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L278), [TC-015573](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L280)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015451](#tc-015451) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015451.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015451 | - | test case record [test_cases.jsonl line 169](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L169) → `spec_basis[6]` | `spec_basis[6]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-015279](#tc-015279), [TC-015311](#tc-015311), [TC-015462](#tc-015462), [TC-015363](#tc-015363), [TC-015362](#tc-015362), [TC-015280](#tc-015280) | `5532709877015216 / 0330` | [TD-TC-015279.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L14), [TD-TC-015279.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532709877015216=0330. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-015279](#tc-015279), [TC-015311](#tc-015311), [TC-015462](#tc-015462) | `000002` | [TD-TC-015279.step2.timeout-reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `152791`). |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-015363](#tc-015363) | `(empty)` | [TD-TC-015363.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-015280](#tc-015280) | `JX41894821002` | [TD-TC-015280.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-015279"></a>

### TC-015279 (BR9_TS1_TC15) - Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code no response; step 2 sends `Z020` (Time-out Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 13](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13) · **Every field against ATL105:** [Result_MD_Folder/TC-015279.md](Result_MD_Folder/TC-015279.md) · **Step-by-step guide:** [TC-015279-Manual-Validation.md](Manual%20Validation/TC-015279-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0330` | [TD-TC-015279.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0330` | [TD-TC-015279.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3003` - the expiry as YYMM (the original's MMYY `0330` with month and year swapped), as every follow-on transaction sends it. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015279.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=C8F8CC91E0E2FCE1, 9F36=8C58, 9F37=AE1A2599, 95=8000008000` | [TD-TC-015279.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015279.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L9), [TD-TC-015279.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532709877015216` | [TD-TC-015279.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532709877015216` | [TD-TC-015279.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-015279.step2.timeout-reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `152791`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532709877015216 / 0330` | [TD-TC-015279.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L14), [TD-TC-015279.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532709877015216=0330. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015279.step1.purchase.json (click to expand)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5532709877015216",
      "CardDiscretionaryBlockData": "0330",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152791",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601129C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C8F8CC91E0E2FCE19F2701809F3303E0F0C89F34035E03029F3501229F36028C589F3704AE1A25999F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015279.step1.purchase.json (changed lines end with //)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5532709877015216",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3003 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3003 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152791",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601129C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C8F8CC91E0E2FCE19F2701809F3303E0F0C89F34035E03029F3501229F36028C589F3704AE1A25999F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015279.step2.timeout-reversal.json (click to expand)</summary>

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
        "TransactionType": "Z",
        "CardType": "020"
      },
      "AccountNumber": "5532709877015216",
      "CardDiscretionaryBlockData": "0330",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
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

<details open><summary>Test data - expected, step 2: TD-TC-015279.step2.timeout-reversal.json (changed lines end with //)</summary>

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
        "TransactionType": "Z",
        "CardType": "020"
      },
      "AccountNumber": "5532709877015216",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3003",  // INFO: the wire message sends AccountNumber '=' this value: 5532709877015216=0330; D-16: expiry as YYMM - the original's MMYY 0330 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('152791') on purpose - the rule this negative test breaks; keep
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

<a id="tc-015311"></a>

### TC-015311 (BR9_TS2_TC15) - Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code no response; step 2 sends `Z020` (Time-out Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 45](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L45) · **Every field against ATL105:** [Result_MD_Folder/TC-015311.md](Result_MD_Folder/TC-015311.md) · **Step-by-step guide:** [TC-015311-Manual-Validation.md](Manual%20Validation/TC-015311-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0331` | [TD-TC-015311.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0331` | [TD-TC-015311.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3103` - the expiry as YYMM (the original's MMYY `0331` with month and year swapped), as every follow-on transaction sends it. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015311.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=7A0A8A604DDBB1CB, 9F36=B283, 9F37=44F6913F, 95=8000008000` | [TD-TC-015311.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-015311.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015311.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L9), [TD-TC-015311.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533314580665362` | [TD-TC-015311.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533314580665362` | [TD-TC-015311.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-015311.step2.timeout-reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `153111`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533314580665362 / 0331` | [TD-TC-015311.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json#L14), [TD-TC-015311.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533314580665362=0331. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015311.step1.purchase.json (click to expand)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5533314580665362",
      "CardDiscretionaryBlockData": "0331",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "153111",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087A0A8A604DDBB1CB9F2701809F3303E0F0C89F34035E03029F3501229F3602B2839F370444F6913F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015311.step1.purchase.json (changed lines end with //)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5533314580665362",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3103 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3103 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "153111",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087A0A8A604DDBB1CB9F2701809F3303E0F0C89F34035E03029F3501229F3602B2839F370444F6913F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015311.step2.timeout-reversal.json (click to expand)</summary>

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
        "TransactionType": "Z",
        "CardType": "020"
      },
      "AccountNumber": "5533314580665362",
      "CardDiscretionaryBlockData": "0331",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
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

<details open><summary>Test data - expected, step 2: TD-TC-015311.step2.timeout-reversal.json (changed lines end with //)</summary>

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
        "TransactionType": "Z",
        "CardType": "020"
      },
      "AccountNumber": "5533314580665362",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3103",  // INFO: the wire message sends AccountNumber '=' this value: 5533314580665362=0331; D-16: expiry as YYMM - the original's MMYY 0331 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('153111') on purpose - the rule this negative test breaks; keep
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

<a id="tc-015297"></a>

### TC-015297 (BR9_TS1_TC33) - Response / oracle check: Purchase/Capture -> declined (issuer decline)

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 31](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L31) · **Every field against ATL105:** [Result_MD_Folder/TC-015297.md](Result_MD_Folder/TC-015297.md) · **Step-by-step guide:** [TC-015297-Manual-Validation.md](Manual%20Validation/TC-015297-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-015297.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015297.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=90B09067DF6CAE7A, 9F36=3F06, 9F37=17113762, 95=8000008000` | [TD-TC-015297.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L85) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015297.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5117016198165024` | [TD-TC-015297.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `280220111499975` | [TD-TC-015297.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-015297.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5117016198165024",
      "CardDiscretionaryBlockData": "280220111499975",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152971",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601219C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260890B09067DF6CAE7A9F2701809F3303E0F0C89F34035E03029F3501229F36023F069F3704171137629F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015297.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5117016198165024",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "280220111499975",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152971",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601219C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260890B09067DF6CAE7A9F2701809F3303E0F0C89F34035E03029F3501229F36023F069F3704171137629F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-015462"></a>

### TC-015462 (BR9_TS7_TC10) - Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code no response; step 2 sends `Z020` (Time-out Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 178](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L178) · **Every field against ATL105:** [Result_MD_Folder/TC-015462.md](Result_MD_Folder/TC-015462.md) · **Step-by-step guide:** [TC-015462-Manual-Validation.md](Manual%20Validation/TC-015462-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-015462.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0832` | [TD-TC-015462.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3208` - the expiry as YYMM (the original's MMYY `0832` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-015462.step2.timeout-reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015462.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json#L9), [TD-TC-015462.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564701884628264` | [TD-TC-015462.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564701884628264` | [TD-TC-015462.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0832` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-015462.step2.timeout-reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `154621`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564701884628264 / 0832` | [TD-TC-015462.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L14), [TD-TC-015462.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564701884628264=0832. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015462.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5564701884628264",
      "CardDiscretionaryBlockData": "0832",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "154621",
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

<details open><summary>Test data - expected, step 1: TD-TC-015462.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564701884628264",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0832",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "154621",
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

<details><summary>Test data - actual, step 2: TD-TC-015462.step2.timeout-reversal.json (click to expand)</summary>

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
        "TransactionType": "Z",
        "CardType": "020"
      },
      "AccountNumber": "5564701884628264",
      "CardDiscretionaryBlockData": "0832",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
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

<details open><summary>Test data - expected, step 2: TD-TC-015462.step2.timeout-reversal.json (changed lines end with //)</summary>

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
        "TransactionType": "Z",
        "CardType": "020"
      },
      "AccountNumber": "5564701884628264",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3208",  // INFO: the wire message sends AccountNumber '=' this value: 5564701884628264=0832; D-16: expiry as YYMM - the original's MMYY 0832 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('154621') on purpose - the rule this negative test breaks; keep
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

<a id="tc-015363"></a>

### TC-015363 (BR9_TS3_TC30) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PULSE PINless POS Debit card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C001` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 93](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L93) · **Every field against ATL105:** [Result_MD_Folder/TC-015363.md](Result_MD_Folder/TC-015363.md) · **Step-by-step guide:** [TC-015363-Manual-Validation.md](Manual%20Validation/TC-015363-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C001` | [TD-TC-015363.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '001' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PULSE PINless POS Debit card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 93](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L93) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015363.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-015363.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568397158424179 / 2901` | [TD-TC-015363.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json#L14), [TD-TC-015363.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568397158424179=2901. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015363.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "C",
        "CardType": "001"
      },
      "AccountNumber": "5568397158424179",
      "CardDiscretionaryBlockData": "2901",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "153631",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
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
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015363.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '001' = see Appendix E.
        "TransactionType": "C",
        "CardType": "001"
      },
      "AccountNumber": "5568397158424179",
      "CardDiscretionaryBlockData": "2901",  // INFO: the wire message sends AccountNumber '=' this value: 5568397158424179=2901
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "153631",
      "ApprovalNumber": "",  // N-01: different from step None ('Populate Approval Number.') on purpose - the rule this negative test breaks; keep
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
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
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-015267"></a>

### TC-015267 (BR9_TS1_TC3) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-015267.md](Result_MD_Folder/TC-015267.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-015267.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015267.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=4B9664D655A0C19E, 9F36=5853, 9F37=5A615FC8, 95=8000008000` | [TD-TC-015267.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json#L85) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015267.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-015267.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5562714365202345",
      "CardDiscretionaryBlockData": "28102019059385889512",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152671",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084B9664D655A0C19E9F2701809F3303E0F0C89F34035E03029F3501229F360258539F37045A615FC89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015267.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5562714365202345",
      "CardDiscretionaryBlockData": "28102019059385889512",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152671",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084B9664D655A0C19E9F2701809F3303E0F0C89F34035E03029F3501229F360258539F37045A615FC89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-015362"></a>

### TC-015362 (BR9_TS3_TC29) - Happy path: Purchase Reversal as described on p.86 (support to confirm)

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved. **What the test does:** step 1 sends `8001` (Purchase reversal), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 92](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L92) · **Every field against ATL105:** [Result_MD_Folder/TC-015362.md](Result_MD_Folder/TC-015362.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-015362.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| D-11 | Approval Number is empty | Test data defect | `(empty)` | [TD-TC-015362.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Populate Approval Number. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 92](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L92) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015362.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560943858034236 / 3012` | [TD-TC-015362.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json#L14), [TD-TC-015362.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560943858034236=3012. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015362.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5560943858034236",
      "CardDiscretionaryBlockData": "3012",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "153621",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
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
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015362.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5560943858034236",
      "CardDiscretionaryBlockData": "3012",  // INFO: the wire message sends AccountNumber '=' this value: 5560943858034236=3012
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "153621",
      "ApprovalNumber": "",  // D-11: Populate Approval Number.
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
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
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-015451"></a>

### TC-015451 (BR9_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 169](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L169) · **Every field against ATL105:** [Result_MD_Folder/TC-015451.md](Result_MD_Folder/TC-015451.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-015451.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-015451.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json#L58) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 169](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L169) → `spec_basis[6]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015451.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1127` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-015451.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560910477873427",
      "CardDiscretionaryBlockData": "1127",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "154511",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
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

<details open><summary>Test data - expected, step 1: TD-TC-015451.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560910477873427",
      "CardDiscretionaryBlockData": "1127",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "154511",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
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

<a id="tc-015280"></a>

### TC-015280 (BR9_TS1_TC16) - Single rule broken: Purchase/Capture -> Time-out Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code no response; step 2 sends `Z020` (Time-out Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L14) · **Every field against ATL105:** [Result_MD_Folder/TC-015280.md](Result_MD_Folder/TC-015280.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0232` | [TD-TC-015280.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0232` | [TD-TC-015280.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3202` - the expiry as YYMM (the original's MMYY `0232` with month and year swapped), as every follow-on transaction sends it. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015280.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=6E3F66C13FF17D3C, 9F36=0DA4, 9F37=93A6EE62, 95=8000008000` | [TD-TC-015280.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015280.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567116104165996` | [TD-TC-015280.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567116104165996` | [TD-TC-015280.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-015280.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-015280.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567116104165996 / 0232` | [TD-TC-015280.step2.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L14), [TD-TC-015280.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567116104165996=0232. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015280.step1.purchase.json (click to expand)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5567116104165996",
      "CardDiscretionaryBlockData": "0232",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152801",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601129C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086E3F66C13FF17D3C9F2701809F3303E0F0C89F34035E03029F3501229F36020DA49F370493A6EE629F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015280.step1.purchase.json (changed lines end with //)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5567116104165996",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3202 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3202 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152801",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601129C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086E3F66C13FF17D3C9F2701809F3303E0F0C89F34035E03029F3501229F36020DA49F370493A6EE629F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015280.step2.timeout-reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821002",
      "PromptCode": {
        "TransactionType": "Z",
        "CardType": "020"
      },
      "AccountNumber": "5567116104165996",
      "CardDiscretionaryBlockData": "0232",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152801",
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

<details open><summary>Test data - expected, step 2: TD-TC-015280.step2.timeout-reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // C-07: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step 1 ('JX41894821001') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step 1)
      "PromptCode": {
        "TransactionType": "Z",
        "CardType": "020"
      },
      "AccountNumber": "5567116104165996",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3202",  // INFO: the wire message sends AccountNumber '=' this value: 5567116104165996=0232; D-16: expiry as YYMM - the original's MMYY 0232 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152801",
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

<a id="tc-015290"></a>

### TC-015290 (BR9_TS1_TC26) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 24](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L24) · **Every field against ATL105:** [Result_MD_Folder/TC-015290.md](Result_MD_Folder/TC-015290.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0730` | [TD-TC-015290.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015290.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=54075DC04C7C8C72, 9F36=955A, 9F37=2EB1C828, 95=8000008000` | [TD-TC-015290.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `SFBAHVSD, IM90SZIA, XH572LK8` | [TD-TC-015290.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015290.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567436139208300` | [TD-TC-015290.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-015290.step1.purchase.json (click to expand)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5567436139208300",
      "CardDiscretionaryBlockData": "0730",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260854075DC04C7C8C729F2701809F3303E0F0C89F34035E03029F3501229F3602955A9F37042EB1C8289F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015290.step1.purchase.json (changed lines end with //)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5567436139208300",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3007 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3007 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "152901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260854075DC04C7C8C729F2701809F3303E0F0C89F34035E03029F3501229F3602955A9F37042EB1C8289F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015290.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "SFBAHVSD",
      "SoftwareVersion": "IM90SZIA",
      "FirmwareVersion": "XH572LK8",
      "SequenceNumber": "152902",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-015290.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "SFBAHVSD",
      "SoftwareVersion": "IM90SZIA",
      "FirmwareVersion": "XH572LK8",
      "SequenceNumber": "152902",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-015509"></a>

### TC-015509 (BR9_TS9_TC3) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7020` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 219](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219) · **Every field against ATL105:** [Result_MD_Folder/TC-015509.md](Result_MD_Folder/TC-015509.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0427` | [TD-TC-015509.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 219](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015509.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=EB0540795A4A8C59, 9F36=07E9, 9F37=82EBBA9C, 95=8000008000` | [TD-TC-015509.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `8RXJI81B, GYQUPF4X, RU5JEQX3` | [TD-TC-015509.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015509.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569613823481454` | [TD-TC-015509.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-015509.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-015509.step1.return.json (click to expand)</summary>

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
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "5569613823481454",
      "CardDiscretionaryBlockData": "0427",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "155091",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601179C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EB0540795A4A8C599F2701809F3303E0F0C89F34035E03029F3501229F360207E99F370482EBBA9C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015509.step1.return.json (changed lines end with //)</summary>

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
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "5569613823481454",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2704 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2704 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "155091",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601179C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EB0540795A4A8C599F2701809F3303E0F0C89F34035E03029F3501229F360207E99F370482EBBA9C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015509.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "8RXJI81B",
      "SoftwareVersion": "GYQUPF4X",
      "FirmwareVersion": "RU5JEQX3",
      "SequenceNumber": "155092",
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

<details open><summary>Test data - expected, step 2: TD-TC-015509.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "8RXJI81B",
      "SoftwareVersion": "GYQUPF4X",
      "FirmwareVersion": "RU5JEQX3",
      "SequenceNumber": "155092",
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

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-015279](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-015279.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0330`; expected: `CardDiscretionaryBlockData` = `3003` - the expiry as YYMM (the original's MMYY `0330` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-015297](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L31) and read the test name and objective, then open [TD-TC-015297.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0001`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
3. **Card read from the chip or stripe, but the card data is only an MMYY expiry** - open [TC-015279](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-015279.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0330`; expected: `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.
4. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-015363](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L93) and read the test name and objective, then open test case record [test_cases.jsonl line 93](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L93) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PULSE PINless POS Debit card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
5. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-015279](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-015279.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L9), [TD-TC-015279.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
6. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-015267](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open [TD-TC-015267.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0001`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
7. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-015280](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-015280.step2.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
8. **EMV chip data is generated, not captured from a card or simulator** - open [TC-015279](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-015279.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
9. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-015279](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-015279.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5532709877015216`; expected: Client to supply the value; recalculate the segment length when it is filled in.
10. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-015462](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L178) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0832`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
11. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-015362](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L92) and read the test name and objective, then open test case record [test_cases.jsonl line 92](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L92) → `expected_response.response_code (step 1)`: actual `expected_response.response_code (step 1)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
12. **Totals Request device versions are generated placeholders** - open [TC-015290](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L24) and read the test name and objective, then open [TD-TC-015290.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step2.totals.json#L5) → `Totals Data Segment`: actual `SFBAHVSD, IM90SZIA, XH572LK8`; expected: Use the versions of the certified device that runs the test.
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-015509](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219) and read the test name and objective, then open [TD-TC-015509.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-015451](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L169) and read the test name and objective, then open test case record [test_cases.jsonl line 169](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L169) → `spec_basis[6]`: actual `spec_basis[6]` = `p.153: "stored credential POS Entry Mode value of '10'"`; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**14 defects in 11 of the 11 test cases; 6 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 1 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 4 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 3 test case(s) (also in 27-11 (3 test cases)).
- Card read from the chip or stripe, but the card data is only an MMYY expiry - 5 test case(s) (also in 27-11 (4 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 11 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 3 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (7); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (7); Expiry format for stored credentials (entry mode 10) not stated (2); Expected Response Code not stated for a step, or several codes accepted (2); Totals Request device versions are generated placeholders (2); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (1).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 64 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 24 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | 55 | ELEM-A-RULE-010, ELEM-A-RULE-036 | VARINFO-RULE-013, ELEM-A-RULE-012 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 1 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 279 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 180 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 9 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 86 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 108 | - | SEG-RULE-073, SEG-RULE-002 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 68 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 16 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 28 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 8 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 31 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (367), 101 (194), 102 (194), 105 (16), 111 (368), 130 (87). Appendix I tables sent in Segment 111: 003 (10), 004 (2), 005 (368), 006 (8), 007 (7), 012 (8), 014 (8), 018 (8), 030 (128), 031 (368), 032 (40), 040 (2), 041 (8), 042 (8), 049 (39), 055 (8), 060 (8), 082 (8).

14 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 102
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [new in v2026-5]: "Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81" - about segment 102
- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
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
Run key `pulse_pinless_debit:main:20261130-173303-70ab3d` - 27 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: NEEDS_SME 14 · COMPLIANT 5 · CONFIRMED 4 · REJECTED 4. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `2adea22f` | **NEEDS_SME** | TC-015267 | NONE | Segment 102 -> non-fuel product; Segment 111 -> Table 078 sub-table 14 | `Segment 102 ProductCode=400 UnitofMeasure=U; Table 078 (absent); no Enhanced Fleet segment` | BUYPASS-confirmed whether this request must carry the non-fuel measurement code in Table 078 sub-table 14 | ELEM-B-RULE-140 | medium | Worklist main A1: Opened TD-TC-015267.json and its sidecar. Segment 102 carries product 400 (General merchandise, a non-fuel product) and no Table 078. The rule says where the non-fuel measurement code is carried, especially for MasterCard Enhanced Fleet EMV, but this request is not an Enhanced Flee | copilot |
| 2 | `6c4acb61` | **COMPLIANT** | TC-015267 | NONE | Segment 111 -> Table 078 | `(absent); ProductCode=400` | Table 078 constraints apply when Table 078 is sent | VARINFO-RULE-188 | high | Worklist main A2: Opened TD-TC-015267.json and its sidecar; tables sent: 005, 031, 030, not 078. The rule constrains Table 078 when it is sent and does not require inventing it for this request. | copilot |
| 3 | `7969afa1` | **COMPLIANT** | TC-015267 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A3: Opened TD-TC-015267.json and its sidecar. The test case is a Purchase/Capture approved (BR9_TS1_TC3), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 4 | `30d805a1` | **COMPLIANT** | TC-015283 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 3038` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A4: Opened TD-TC-015283.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR9_TS1_TC19) request sends Table 082 with length 004 (3038, an awaited client value). The mandate is for Discover only; the PULSE PINless request carries the table in the  | copilot |
| 5 | `2dc9b686` | **NEEDS_SME** | TC-015283 | NONE | Segment 111 -> Table 082 | `3038; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A5: Opened TD-TC-015283.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 6 | `e7f66983` | **COMPLIANT** | TC-015283 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 3038` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A6: Opened TD-TC-015283.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the PULSE PINless request sends it anyway, so its presence cannot break the rule. | copilot |
| 7 | `bf2b9156` | **COMPLIANT** | TC-015366 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A7: Opened TD-TC-015366.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 8 | `c70a2036` | **NEEDS_SME** | TC-015451 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A8: Opened TD-TC-015451.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `15a50cf8` | **NEEDS_SME** | TC-015451 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A9: Opened TD-TC-015451.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `22b613c8` | **NEEDS_SME** | TC-015451 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A10: Opened TD-TC-015451.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `c5bf6790` | **NEEDS_SME** | TC-015451 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A11: Opened TD-TC-015451.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 12 | `94d8e422` | **NEEDS_SME** | TC-015451 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A12: Opened TD-TC-015451.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 13 | `9335482f` | **NEEDS_SME** | TC-015451 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A13: Opened TD-TC-015451.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 14 | `65153628` | **NEEDS_SME** | TC-015451 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A14: Opened TD-TC-015451.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 15 | `5d3d0f69` | **NEEDS_SME** | TC-015279 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0330 (step 1 keyed MMYY 0330; Table 005=051)` | BUYPASS-confirmed follow-on card data format for PULSE PINless (if YYMM as for credit, debit and stored value: 3003) | - | medium | Worklist main C1: Opened TD-TC-015279.step1.purchase.json and TD-TC-015279.step2.timeout-reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0330) and repeats 0330, which read in the storage format YYMM is month 30 - not a valid month. ATL105 states th | copilot |
| 16 | `22914b0b` | **CONFIRMED** | TC-015297 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0001 (card type 001 = BUYPASS fleet); Fleet Data Segment, Product Code Data Segment sent` | The card type a PINless POS Debit card is presented with (the validator proposes 020; BUYPASS to confirm), not the BUYPASS fleet card type | - | medium | Worklist main C2: Opened TD-TC-015297.json. This test of PULSE PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network' | copilot |
| 17 | `b4f5c4dc` | **NEEDS_SME** | TC-015279 | D-13 (FIELD_12) | Step 1 Segment 100 -> CardDiscretionaryBlockData | `0330; Table 005=051` | Resolve the card-data layout against the actual source card data | ELEM-A-RULE-010 | medium | Worklist main C3: Opened TD-TC-015279.step1.purchase.json (line 15) and the sidecar. The request is a contact chip test (Table 005 = 051, a negative test: Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined). The basis rules describe T | copilot |
| 18 | `7f738ae0` | **REJECTED** | TC-015363 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PULSE PINless POS Debit card (transaction not supported` | Keep the negative test: Mail/Phone Reversal is not a supported PINless POS Debit card transaction | - | high | Worklist main C4: Opened TD-TC-015363.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of PULSE PINless: the PINless POS Debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 19 | `fc156490` | **CONFIRMED** | TC-015267 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0001 (card type 001 = BUYPASS fleet); Fleet Data Segment, Product Code Data Segment sent` | The card type a PINless POS Debit card is presented with (the validator proposes 020; BUYPASS to confirm), not the BUYPASS fleet card type | - | medium | Worklist main C5: Opened TD-TC-015267.json. This test of PULSE PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network' | copilot |
| 20 | `e4e1267e` | **REJECTED** | TC-015280 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C6: Opened TD-TC-015280.step1.purchase.json, TD-TC-015280.step2.timeout-reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an en | copilot |
| 21 | `167af3c3` | **NEEDS_SME** | TC-015362 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-015362.json. | copilot |
| 22 | `2f21a9fa` | **NEEDS_SME** | TC-015451 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `1127` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C8: Opened TD-TC-015451.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 23 | `c8432365` | **NEEDS_SME** | TC-015509 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C9: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-015509.step1.return.json, TD-TC-015509.step2.totals.json. | copilot |
| 24 | `a4053487` | **CONFIRMED** | TC-015279 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5532709877015216` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-015279.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 25 | `be968095` | **CONFIRMED** | TC-015284 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5568865960805199` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-015284.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 26 | `3301bb05` | **REJECTED** | TC-015462 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a PULSE PINless card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-015462.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 27 | `7bf74351` | **REJECTED** | TC-015451 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a PULSE PINless card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P7 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-015451.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 1]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code"
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [result 2]: "every product code in 078 also present in Product Code Data Segment 102"
- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 3]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [result 4]: "Table 082 Terminal Transaction Number (length 004) mandatory"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 5]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 6]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 7]: "Table 032 sub-table 11 → Reserved"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 8]: "I-049/18 = 0/1 or absent → not returned"
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [result 9]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 10]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [result 11]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 12]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [result 13]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y"
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [result 14]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request"
- **ATL105 2026-3, PDF p.92** [result 15]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **ATL105 2026-3, PDF p.104** [result 16]: "Card must be issued by a supported Debit network"
- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31) [result 17]: "Track 2 swipe → data between sentinels split at ="
- **ATL105 2026-3, PDF p.104** [result 18]: "The following point-of-sale transactions are supported for PINless POS Debit card processing:"
- **ATL105 2026-3, PDF p.104** [result 19]: "Card must be issued by a supported Debit network"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 22]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 23]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.142** [result 26]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.142** [result 27]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 840 files with their SHA-256; 840 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl) | `3e09c82dbcb0b524…` | yes |
| [test_data/TD-TC-015279.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step1.purchase.json) | `fe4ed23bcc2a1573…` | yes |
| [test_data/TD-TC-015279.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json) | `c3c6c4c35fceeaec…` | yes |
| [test_data/TD-TC-015311.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step1.purchase.json) | `7d523a987d8244dd…` | yes |
| [test_data/TD-TC-015311.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015311.step2.timeout-reversal.json) | `8e1dea49c74c8a7b…` | yes |
| [test_data/TD-TC-015297.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json) | `1d486ec00d46c2d0…` | yes |
| [test_data/TD-TC-015462.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json) | `590240e276dbf653…` | yes |
| [test_data/TD-TC-015462.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015462.step2.timeout-reversal.json) | `67fddafc1fbbcf62…` | yes |
| [test_data/TD-TC-015363.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015363.json) | `bc979776363ad509…` | yes |
| [test_data/TD-TC-015267.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json) | `3a44ad78c3a77e28…` | yes |
| [test_data/TD-TC-015362.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json) | `8edebd282995a9b9…` | yes |
| [test_data/TD-TC-015451.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015451.json) | `685a1ae62a173f17…` | yes |
| [test_data/TD-TC-015280.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json) | `f0c8462f3e399a7e…` | yes |
| [test_data/TD-TC-015280.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json) | `4dbfc79b498126da…` | yes |
| [test_data/TD-TC-015290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step1.purchase.json) | `d7130398e953d612…` | yes |
| [test_data/TD-TC-015290.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015290.step2.totals.json) | `f92084aca78f6f72…` | yes |
| [test_data/TD-TC-015509.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step1.return.json) | `201d14fb32ff08c3…` | yes |
| [test_data/TD-TC-015509.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015509.step2.totals.json) | `2a52056f18fc3a08…` | yes |

The other 367 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-015279.md](Result_MD_Folder/TC-015279.md) | BR9_TS1_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015311.md](Result_MD_Folder/TC-015311.md) | BR9_TS2_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015297.md](Result_MD_Folder/TC-015297.md) | BR9_TS1_TC33: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015462.md](Result_MD_Folder/TC-015462.md) | BR9_TS7_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015363.md](Result_MD_Folder/TC-015363.md) | BR9_TS3_TC30: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015267.md](Result_MD_Folder/TC-015267.md) | BR9_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015362.md](Result_MD_Folder/TC-015362.md) | BR9_TS3_TC29: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015451.md](Result_MD_Folder/TC-015451.md) | BR9_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015280.md](Result_MD_Folder/TC-015280.md) | BR9_TS1_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015290.md](Result_MD_Folder/TC-015290.md) | BR9_TS1_TC26: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015509.md](Result_MD_Folder/TC-015509.md) | BR9_TS9_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-015279-Manual-Validation.md](Manual%20Validation/TC-015279-Manual-Validation.md) | BR9_TS1_TC15: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-015311-Manual-Validation.md](Manual%20Validation/TC-015311-Manual-Validation.md) | BR9_TS2_TC15: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-015297-Manual-Validation.md](Manual%20Validation/TC-015297-Manual-Validation.md) | BR9_TS1_TC33: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-015462-Manual-Validation.md](Manual%20Validation/TC-015462-Manual-Validation.md) | BR9_TS7_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-015363-Manual-Validation.md](Manual%20Validation/TC-015363-Manual-Validation.md) | BR9_TS3_TC30: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\pulse_pinless_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\pulse_pinless_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 280 test cases of the run; this sheet covers the test cases above.

