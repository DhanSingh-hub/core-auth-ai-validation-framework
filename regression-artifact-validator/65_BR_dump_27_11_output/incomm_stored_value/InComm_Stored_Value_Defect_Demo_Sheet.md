# InComm Stored Value run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [InComm_Stored_Value_Defect_Sheet_Easy_Read.md](InComm_Stored_Value_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `incomm_stored_value` (main run, 555 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [incomm_stored_value](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-131df00c61` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-018245](#tc-018245), [TC-018261](#tc-018261), [TC-018178](#tc-018178), [TC-018277](#tc-018277), [TC-018830](#tc-018830), [TC-018190](#tc-018190), [TC-018207](#tc-018207), [TC-018423](#tc-018423), [TC-018177](#tc-018177), [TC-018276](#tc-018276), [TC-018337](#tc-018337), [TC-018831](#tc-018831), [TC-018179](#tc-018179), [TC-018322](#tc-018322), [TC-018336](#tc-018336), [TC-018590](#tc-018590) |
| AI result | FAIL 16 |
| Readiness | 16 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (555 test cases, 924 test data files: FAIL 554 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `incomm_stored_value:main:20261130-165656-7924e3`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (555 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 32 | more |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 127 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 427 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | Test data defect | 0 | 1 | **new** |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 59 | **new** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 220 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 36 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 553 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 144 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 92 | more |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 553 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 34 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 59 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 8 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 22 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: **D-16**, **C-02**, **D-15**. Gone: D-13, Q-02.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,667 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 74 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 1,163 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 504 |
| D-16 | `FIELD_12` | awaiting_client_value | D-16 (kept) | 73 |
| D-15 | `X_BOUNDARY_NOT_AT_LIMIT` | awaiting_client_value | D-15 (kept) | 1 |

## Defects in this sheet

**In the run** = test cases of the whole run (555) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 59 | 3 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 127 | 8 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 32 | 4 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d4) | 1 | 1 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [5. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d5) | 553 | 16 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [6. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d6) | 427 | 8 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [7. Positive boundary test: the value is not at the documented limit or is not a valid value](#d7) | 1 | 1 | Test data defect | D-15 (new in this run (0 test cases in 27-11)) | High |
| [8. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d8) | 34 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [9. EMV chip data is generated, not captured from a card or simulator](#d9) | 144 | 11 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [10. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d10) | 553 | 15 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [11. Expiry format for stored credentials (entry mode 10) not stated](#d11) | 59 | 2 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [12. Expected Response Code not stated for a step, or several codes accepted](#d12) | 220 | 3 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [13. Totals Request device versions are generated placeholders](#d13) | 92 | 5 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [14. Other points to confirm](#d14) | 22 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [15. Totals: Authorization Only (AO) bucket after the flow](#d15) | 8 | 1 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [16. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d16) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [17. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d17) | 37 | 2 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (59 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 59 test cases of the run with this defect (click to expand)</summary>

[TC-018245](#tc-018245), [TC-018246](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L66), [TC-018247](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L67), [TC-018248](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L68), [TC-018250](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L70), [TC-018251](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L71), [TC-018252](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L72), [TC-018253](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L73), [TC-018254](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L74), [TC-018255](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L75), [TC-018256](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L76), [TC-018257](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L77), [TC-018261](#tc-018261), [TC-018262](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L81), [TC-018263](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L82), [TC-018264](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L83), [TC-018266](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L85), [TC-018267](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L86), [TC-018268](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L87), [TC-018269](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L88), [TC-018270](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L89), [TC-018271](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L90), [TC-018272](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L91), [TC-018273](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L92), [TC-018277](#tc-018277), [TC-018278](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L96), [TC-018279](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L97), [TC-018280](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L98), [TC-018282](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L100), [TC-018283](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L101), [TC-018284](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L102), [TC-018285](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L103), [TC-018286](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L104), [TC-018287](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L105), [TC-018288](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L106), [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107), [TC-018468](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L270), [TC-018469](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L271), [TC-018474](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L275), [TC-018476](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L277), [TC-018477](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L278), [TC-018480](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L281), [TC-018481](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L282), [TC-018501](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L298), [TC-018502](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L299), [TC-018507](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L303), [TC-018509](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L305), [TC-018510](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L306), [TC-018513](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L309), [TC-018514](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L310), [TC-018534](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L326), [TC-018535](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L327), [TC-018539](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L331), [TC-018541](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L333), [TC-018542](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L334), [TC-018545](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L337), [TC-018546](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L338), [TC-018784](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L516), [TC-018786](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L518)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018245](#tc-018245) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018245.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json), [TD-TC-018245.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json) |
| [TC-018261](#tc-018261) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018261.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json), [TD-TC-018261.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json) |
| [TC-018277](#tc-018277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018277.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json), [TD-TC-018277.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018245 | 2 | [TD-TC-018245.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0431` | Card Discretionary Block Data is not valid |
| TC-018261 | 2 | [TD-TC-018261.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0227` | Card Discretionary Block Data is not valid |
| TC-018277 | 2 | [TD-TC-018277.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1031` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `3104` - the expiry as YYMM (the original's MMYY `0431` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Note: test_data_meta/TD-TC-018245.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month.
- Note: test_data_meta/TD-TC-018261.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0227' (February 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2702'; the file repeats '0227', which read as YYMM is month '27' - not a valid month.
- Note: test_data_meta/TD-TC-018277.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1031' (October 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3110'; the file repeats '1031', which read as YYMM is month '31' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-018245](#tc-018245), step 2, `TD-TC-018245.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0431",
// expected
"CardDiscretionaryBlockData": "3104",  // INFO: the wire message sends AccountNumber '=' this value: 5567342158741041=0431; D-16: expiry as YYMM - the original's MMYY 0431 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (127 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 127 test cases of the run with this defect (click to expand)</summary>

[TC-018178](#tc-018178), [TC-018179](#tc-018179), [TC-018180](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L4), [TC-018181](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L5), [TC-018185](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L9), [TC-018186](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L10), [TC-018195](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L18), [TC-018196](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L19), [TC-018197](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L20), [TC-018198](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L21), [TC-018202](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L25), [TC-018203](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L26), [TC-018213](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L35), [TC-018214](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L36), [TC-018215](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L37), [TC-018216](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L38), [TC-018220](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L42), [TC-018221](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L43), [TC-018229](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L50), [TC-018230](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L51), [TC-018231](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L52), [TC-018232](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L53), [TC-018236](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L57), [TC-018237](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L58), [TC-018245](#tc-018245), [TC-018246](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L66), [TC-018247](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L67), [TC-018248](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L68), [TC-018252](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L72), [TC-018253](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L73), [TC-018261](#tc-018261), [TC-018262](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L81), [TC-018263](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L82), [TC-018264](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L83), [TC-018268](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L87), [TC-018269](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L88), [TC-018277](#tc-018277), [TC-018278](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L96), [TC-018279](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L97), [TC-018280](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L98), [TC-018284](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L102), [TC-018285](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L103), [TC-018293](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L110), [TC-018294](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L111), [TC-018295](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L112), [TC-018296](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L113), [TC-018300](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L117), [TC-018301](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L118), [TC-018320](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L136), [TC-018321](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L137), [TC-018322](#tc-018322), [TC-018323](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L139), [TC-018334](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L150), [TC-018342](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L158), [TC-018359](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L174), [TC-018360](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L175), [TC-018361](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L176), [TC-018362](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L177), [TC-018374](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L189), [TC-018380](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L195), [TC-018398](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L210), [TC-018399](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L211), [TC-018400](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L212), [TC-018401](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L213), [TC-018410](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L221), [TC-018415](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L226), [TC-018422](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L231), [TC-018423](#tc-018423), [TC-018435](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L242), [TC-018436](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L243), [TC-018437](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L244), [TC-018438](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L245), [TC-018447](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L253), [TC-018452](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L258), [TC-018468](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L270), [TC-018469](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L271), [TC-018470](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L272), [TC-018471](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L273), [TC-018480](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L281), [TC-018485](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L286), [TC-018501](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L298), [TC-018502](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L299), [TC-018503](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L300), [TC-018504](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L301), [TC-018513](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L309), [TC-018518](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L314), [TC-018534](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L326), [TC-018535](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L327), [TC-018536](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L328), [TC-018537](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L329), [TC-018545](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L337), [TC-018549](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L341), [TC-018567](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L354), [TC-018568](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L355), [TC-018569](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L356), [TC-018570](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L357), [TC-018579](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L365), [TC-018584](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L370), [TC-018644](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L411), [TC-018645](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L412), [TC-018664](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L425), [TC-018665](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L426), [TC-018684](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L439), [TC-018685](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L440), [TC-018704](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L453), [TC-018705](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L454), [TC-018724](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L467), [TC-018725](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L468), [TC-018744](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L481), [TC-018745](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L482), [TC-018776](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L508), [TC-018778](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L510), [TC-018780](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L512), [TC-018782](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L514), [TC-018784](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L516), [TC-018786](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L518), [TC-018788](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L520), [TC-018819](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L544), [TC-018820](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L545), [TC-018821](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L546), [TC-018822](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L547), [TC-018823](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L548), [TC-018825](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L549), [TC-018826](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L550), [TC-018827](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L551), [TC-018829](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L553), [TC-018830](#tc-018830)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018245](#tc-018245) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018245.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json), [TD-TC-018245.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json) |
| [TC-018261](#tc-018261) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018261.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json), [TD-TC-018261.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json) |
| [TC-018178](#tc-018178) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json), [TD-TC-018178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json) |
| [TC-018277](#tc-018277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018277.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json), [TD-TC-018277.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json) |
| [TC-018830](#tc-018830) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-018830.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json) |
| [TC-018423](#tc-018423) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) -> declined | [TD-TC-018423.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json) |
| [TC-018179](#tc-018179) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L3)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-018179.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json), [TD-TC-018179.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json) |
| [TC-018322](#tc-018322) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-018322.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json), [TD-TC-018322.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018245 | 1 | [TD-TC-018245.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018245 | 2 | [TD-TC-018245.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018261 | 1 | [TD-TC-018261.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018261 | 2 | [TD-TC-018261.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018178 | 1 | [TD-TC-018178.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018178 | 2 | [TD-TC-018178.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018277 | 1 | [TD-TC-018277.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018277 | 1 | [TD-TC-018277.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-018277 | 2 | [TD-TC-018277.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018277 | 2 | [TD-TC-018277.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-018830 | 1 | [TD-TC-018830.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L10) → `Standard Message Data Segment → PromptCode` | `E078` | Prompt Code is not valid |
| TC-018830 | 1 | [TD-TC-018830.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `(empty)` | The card data is empty (Card Discretionary Block Data) |
| TC-018423 | 1 | [TD-TC-018423.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json#L10) → `Standard Message Data Segment → PromptCode` | `C078` | Prompt Code is not valid |
| TC-018179 | 1 | [TD-TC-018179.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018179 | 2 | [TD-TC-018179.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018322 | 1 | [TD-TC-018322.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-018322 | 2 | [TD-TC-018322.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '078' = see Appendix E.
- Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '078' = see Appendix E.
- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.

### Why this is a defect

- '0078' has Card Type '078', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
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
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "E Balance Inquiry Balance Inquiry—Credit, EBT cash benefits and stored value card" ([ATL105 text line 29440](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29440))
- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." ([ATL105 text line 21708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21708))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)" ([ATL105 text line 29411](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29411))

**Test data excerpt - [TC-018245](#tc-018245), step 1, `TD-TC-018245.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 4 shown (32 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 32 test cases of the run with this defect (click to expand)</summary>

[TC-018190](#tc-018190), [TC-018191](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L15), [TC-018207](#tc-018207), [TC-018208](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L31), [TC-018225](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L47), [TC-018226](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L48), [TC-018241](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L62), [TC-018242](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L63), [TC-018257](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L77), [TC-018258](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L78), [TC-018273](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L92), [TC-018274](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L93), [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107), [TC-018290](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L108), [TC-018305](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L122), [TC-018306](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L123), [TC-018336](#tc-018336), [TC-018337](#tc-018337), [TC-018376](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L191), [TC-018377](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L192), [TC-018412](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L223), [TC-018413](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L224), [TC-018449](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L255), [TC-018450](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L256), [TC-018482](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L283), [TC-018483](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L284), [TC-018515](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L311), [TC-018516](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L312), [TC-018547](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L339), [TC-018548](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L340), [TC-018581](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L367), [TC-018582](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L368)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018190](#tc-018190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018190.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json), [TD-TC-018190.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json), [TD-TC-018190.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json) |
| [TC-018207](#tc-018207) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018207.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json), [TD-TC-018207.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json), [TD-TC-018207.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json) |
| [TC-018337](#tc-018337) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018337.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json), [TD-TC-018337.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json) |
| [TC-018336](#tc-018336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018336.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json), [TD-TC-018336.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json), [TD-TC-018336.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018190 | 3 | [TD-TC-018190.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-018207 | 3 | [TD-TC-018207.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-018337 | 2 | [TD-TC-018337.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-018336 | 3 | [TD-TC-018336.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Leave out the CC bucket and send Grand Total 00000000
- Leave out the AO bucket and send Grand Total 00000000
- Count 00001, amount 00001500, grand total 00001500

### Why this is a defect

- Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.
- Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total. The AO bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00001500.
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

**Test data excerpt - [TC-018190](#tc-018190), step 3, `TD-TC-018190.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
```

<a id="d4"></a>

## Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-018423](#tc-018423)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018423](#tc-018423) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) -> declined | [TD-TC-018423.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018423 | - | test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-018423](#tc-018423), step 1, `TD-TC-018423.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d5"></a>

## Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 16 shown (553 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 553 test cases of the run with this defect (click to expand)</summary>

[TC-018177](#tc-018177), [TC-018178](#tc-018178), [TC-018179](#tc-018179), [TC-018180](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L4), [TC-018181](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L5), [TC-018182](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L6), [TC-018183](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L7), [TC-018184](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L8), [TC-018185](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L9), [TC-018186](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L10), [TC-018187](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L11), [TC-018188](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L12), [TC-018189](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L13), [TC-018190](#tc-018190), [TC-018191](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L15), [TC-018192](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L16), [TC-018194](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L17), [TC-018195](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L18), [TC-018196](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L19), [TC-018197](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L20), [TC-018198](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L21), [TC-018199](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L22), [TC-018200](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L23), [TC-018201](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L24), [TC-018202](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L25), [TC-018203](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L26), [TC-018204](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L27), [TC-018205](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L28), [TC-018206](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L29), [TC-018207](#tc-018207), [TC-018208](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L31), [TC-018209](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L32), [TC-018211](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L33), [TC-018212](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L34), [TC-018213](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L35), [TC-018214](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L36), [TC-018215](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L37), [TC-018216](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L38), [TC-018217](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L39), [TC-018218](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L40), [TC-018219](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L41), [TC-018220](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L42), [TC-018221](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L43), [TC-018222](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L44), [TC-018223](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L45), [TC-018224](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L46), [TC-018225](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L47), [TC-018226](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L48), [TC-018228](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L49), [TC-018229](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L50), [TC-018230](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L51), [TC-018231](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L52), [TC-018232](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L53), [TC-018233](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L54), [TC-018234](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L55), [TC-018235](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L56), [TC-018236](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L57), [TC-018237](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L58), [TC-018238](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L59), [TC-018239](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L60), [TC-018240](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L61), [TC-018241](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L62), [TC-018242](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L63), [TC-018244](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L64), [TC-018245](#tc-018245), [TC-018246](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L66), [TC-018247](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L67), [TC-018248](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L68), [TC-018249](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L69), [TC-018250](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L70), [TC-018251](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L71), [TC-018252](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L72), [TC-018253](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L73), [TC-018254](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L74), [TC-018255](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L75), [TC-018256](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L76), [TC-018257](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L77), [TC-018258](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L78), [TC-018260](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L79), [TC-018261](#tc-018261), [TC-018262](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L81), [TC-018263](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L82), [TC-018264](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L83), [TC-018265](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L84), [TC-018266](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L85), [TC-018267](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L86), [TC-018268](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L87), [TC-018269](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L88), [TC-018270](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L89), [TC-018271](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L90), [TC-018272](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L91), [TC-018273](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L92), [TC-018274](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L93), [TC-018276](#tc-018276), [TC-018277](#tc-018277), [TC-018278](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L96), [TC-018279](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L97), [TC-018280](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L98), [TC-018281](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L99), [TC-018282](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L100), [TC-018283](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L101), [TC-018284](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L102), [TC-018285](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L103), [TC-018286](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L104), [TC-018287](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L105), [TC-018288](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L106), [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107), [TC-018290](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L108), [TC-018292](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L109), [TC-018293](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L110), [TC-018294](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L111), [TC-018295](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L112), [TC-018296](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L113), [TC-018297](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L114), [TC-018298](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L115), [TC-018299](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L116), [TC-018300](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L117), [TC-018301](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L118), [TC-018302](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L119), [TC-018303](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L120), [TC-018304](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L121), [TC-018305](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L122), [TC-018306](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L123), [TC-018308](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L124), [TC-018309](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L125), [TC-018310](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L126), [TC-018311](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L127), [TC-018312](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L128), [TC-018313](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L129), [TC-018314](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L130), [TC-018315](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L131), [TC-018316](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L132), [TC-018317](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L133), [TC-018318](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L134), [TC-018319](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L135), [TC-018320](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L136), [TC-018321](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L137), [TC-018322](#tc-018322), [TC-018323](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L139), [TC-018324](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L140), [TC-018325](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L141), [TC-018326](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L142), [TC-018327](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L143), [TC-018328](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L144), [TC-018329](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L145), [TC-018330](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L146), [TC-018331](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L147), [TC-018332](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L148), [TC-018333](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L149), [TC-018334](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L150), [TC-018335](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L151), [TC-018336](#tc-018336), [TC-018337](#tc-018337), [TC-018338](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L154), [TC-018339](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L155), [TC-018340](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L156), [TC-018341](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L157), [TC-018342](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L158), [TC-018343](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L159), [TC-018344](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L160), [TC-018346](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L161), [TC-018347](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L162), [TC-018348](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L163), [TC-018349](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L164), [TC-018350](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L165), [TC-018351](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L166), [TC-018352](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L167), [TC-018353](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L168), [TC-018354](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L169), [TC-018355](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L170), [TC-018356](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L171), [TC-018357](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L172), [TC-018358](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L173), [TC-018359](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L174), [TC-018360](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L175), [TC-018361](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L176), [TC-018362](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L177), [TC-018363](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L178), [TC-018364](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L179), [TC-018365](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L180), [TC-018366](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L181), [TC-018367](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L182), [TC-018368](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L183), [TC-018369](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L184), [TC-018370](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L185), [TC-018371](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L186), [TC-018372](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L187), [TC-018373](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L188), [TC-018374](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L189), [TC-018375](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L190), [TC-018376](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L191), [TC-018377](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L192), [TC-018378](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L193), [TC-018379](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L194), [TC-018380](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L195), [TC-018381](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L196), [TC-018382](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L197), [TC-018384](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L198), [TC-018385](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L199), [TC-018386](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L200), [TC-018387](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L201), [TC-018389](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L202), [TC-018390](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L203), [TC-018391](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L204), [TC-018392](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L205), [TC-018394](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L206), [TC-018395](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L207), [TC-018396](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L208), [TC-018397](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L209), [TC-018398](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L210), [TC-018399](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L211), [TC-018400](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L212), [TC-018401](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L213), [TC-018402](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L214), [TC-018404](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L215), [TC-018405](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L216), [TC-018406](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L217), [TC-018407](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L218), [TC-018408](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L219), [TC-018409](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L220), [TC-018410](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L221), [TC-018411](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L222), [TC-018412](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L223), [TC-018413](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L224), [TC-018414](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L225), [TC-018415](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L226), [TC-018416](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L227), [TC-018417](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L228), [TC-018420](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L229), [TC-018421](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L230), [TC-018422](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L231), [TC-018423](#tc-018423), [TC-018424](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L233), [TC-018426](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L234), [TC-018427](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L235), [TC-018428](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L236), [TC-018429](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L237), [TC-018431](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L238), [TC-018432](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L239), [TC-018433](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L240), [TC-018434](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L241), [TC-018435](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L242), [TC-018436](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L243), [TC-018437](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L244), [TC-018438](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L245), [TC-018439](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L246), [TC-018441](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L247), [TC-018442](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L248), [TC-018443](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L249), [TC-018444](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L250) and 303 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018245](#tc-018245) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018245.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json), [TD-TC-018245.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json) |
| [TC-018261](#tc-018261) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018261.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json), [TD-TC-018261.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json) |
| [TC-018178](#tc-018178) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json), [TD-TC-018178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json) |
| [TC-018277](#tc-018277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018277.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json), [TD-TC-018277.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json) |
| [TC-018830](#tc-018830) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-018830.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json) |
| [TC-018190](#tc-018190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018190.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json), [TD-TC-018190.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json), [TD-TC-018190.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json) |
| [TC-018207](#tc-018207) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018207.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json), [TD-TC-018207.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json), [TD-TC-018207.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json) |
| [TC-018423](#tc-018423) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) -> declined | [TD-TC-018423.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json) |
| [TC-018177](#tc-018177) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018177.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json) |
| [TC-018276](#tc-018276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018276.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json) |
| [TC-018337](#tc-018337) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018337.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json), [TD-TC-018337.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json) |
| [TC-018831](#tc-018831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-018831.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json) |
| + 4 more: [TC-018179](#tc-018179), [TC-018322](#tc-018322), [TC-018336](#tc-018336), [TC-018590](#tc-018590) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018245 | - | [TD-TC-018245.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L9), [TD-TC-018245.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018261 | - | [TD-TC-018261.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json#L9), [TD-TC-018261.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018178 | - | [TD-TC-018178.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L9), [TD-TC-018178.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018277 | - | [TD-TC-018277.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L9), [TD-TC-018277.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018830 | - | [TD-TC-018830.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018190 | - | [TD-TC-018190.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L9), [TD-TC-018190.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018207 | - | [TD-TC-018207.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L9), [TD-TC-018207.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018423 | - | [TD-TC-018423.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018177 | - | [TD-TC-018177.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018276 | - | [TD-TC-018276.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018337 | - | [TD-TC-018337.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018831 | - | [TD-TC-018831.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018179 | - | [TD-TC-018179.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018322 | - | [TD-TC-018322.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json#L9), [TD-TC-018322.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018336 | - | [TD-TC-018336.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json#L9), [TD-TC-018336.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018590 | - | [TD-TC-018590.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-018245](#tc-018245), step 1, `TD-TC-018245.step1.purchase.json` (selected fields, actual then expected):**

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

<a id="d6"></a>

## Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (427 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 427 test cases of the run with this defect (click to expand)</summary>

[TC-018177](#tc-018177), [TC-018182](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L6), [TC-018183](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L7), [TC-018184](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L8), [TC-018187](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L11), [TC-018188](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L12), [TC-018189](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L13), [TC-018190](#tc-018190), [TC-018191](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L15), [TC-018192](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L16), [TC-018194](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L17), [TC-018199](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L22), [TC-018200](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L23), [TC-018201](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L24), [TC-018204](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L27), [TC-018205](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L28), [TC-018206](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L29), [TC-018207](#tc-018207), [TC-018208](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L31), [TC-018209](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L32), [TC-018211](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L33), [TC-018212](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L34), [TC-018217](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L39), [TC-018218](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L40), [TC-018219](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L41), [TC-018222](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L44), [TC-018223](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L45), [TC-018224](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L46), [TC-018225](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L47), [TC-018226](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L48), [TC-018228](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L49), [TC-018233](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L54), [TC-018234](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L55), [TC-018235](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L56), [TC-018238](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L59), [TC-018239](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L60), [TC-018240](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L61), [TC-018241](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L62), [TC-018242](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L63), [TC-018244](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L64), [TC-018249](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L69), [TC-018250](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L70), [TC-018251](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L71), [TC-018254](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L74), [TC-018255](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L75), [TC-018256](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L76), [TC-018257](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L77), [TC-018258](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L78), [TC-018260](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L79), [TC-018265](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L84), [TC-018266](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L85), [TC-018267](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L86), [TC-018270](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L89), [TC-018271](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L90), [TC-018272](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L91), [TC-018273](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L92), [TC-018274](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L93), [TC-018276](#tc-018276), [TC-018281](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L99), [TC-018282](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L100), [TC-018283](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L101), [TC-018286](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L104), [TC-018287](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L105), [TC-018288](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L106), [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107), [TC-018290](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L108), [TC-018292](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L109), [TC-018297](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L114), [TC-018298](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L115), [TC-018299](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L116), [TC-018302](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L119), [TC-018303](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L120), [TC-018304](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L121), [TC-018305](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L122), [TC-018306](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L123), [TC-018308](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L124), [TC-018309](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L125), [TC-018310](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L126), [TC-018311](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L127), [TC-018312](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L128), [TC-018313](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L129), [TC-018314](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L130), [TC-018315](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L131), [TC-018316](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L132), [TC-018317](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L133), [TC-018318](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L134), [TC-018319](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L135), [TC-018324](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L140), [TC-018325](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L141), [TC-018326](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L142), [TC-018327](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L143), [TC-018328](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L144), [TC-018329](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L145), [TC-018330](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L146), [TC-018331](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L147), [TC-018332](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L148), [TC-018333](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L149), [TC-018335](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L151), [TC-018336](#tc-018336), [TC-018337](#tc-018337), [TC-018338](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L154), [TC-018339](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L155), [TC-018340](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L156), [TC-018341](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L157), [TC-018343](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L159), [TC-018344](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L160), [TC-018346](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L161), [TC-018347](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L162), [TC-018348](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L163), [TC-018349](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L164), [TC-018350](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L165), [TC-018351](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L166), [TC-018352](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L167), [TC-018353](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L168), [TC-018354](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L169), [TC-018355](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L170), [TC-018356](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L171), [TC-018357](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L172), [TC-018358](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L173), [TC-018363](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L178), [TC-018364](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L179), [TC-018365](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L180), [TC-018366](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L181), [TC-018367](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L182), [TC-018368](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L183), [TC-018369](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L184), [TC-018370](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L185), [TC-018371](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L186), [TC-018372](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L187), [TC-018373](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L188), [TC-018375](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L190), [TC-018376](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L191), [TC-018377](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L192), [TC-018378](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L193), [TC-018379](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L194), [TC-018381](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L196), [TC-018382](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L197), [TC-018384](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L198), [TC-018385](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L199), [TC-018386](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L200), [TC-018387](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L201), [TC-018389](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L202), [TC-018390](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L203), [TC-018391](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L204), [TC-018392](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L205), [TC-018394](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L206), [TC-018395](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L207), [TC-018396](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L208), [TC-018397](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L209), [TC-018402](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L214), [TC-018404](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L215), [TC-018405](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L216), [TC-018406](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L217), [TC-018407](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L218), [TC-018408](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L219), [TC-018409](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L220), [TC-018411](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L222), [TC-018412](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L223), [TC-018413](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L224), [TC-018414](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L225), [TC-018416](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L227), [TC-018417](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L228), [TC-018420](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L229), [TC-018421](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L230), [TC-018424](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L233), [TC-018426](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L234), [TC-018427](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L235), [TC-018428](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L236), [TC-018429](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L237), [TC-018431](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L238), [TC-018432](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L239), [TC-018433](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L240), [TC-018434](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L241), [TC-018439](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L246), [TC-018441](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L247), [TC-018442](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L248), [TC-018443](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L249), [TC-018444](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L250), [TC-018445](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L251), [TC-018446](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L252), [TC-018448](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L254), [TC-018449](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L255), [TC-018450](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L256), [TC-018451](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L257), [TC-018453](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L259), [TC-018454](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L260), [TC-018457](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L261), [TC-018459](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L262), [TC-018460](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L263), [TC-018461](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L264), [TC-018462](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L265), [TC-018464](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L266), [TC-018465](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L267), [TC-018466](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L268), [TC-018467](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L269), [TC-018472](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L274), [TC-018474](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L275), [TC-018475](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L276), [TC-018476](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L277), [TC-018477](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L278), [TC-018478](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L279), [TC-018479](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L280), [TC-018481](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L282), [TC-018482](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L283), [TC-018483](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L284), [TC-018484](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L285), [TC-018486](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L287), [TC-018487](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L288), [TC-018490](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L289), [TC-018492](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L290), [TC-018493](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L291), [TC-018494](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L292), [TC-018495](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L293), [TC-018497](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L294), [TC-018498](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L295), [TC-018499](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L296), [TC-018500](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L297), [TC-018505](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L302), [TC-018507](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L303), [TC-018508](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L304), [TC-018509](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L305), [TC-018510](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L306), [TC-018511](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L307), [TC-018512](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L308), [TC-018514](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L310), [TC-018515](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L311), [TC-018516](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L312), [TC-018517](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L313), [TC-018519](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L315), [TC-018520](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L316), [TC-018523](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L317), [TC-018525](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L318), [TC-018526](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L319), [TC-018527](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L320), [TC-018528](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L321), [TC-018530](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L322), [TC-018531](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L323), [TC-018532](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L324), [TC-018533](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L325), [TC-018538](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L330), [TC-018539](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L331), [TC-018540](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L332), [TC-018541](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L333), [TC-018542](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L334), [TC-018543](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L335), [TC-018544](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L336), [TC-018546](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L338), [TC-018547](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L339), [TC-018548](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L340), [TC-018550](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L342) and 177 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018190](#tc-018190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018190.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json), [TD-TC-018190.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json), [TD-TC-018190.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json) |
| [TC-018207](#tc-018207) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018207.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json), [TD-TC-018207.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json), [TD-TC-018207.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json) |
| [TC-018177](#tc-018177) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018177.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json) |
| [TC-018276](#tc-018276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018276.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json) |
| [TC-018337](#tc-018337) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018337.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json), [TD-TC-018337.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json) |
| [TC-018831](#tc-018831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-018831.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json) |
| [TC-018336](#tc-018336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018336.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json), [TD-TC-018336.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json), [TD-TC-018336.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json) |
| [TC-018590](#tc-018590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L374)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-018590.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json), [TD-TC-018590.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018190 | 1 | [TD-TC-018190.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018190 | 2 | [TD-TC-018190.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018207 | 1 | [TD-TC-018207.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018207 | 2 | [TD-TC-018207.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018177 | 1 | [TD-TC-018177.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018276 | 1 | [TD-TC-018276.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018276 | 1 | [TD-TC-018276.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-018337 | 1 | [TD-TC-018337.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-018337 | 2 | [TD-TC-018337.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `AO  ` | Card Label (Totals) is not valid |
| TC-018831 | 1 | [TD-TC-018831.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018336 | 1 | [TD-TC-018336.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-018336 | 2 | [TD-TC-018336.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018590 | 1 | [TD-TC-018590.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7078` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '078' = see Appendix E.

### Why this is a defect

- '0078' has Card Type '078', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- 'AO  ' is not the CC bucket of a MasterCard Credit card.

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)" ([ATL105 text line 29411](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29411))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))

**Test data excerpt - [TC-018190](#tc-018190), step 1, `TD-TC-018190.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
```

<a id="d7"></a>

## Defect 7: Positive boundary test: the value is not at the documented limit or is not a valid value

**Priority:** High · **Kind:** Test data defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** D-15 (new in this run (0 test cases in 27-11))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-018831](#tc-018831)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018831](#tc-018831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-018831.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018831 | 1 | [TD-TC-018831.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L14) → `Standard Message Data Segment → AccountNumber` | `5561053414691104` | Account Number is not at its documented maximum length |

### Expected behavior

- A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.

### Why this is a defect

- Note: test_data_meta/TD-TC-018831.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5561053414691104' has 16, so the boundary is not tested.

### Acceptance criteria

- Send a valid value of exactly the documented maximum length; if no such value can be approved (a MasterCard card number is 16 digits, not 24), drop the positive boundary test.

**Specification reference (ATL105, word for word):**

- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))

**Test data excerpt - [TC-018831](#tc-018831), step 1, `TD-TC-018831.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5561053414691104",
// expected
"AccountNumber": "5561053414691104",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
```

<a id="d8"></a>

## Defect 8: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (34 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 34 test cases of the run with this defect (click to expand)</summary>

[TC-018179](#tc-018179), [TC-018181](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L5), [TC-018196](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L19), [TC-018198](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L21), [TC-018214](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L36), [TC-018216](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L38), [TC-018230](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L51), [TC-018232](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L53), [TC-018246](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L66), [TC-018248](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L68), [TC-018262](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L81), [TC-018264](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L83), [TC-018278](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L96), [TC-018280](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L98), [TC-018294](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L111), [TC-018296](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L113), [TC-018321](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L137), [TC-018323](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L139), [TC-018360](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L175), [TC-018362](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L177), [TC-018399](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L211), [TC-018401](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L213), [TC-018436](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L243), [TC-018438](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L245), [TC-018469](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L271), [TC-018471](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L273), [TC-018502](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L299), [TC-018504](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L301), [TC-018535](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L327), [TC-018537](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L329), [TC-018568](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L355), [TC-018570](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L357), [TC-018821](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L546), [TC-018828](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L552)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018179](#tc-018179) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L3)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-018179.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json), [TD-TC-018179.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018179 | 2 | [TD-TC-018179.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-018179](#tc-018179), step 2, `TD-TC-018179.step2.reversal.json` (selected fields, actual then expected):**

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

## Defect 9: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 11 shown (144 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 144 test cases of the run with this defect (click to expand)</summary>

[TC-018177](#tc-018177), [TC-018178](#tc-018178), [TC-018179](#tc-018179), [TC-018180](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L4), [TC-018181](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L5), [TC-018182](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L6), [TC-018183](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L7), [TC-018184](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L8), [TC-018185](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L9), [TC-018186](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L10), [TC-018187](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L11), [TC-018188](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L12), [TC-018189](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L13), [TC-018190](#tc-018190), [TC-018191](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L15), [TC-018192](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L16), [TC-018194](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L17), [TC-018195](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L18), [TC-018196](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L19), [TC-018197](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L20), [TC-018198](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L21), [TC-018199](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L22), [TC-018200](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L23), [TC-018201](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L24), [TC-018202](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L25), [TC-018203](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L26), [TC-018204](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L27), [TC-018205](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L28), [TC-018206](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L29), [TC-018207](#tc-018207), [TC-018208](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L31), [TC-018209](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L32), [TC-018308](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L124), [TC-018309](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L125), [TC-018310](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L126), [TC-018311](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L127), [TC-018312](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L128), [TC-018313](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L129), [TC-018314](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L130), [TC-018315](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L131), [TC-018316](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L132), [TC-018317](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L133), [TC-018318](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L134), [TC-018319](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L135), [TC-018320](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L136), [TC-018321](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L137), [TC-018322](#tc-018322), [TC-018323](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L139), [TC-018324](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L140), [TC-018325](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L141), [TC-018326](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L142), [TC-018327](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L143), [TC-018328](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L144), [TC-018329](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L145), [TC-018330](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L146), [TC-018331](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L147), [TC-018332](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L148), [TC-018333](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L149), [TC-018334](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L150), [TC-018335](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L151), [TC-018336](#tc-018336), [TC-018337](#tc-018337), [TC-018338](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L154), [TC-018339](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L155), [TC-018340](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L156), [TC-018341](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L157), [TC-018342](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L158), [TC-018343](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L159), [TC-018344](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L160), [TC-018346](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L161), [TC-018347](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L162), [TC-018348](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L163), [TC-018349](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L164), [TC-018350](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L165), [TC-018351](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L166), [TC-018352](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L167), [TC-018353](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L168), [TC-018354](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L169), [TC-018355](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L170), [TC-018356](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L171), [TC-018357](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L172), [TC-018358](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L173), [TC-018359](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L174), [TC-018360](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L175), [TC-018361](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L176), [TC-018362](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L177), [TC-018363](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L178), [TC-018364](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L179), [TC-018365](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L180), [TC-018366](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L181), [TC-018367](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L182), [TC-018368](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L183), [TC-018369](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L184), [TC-018370](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L185), [TC-018371](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L186), [TC-018372](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L187), [TC-018373](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L188), [TC-018374](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L189), [TC-018375](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L190), [TC-018376](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L191), [TC-018377](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L192), [TC-018378](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L193), [TC-018379](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L194), [TC-018380](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L195), [TC-018381](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L196), [TC-018382](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L197), [TC-018384](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L198), [TC-018589](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L373), [TC-018590](#tc-018590), [TC-018591](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L375), [TC-018593](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L376), [TC-018594](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L377), [TC-018595](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L378), [TC-018615](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L391), [TC-018616](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L392), [TC-018617](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L393), [TC-018619](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L394), [TC-018620](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L395), [TC-018621](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L396), [TC-018761](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L493), [TC-018762](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L494), [TC-018768](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L500), [TC-018769](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L501), [TC-018775](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L507), [TC-018776](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L508), [TC-018777](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L509), [TC-018778](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L510), [TC-018789](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L521), [TC-018790](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L522), [TC-018792](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L523), [TC-018793](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L524), [TC-018805](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L530), [TC-018806](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L531), [TC-018812](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L537), [TC-018813](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L538), [TC-018820](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L545), [TC-018821](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L546), [TC-018822](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L547), [TC-018823](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L548), [TC-018825](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L549), [TC-018826](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L550), [TC-018827](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L551), [TC-018830](#tc-018830), [TC-018831](#tc-018831)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018178](#tc-018178) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json), [TD-TC-018178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json) |
| [TC-018830](#tc-018830) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-018830.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json) |
| [TC-018190](#tc-018190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018190.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json), [TD-TC-018190.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json), [TD-TC-018190.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json) |
| [TC-018207](#tc-018207) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018207.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json), [TD-TC-018207.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json), [TD-TC-018207.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json) |
| [TC-018177](#tc-018177) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018177.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json) |
| [TC-018337](#tc-018337) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018337.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json), [TD-TC-018337.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json) |
| [TC-018831](#tc-018831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-018831.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json) |
| [TC-018179](#tc-018179) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L3)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-018179.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json), [TD-TC-018179.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json) |
| [TC-018322](#tc-018322) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-018322.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json), [TD-TC-018322.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json) |
| [TC-018336](#tc-018336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018336.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json), [TD-TC-018336.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json), [TD-TC-018336.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json) |
| [TC-018590](#tc-018590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L374)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-018590.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json), [TD-TC-018590.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018178 | - | [TD-TC-018178.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018178 | - | [TD-TC-018178.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=814A0FF5C8374EDB, 9F36=AD0A, 9F37=E2849FED, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018830 | - | [TD-TC-018830.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018830 | - | [TD-TC-018830.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=11DC8DF52F339702, 9F36=7D0D, 9F37=4319B652, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018830 | - | [TD-TC-018830.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-018190 | - | [TD-TC-018190.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018190 | - | [TD-TC-018190.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=8A12BD32434C4884, 9F36=EDB2, 9F37=5036B1E1, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018207 | - | [TD-TC-018207.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018207 | - | [TD-TC-018207.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=8047CF6A4AC2F7E8, 9F36=7DC4, 9F37=671161FC, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018207 | - | [TD-TC-018207.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-018177 | - | [TD-TC-018177.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018177 | - | [TD-TC-018177.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=5FA64B816966A65F, 9F36=66DE, 9F37=EA6234EB, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018337 | - | [TD-TC-018337.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018337 | - | [TD-TC-018337.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=719ED9C80C138DBD, 9F36=61D6, 9F37=56F14833, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018831 | - | [TD-TC-018831.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018831 | - | [TD-TC-018831.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=0233E95557AB7E32, 9F36=AB8E, 9F37=5913BE6D, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018831 | - | [TD-TC-018831.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-018179 | - | [TD-TC-018179.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018179 | - | [TD-TC-018179.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=DF0DF82602C3CBBE, 9F36=BD9D, 9F37=2F00EBAD, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018322 | - | [TD-TC-018322.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018322 | - | [TD-TC-018322.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=C86B5E87305C559B, 9F36=950F, 9F37=628ECF53, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018336 | - | [TD-TC-018336.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018336 | - | [TD-TC-018336.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=12925699F582C153, 9F36=A0B8, 9F37=D9C13FA8, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018590 | - | [TD-TC-018590.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| + 1 more with the same kind of finding: [TC-018590](#tc-018590) | | | | |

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

<a id="d10"></a>

## Defect 10: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (553 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 553 test cases of the run with this defect (click to expand)</summary>

[TC-018177](#tc-018177), [TC-018178](#tc-018178), [TC-018179](#tc-018179), [TC-018180](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L4), [TC-018181](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L5), [TC-018182](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L6), [TC-018183](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L7), [TC-018184](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L8), [TC-018185](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L9), [TC-018186](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L10), [TC-018187](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L11), [TC-018188](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L12), [TC-018189](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L13), [TC-018190](#tc-018190), [TC-018191](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L15), [TC-018192](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L16), [TC-018194](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L17), [TC-018195](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L18), [TC-018196](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L19), [TC-018197](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L20), [TC-018198](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L21), [TC-018199](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L22), [TC-018200](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L23), [TC-018201](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L24), [TC-018202](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L25), [TC-018203](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L26), [TC-018204](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L27), [TC-018205](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L28), [TC-018206](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L29), [TC-018207](#tc-018207), [TC-018208](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L31), [TC-018209](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L32), [TC-018211](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L33), [TC-018212](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L34), [TC-018213](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L35), [TC-018214](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L36), [TC-018215](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L37), [TC-018216](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L38), [TC-018217](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L39), [TC-018218](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L40), [TC-018219](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L41), [TC-018220](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L42), [TC-018221](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L43), [TC-018222](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L44), [TC-018223](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L45), [TC-018224](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L46), [TC-018225](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L47), [TC-018226](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L48), [TC-018228](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L49), [TC-018229](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L50), [TC-018230](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L51), [TC-018231](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L52), [TC-018232](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L53), [TC-018233](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L54), [TC-018234](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L55), [TC-018235](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L56), [TC-018236](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L57), [TC-018237](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L58), [TC-018238](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L59), [TC-018239](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L60), [TC-018240](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L61), [TC-018241](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L62), [TC-018242](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L63), [TC-018244](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L64), [TC-018245](#tc-018245), [TC-018246](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L66), [TC-018247](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L67), [TC-018248](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L68), [TC-018249](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L69), [TC-018250](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L70), [TC-018251](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L71), [TC-018252](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L72), [TC-018253](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L73), [TC-018254](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L74), [TC-018255](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L75), [TC-018256](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L76), [TC-018257](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L77), [TC-018258](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L78), [TC-018260](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L79), [TC-018261](#tc-018261), [TC-018262](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L81), [TC-018263](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L82), [TC-018264](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L83), [TC-018265](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L84), [TC-018266](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L85), [TC-018267](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L86), [TC-018268](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L87), [TC-018269](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L88), [TC-018270](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L89), [TC-018271](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L90), [TC-018272](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L91), [TC-018273](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L92), [TC-018274](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L93), [TC-018276](#tc-018276), [TC-018277](#tc-018277), [TC-018278](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L96), [TC-018279](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L97), [TC-018280](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L98), [TC-018281](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L99), [TC-018282](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L100), [TC-018283](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L101), [TC-018284](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L102), [TC-018285](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L103), [TC-018286](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L104), [TC-018287](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L105), [TC-018288](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L106), [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107), [TC-018290](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L108), [TC-018292](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L109), [TC-018293](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L110), [TC-018294](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L111), [TC-018295](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L112), [TC-018296](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L113), [TC-018297](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L114), [TC-018298](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L115), [TC-018299](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L116), [TC-018300](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L117), [TC-018301](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L118), [TC-018302](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L119), [TC-018303](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L120), [TC-018304](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L121), [TC-018305](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L122), [TC-018306](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L123), [TC-018308](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L124), [TC-018309](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L125), [TC-018310](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L126), [TC-018311](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L127), [TC-018312](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L128), [TC-018313](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L129), [TC-018314](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L130), [TC-018315](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L131), [TC-018316](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L132), [TC-018317](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L133), [TC-018318](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L134), [TC-018319](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L135), [TC-018320](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L136), [TC-018321](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L137), [TC-018322](#tc-018322), [TC-018323](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L139), [TC-018324](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L140), [TC-018325](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L141), [TC-018326](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L142), [TC-018327](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L143), [TC-018328](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L144), [TC-018329](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L145), [TC-018330](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L146), [TC-018331](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L147), [TC-018332](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L148), [TC-018333](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L149), [TC-018334](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L150), [TC-018335](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L151), [TC-018336](#tc-018336), [TC-018337](#tc-018337), [TC-018338](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L154), [TC-018339](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L155), [TC-018340](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L156), [TC-018341](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L157), [TC-018342](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L158), [TC-018343](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L159), [TC-018344](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L160), [TC-018346](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L161), [TC-018347](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L162), [TC-018348](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L163), [TC-018349](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L164), [TC-018350](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L165), [TC-018351](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L166), [TC-018352](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L167), [TC-018353](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L168), [TC-018354](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L169), [TC-018355](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L170), [TC-018356](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L171), [TC-018357](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L172), [TC-018358](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L173), [TC-018359](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L174), [TC-018360](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L175), [TC-018361](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L176), [TC-018362](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L177), [TC-018363](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L178), [TC-018364](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L179), [TC-018365](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L180), [TC-018366](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L181), [TC-018367](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L182), [TC-018368](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L183), [TC-018369](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L184), [TC-018370](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L185), [TC-018371](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L186), [TC-018372](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L187), [TC-018373](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L188), [TC-018374](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L189), [TC-018375](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L190), [TC-018376](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L191), [TC-018377](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L192), [TC-018378](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L193), [TC-018379](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L194), [TC-018380](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L195), [TC-018381](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L196), [TC-018382](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L197), [TC-018384](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L198), [TC-018385](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L199), [TC-018386](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L200), [TC-018387](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L201), [TC-018389](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L202), [TC-018390](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L203), [TC-018391](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L204), [TC-018392](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L205), [TC-018394](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L206), [TC-018395](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L207), [TC-018396](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L208), [TC-018397](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L209), [TC-018398](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L210), [TC-018399](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L211), [TC-018400](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L212), [TC-018401](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L213), [TC-018402](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L214), [TC-018404](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L215), [TC-018405](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L216), [TC-018406](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L217), [TC-018407](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L218), [TC-018408](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L219), [TC-018409](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L220), [TC-018410](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L221), [TC-018411](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L222), [TC-018412](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L223), [TC-018413](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L224), [TC-018414](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L225), [TC-018415](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L226), [TC-018416](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L227), [TC-018417](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L228), [TC-018420](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L229), [TC-018421](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L230), [TC-018422](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L231), [TC-018423](#tc-018423), [TC-018424](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L233), [TC-018426](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L234), [TC-018427](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L235), [TC-018428](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L236), [TC-018429](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L237), [TC-018431](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L238), [TC-018432](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L239), [TC-018433](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L240), [TC-018434](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L241), [TC-018435](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L242), [TC-018436](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L243), [TC-018437](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L244), [TC-018438](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L245), [TC-018439](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L246), [TC-018441](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L247), [TC-018442](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L248), [TC-018443](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L249), [TC-018444](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L250) and 303 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018245](#tc-018245) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018245.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json), [TD-TC-018245.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json) |
| [TC-018261](#tc-018261) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018261.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json), [TD-TC-018261.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json) |
| [TC-018178](#tc-018178) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json), [TD-TC-018178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json) |
| [TC-018277](#tc-018277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018277.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json), [TD-TC-018277.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json) |
| [TC-018190](#tc-018190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018190.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json), [TD-TC-018190.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json), [TD-TC-018190.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json) |
| [TC-018207](#tc-018207) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018207.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json), [TD-TC-018207.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json), [TD-TC-018207.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json) |
| [TC-018423](#tc-018423) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) -> declined | [TD-TC-018423.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json) |
| [TC-018177](#tc-018177) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018177.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json) |
| [TC-018276](#tc-018276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018276.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json) |
| [TC-018337](#tc-018337) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018337.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json), [TD-TC-018337.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json) |
| [TC-018831](#tc-018831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-018831.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json) |
| [TC-018179](#tc-018179) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L3)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-018179.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json), [TD-TC-018179.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json) |
| + 3 more: [TC-018322](#tc-018322), [TC-018336](#tc-018336), [TC-018590](#tc-018590) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018245 | 1 | [TD-TC-018245.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567342158741041` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018245 | 1 | [TD-TC-018245.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0431` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018245 | 2 | [TD-TC-018245.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567342158741041` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018245 | 2 | [TD-TC-018245.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0431` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018261 | 1 | [TD-TC-018261.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567869114599741` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018261 | 1 | [TD-TC-018261.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0227` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018261 | 2 | [TD-TC-018261.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567869114599741` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018261 | 2 | [TD-TC-018261.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0227` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018178 | 1 | [TD-TC-018178.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565761605152274` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018178 | 1 | [TD-TC-018178.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `30082017167642267710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018178 | 2 | [TD-TC-018178.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565761605152274` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018178 | 2 | [TD-TC-018178.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3008` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018277 | 1 | [TD-TC-018277.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5561739514232654` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018277 | 1 | [TD-TC-018277.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1031` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018277 | 2 | [TD-TC-018277.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5561739514232654` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018277 | 2 | [TD-TC-018277.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1031` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018190 | 1 | [TD-TC-018190.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565098374252963` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018190 | 1 | [TD-TC-018190.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `28092013224373987610` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018190 | 2 | [TD-TC-018190.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565098374252963` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018190 | 2 | [TD-TC-018190.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2809` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018207 | 1 | [TD-TC-018207.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560944713580702` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018207 | 1 | [TD-TC-018207.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31102019016076028110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018207 | 2 | [TD-TC-018207.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560944713580702` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018207 | 2 | [TD-TC-018207.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| + 9 more with the same kind of finding: [TC-018423](#tc-018423), [TC-018177](#tc-018177), [TC-018276](#tc-018276), [TC-018337](#tc-018337), [TC-018831](#tc-018831), [TC-018179](#tc-018179), [TC-018322](#tc-018322), [TC-018336](#tc-018336), [TC-018590](#tc-018590) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-018245.step1.purchase.meta.json lists AccountNumber = '5567342158741041' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567342158741041'.
- Declared stand-in: test_data_meta/TD-TC-018245.step1.purchase.meta.json lists CardDiscretionaryBlockData = '0431' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0431'.
- Declared stand-in: test_data_meta/TD-TC-018245.step2.reversal.meta.json lists AccountNumber = '5567342158741041' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567342158741041'.
- Declared stand-in: test_data_meta/TD-TC-018245.step2.reversal.meta.json lists CardDiscretionaryBlockData = '0431' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0431'.
- Declared stand-in: test_data_meta/TD-TC-018423.meta.json lists AccountNumber = '5568508906362640' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568508906362640'.
- Declared stand-in: test_data_meta/TD-TC-018423.meta.json lists CardDiscretionaryBlockData = '3012' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3012'.
- Declared stand-in: test_data_meta/TD-TC-018177.meta.json lists CardDiscretionaryBlockData = '31012013746667380410' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31012013746667380410'.
- Declared stand-in: test_data_meta/TD-TC-018337.step1.auth-only.meta.json lists AccountNumber = '5532527194362412' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532527194362412'.
- Declared stand-in: test_data_meta/TD-TC-018337.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '31032015396656468410' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31032015396656468410'.
- Declared stand-in: test_data_meta/TD-TC-018322.step2.completion.meta.json lists AccountNumber = '5569278349378459' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569278349378459'.
- Declared stand-in: test_data_meta/TD-TC-018322.step2.completion.meta.json lists CardDiscretionaryBlockData = '3005' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3005'.
- Declared stand-in: test_data_meta/TD-TC-018590.step1.return.meta.json lists AccountNumber = '5560995979497817' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560995979497817'.
- Declared stand-in: test_data_meta/TD-TC-018590.step1.return.meta.json lists CardDiscretionaryBlockData = '30112018171930223510' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '30112018171930223510'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-018245](#tc-018245), step 1, `TD-TC-018245.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5567342158741041",
// expected
"AccountNumber": "5567342158741041",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "0431",
// expected
"CardDiscretionaryBlockData": "0431",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d11"></a>

## Defect 11: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (59 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 59 test cases of the run with this defect (click to expand)</summary>

[TC-018276](#tc-018276), [TC-018277](#tc-018277), [TC-018278](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L96), [TC-018279](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L97), [TC-018280](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L98), [TC-018281](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L99), [TC-018282](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L100), [TC-018283](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L101), [TC-018284](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L102), [TC-018285](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L103), [TC-018286](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L104), [TC-018287](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L105), [TC-018288](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L106), [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107), [TC-018290](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L108), [TC-018523](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L317), [TC-018525](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L318), [TC-018526](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L319), [TC-018527](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L320), [TC-018528](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L321), [TC-018530](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L322), [TC-018531](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L323), [TC-018532](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L324), [TC-018533](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L325), [TC-018534](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L326), [TC-018535](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L327), [TC-018536](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L328), [TC-018537](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L329), [TC-018538](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L330), [TC-018539](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L331), [TC-018540](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L332), [TC-018541](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L333), [TC-018542](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L334), [TC-018543](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L335), [TC-018544](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L336), [TC-018545](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L337), [TC-018546](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L338), [TC-018547](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L339), [TC-018548](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L340), [TC-018549](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L341), [TC-018550](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L342), [TC-018551](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L343), [TC-018555](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L344), [TC-018609](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L387), [TC-018610](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L388), [TC-018635](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L405), [TC-018636](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L406), [TC-018655](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L419), [TC-018656](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L420), [TC-018675](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L433), [TC-018676](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L434), [TC-018695](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L447), [TC-018696](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L448), [TC-018715](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L461), [TC-018716](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L462), [TC-018735](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L475), [TC-018736](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L476), [TC-018755](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L489), [TC-018756](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L490)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018277](#tc-018277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018277.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json), [TD-TC-018277.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json) |
| [TC-018276](#tc-018276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018276.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018277 | - | Card Discretionary Block Data (entry mode 10 steps) | `1031` | Expiry format for stored credentials is not stated |
| TC-018276 | - | Card Discretionary Block Data (entry mode 10 steps) | `0131` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d12"></a>

## Defect 12: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 3 shown (220 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 220 test cases of the run with this defect (click to expand)</summary>

[TC-018183](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L7), [TC-018184](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L8), [TC-018185](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L9), [TC-018187](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L11), [TC-018188](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L12), [TC-018189](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L13), [TC-018190](#tc-018190), [TC-018200](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L23), [TC-018201](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L24), [TC-018202](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L25), [TC-018204](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L27), [TC-018205](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L28), [TC-018206](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L29), [TC-018207](#tc-018207), [TC-018211](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L33), [TC-018218](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L40), [TC-018219](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L41), [TC-018220](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L42), [TC-018222](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L44), [TC-018223](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L45), [TC-018224](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L46), [TC-018225](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L47), [TC-018234](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L55), [TC-018235](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L56), [TC-018236](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L57), [TC-018238](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L59), [TC-018239](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L60), [TC-018240](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L61), [TC-018241](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L62), [TC-018250](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L70), [TC-018251](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L71), [TC-018252](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L72), [TC-018254](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L74), [TC-018255](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L75), [TC-018256](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L76), [TC-018257](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L77), [TC-018266](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L85), [TC-018267](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L86), [TC-018268](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L87), [TC-018270](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L89), [TC-018271](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L90), [TC-018272](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L91), [TC-018273](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L92), [TC-018282](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L100), [TC-018283](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L101), [TC-018284](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L102), [TC-018286](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L104), [TC-018287](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L105), [TC-018288](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L106), [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107), [TC-018298](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L115), [TC-018299](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L116), [TC-018300](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L117), [TC-018302](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L119), [TC-018303](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L120), [TC-018304](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L121), [TC-018305](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L122), [TC-018326](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L142), [TC-018328](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L144), [TC-018329](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L145), [TC-018334](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L150), [TC-018335](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L151), [TC-018366](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L181), [TC-018368](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L183), [TC-018369](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L184), [TC-018374](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L189), [TC-018375](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L190), [TC-018385](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L199), [TC-018404](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L215), [TC-018406](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L217), [TC-018407](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L218), [TC-018410](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L221), [TC-018411](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L222), [TC-018441](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L247), [TC-018443](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L249), [TC-018444](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L250), [TC-018447](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L253), [TC-018448](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L254), [TC-018474](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L275), [TC-018476](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L277), [TC-018477](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L278), [TC-018480](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L281), [TC-018481](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L282), [TC-018507](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L303), [TC-018509](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L305), [TC-018510](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L306), [TC-018513](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L309), [TC-018514](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L310), [TC-018539](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L331), [TC-018541](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L333), [TC-018542](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L334), [TC-018545](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L337), [TC-018546](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L338), [TC-018573](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L359), [TC-018575](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L361), [TC-018576](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L362), [TC-018579](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L365), [TC-018580](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L366), [TC-018589](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L373), [TC-018590](#tc-018590), [TC-018591](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L375), [TC-018593](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L376), [TC-018594](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L377), [TC-018595](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L378), [TC-018597](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L379), [TC-018598](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L380), [TC-018600](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L381), [TC-018601](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L382), [TC-018603](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L383), [TC-018604](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L384), [TC-018606](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L385), [TC-018607](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L386), [TC-018609](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L387), [TC-018610](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L388), [TC-018612](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L389), [TC-018613](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L390), [TC-018615](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L391), [TC-018616](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L392), [TC-018617](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L393), [TC-018619](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L394), [TC-018620](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L395), [TC-018621](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L396), [TC-018623](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L397), [TC-018624](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L398), [TC-018626](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L399), [TC-018627](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L400), [TC-018629](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L401), [TC-018630](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L402), [TC-018632](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L403), [TC-018633](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L404), [TC-018635](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L405), [TC-018636](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L406), [TC-018638](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L407), [TC-018639](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L408), [TC-018641](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L409), [TC-018642](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L410), [TC-018646](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L413), [TC-018647](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L414), [TC-018649](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L415), [TC-018650](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L416), [TC-018652](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L417), [TC-018653](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L418), [TC-018655](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L419), [TC-018656](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L420), [TC-018658](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L421), [TC-018659](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L422), [TC-018661](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L423), [TC-018662](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L424), [TC-018666](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L427), [TC-018667](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L428), [TC-018669](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L429), [TC-018670](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L430), [TC-018672](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L431), [TC-018673](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L432), [TC-018675](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L433), [TC-018676](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L434), [TC-018678](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L435), [TC-018679](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L436), [TC-018681](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L437), [TC-018682](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L438), [TC-018686](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L441), [TC-018687](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L442), [TC-018689](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L443), [TC-018690](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L444), [TC-018692](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L445), [TC-018693](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L446), [TC-018695](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L447), [TC-018696](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L448), [TC-018698](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L449), [TC-018699](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L450), [TC-018701](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L451), [TC-018702](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L452), [TC-018706](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L455), [TC-018707](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L456), [TC-018709](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L457), [TC-018710](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L458), [TC-018712](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L459), [TC-018713](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L460), [TC-018715](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L461), [TC-018716](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L462), [TC-018718](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L463), [TC-018719](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L464), [TC-018721](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L465), [TC-018722](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L466), [TC-018726](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L469), [TC-018727](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L470), [TC-018729](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L471), [TC-018730](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L472), [TC-018732](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L473), [TC-018733](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L474), [TC-018735](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L475), [TC-018736](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L476), [TC-018738](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L477), [TC-018739](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L478), [TC-018741](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L479), [TC-018742](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L480), [TC-018746](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L483), [TC-018747](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L484), [TC-018749](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L485), [TC-018750](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L486), [TC-018752](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L487), [TC-018753](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L488), [TC-018755](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L489), [TC-018756](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L490), [TC-018758](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L491), [TC-018759](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L492), [TC-018776](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L508), [TC-018778](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L510), [TC-018780](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L512), [TC-018782](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L514), [TC-018784](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L516), [TC-018786](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L518), [TC-018788](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L520), [TC-018805](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L530), [TC-018806](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L531), [TC-018807](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L532), [TC-018808](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L533), [TC-018809](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L534), [TC-018810](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L535), [TC-018811](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L536)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018190](#tc-018190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018190.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json), [TD-TC-018190.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json), [TD-TC-018190.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json) |
| [TC-018207](#tc-018207) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018207.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json), [TD-TC-018207.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json), [TD-TC-018207.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json) |
| [TC-018590](#tc-018590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L374)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-018590.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json), [TD-TC-018590.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018190 | - | test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response` | `step 2 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-018207 | - | test case record [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30) → `step 2 expected_response` | `step 2 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-018590 | - | test case record [test_cases.jsonl line 374](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L374) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d13"></a>

## Defect 13: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 5 shown (92 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 92 test cases of the run with this defect (click to expand)</summary>

[TC-018190](#tc-018190), [TC-018191](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L15), [TC-018207](#tc-018207), [TC-018208](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L31), [TC-018225](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L47), [TC-018226](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L48), [TC-018241](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L62), [TC-018242](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L63), [TC-018257](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L77), [TC-018258](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L78), [TC-018273](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L92), [TC-018274](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L93), [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107), [TC-018290](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L108), [TC-018305](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L122), [TC-018306](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L123), [TC-018335](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L151), [TC-018336](#tc-018336), [TC-018337](#tc-018337), [TC-018375](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L190), [TC-018376](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L191), [TC-018377](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L192), [TC-018411](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L222), [TC-018412](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L223), [TC-018413](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L224), [TC-018448](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L254), [TC-018449](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L255), [TC-018450](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L256), [TC-018481](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L282), [TC-018482](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L283), [TC-018483](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L284), [TC-018514](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L310), [TC-018515](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L311), [TC-018516](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L312), [TC-018546](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L338), [TC-018547](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L339), [TC-018548](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L340), [TC-018580](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L366), [TC-018581](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L367), [TC-018582](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L368), [TC-018590](#tc-018590), [TC-018594](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L377), [TC-018598](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L380), [TC-018601](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L382), [TC-018604](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L384), [TC-018607](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L386), [TC-018610](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L388), [TC-018613](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L390), [TC-018616](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L392), [TC-018620](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L395), [TC-018624](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L398), [TC-018627](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L400), [TC-018630](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L402), [TC-018633](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L404), [TC-018636](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L406), [TC-018639](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L408), [TC-018642](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L410), [TC-018647](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L414), [TC-018650](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L416), [TC-018653](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L418), [TC-018656](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L420), [TC-018659](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L422), [TC-018662](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L424), [TC-018667](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L428), [TC-018670](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L430), [TC-018673](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L432), [TC-018676](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L434), [TC-018679](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L436), [TC-018682](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L438), [TC-018687](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L442), [TC-018690](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L444), [TC-018693](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L446), [TC-018696](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L448), [TC-018699](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L450), [TC-018702](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L452), [TC-018707](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L456), [TC-018710](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L458), [TC-018713](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L460), [TC-018716](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L462), [TC-018719](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L464), [TC-018722](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L466), [TC-018727](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L470), [TC-018730](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L472), [TC-018733](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L474), [TC-018736](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L476), [TC-018739](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L478), [TC-018742](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L480), [TC-018747](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L484), [TC-018750](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L486), [TC-018753](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L488), [TC-018756](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L490), [TC-018759](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L492)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018190](#tc-018190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018190.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json), [TD-TC-018190.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json), [TD-TC-018190.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json) |
| [TC-018207](#tc-018207) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018207.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json), [TD-TC-018207.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json), [TD-TC-018207.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json) |
| [TC-018337](#tc-018337) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018337.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json), [TD-TC-018337.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json) |
| [TC-018336](#tc-018336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018336.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json), [TD-TC-018336.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json), [TD-TC-018336.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json) |
| [TC-018590](#tc-018590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L374)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-018590.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json), [TD-TC-018590.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018190 | 3 | [TD-TC-018190.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json#L5) → `Totals Data Segment` | `G2F09JV4, 6RTI8DPY, 244VHX1O` | The device version fields of the Totals Request are generated values |
| TC-018207 | 3 | [TD-TC-018207.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json#L5) → `Totals Data Segment` | `2Z2DAAKG, OFEFA5T6, MZFHQ4JO` | The device version fields of the Totals Request are generated values |
| TC-018337 | 2 | [TD-TC-018337.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json#L5) → `Totals Data Segment` | `O44UOGLX, 4DOUNTP7, MDPU4O1P` | The device version fields of the Totals Request are generated values |
| TC-018336 | 3 | [TD-TC-018336.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json#L5) → `Totals Data Segment` | `EIPA1VJE, F43X33AV, LCVY24T0` | The device version fields of the Totals Request are generated values |
| TC-018590 | 2 | [TD-TC-018590.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json#L5) → `Totals Data Segment` | `8HGAZTGQ, T4P0AUB0, PBRLH5ES` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-018190](#tc-018190), step 3, `TD-TC-018190.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
```

<a id="d14"></a>

## Defect 14: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (22 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 22 test cases of the run with this defect (click to expand)</summary>

[TC-018322](#tc-018322), [TC-018323](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L139), [TC-018327](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L143), [TC-018328](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L144), [TC-018329](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L145), [TC-018330](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L146), [TC-018331](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L147), [TC-018332](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L148), [TC-018333](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L149), [TC-018336](#tc-018336), [TC-018342](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L158), [TC-018361](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L176), [TC-018362](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L177), [TC-018367](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L182), [TC-018368](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L183), [TC-018369](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L184), [TC-018370](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L185), [TC-018371](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L186), [TC-018372](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L187), [TC-018373](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L188), [TC-018376](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L191), [TC-018380](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L195)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018322](#tc-018322) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-018322.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json), [TD-TC-018322.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json) |
| [TC-018336](#tc-018336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018336.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json), [TD-TC-018336.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json), [TD-TC-018336.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018322 | 2 | TD-TC-018322.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-018336 | 2 | TD-TC-018336.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

### Expected behavior

- Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.

### Why it matters

- ATL105 says EMV data is not required on reversal transactions, but it says nothing about completions. The completion is a preauthorized Purchase/Capture (it carries the authorization's Approval Number).

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Section 10.14.2.4 Supported Transaction Types (EMV), PDF p.161 (printed 10-82): "EMV data is not required on Reversal transactions." ([ATL105 text line 7663](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7663))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

<a id="d15"></a>

## Defect 15: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-018336](#tc-018336), [TC-018376](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L191), [TC-018412](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L223), [TC-018449](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L255), [TC-018482](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L283), [TC-018515](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L311), [TC-018547](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L339), [TC-018581](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L367)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018336](#tc-018336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018336.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json), [TD-TC-018336.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json), [TD-TC-018336.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018336 | 3 | [TD-TC-018336.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the CC bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-018336](#tc-018336), step 3, `TD-TC-018336.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d16"></a>

## Defect 16: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-018590](#tc-018590), [TC-018594](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L377), [TC-018598](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L380), [TC-018601](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L382), [TC-018604](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L384), [TC-018607](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L386), [TC-018610](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L388), [TC-018613](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L390)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018590](#tc-018590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L374)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-018590.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json), [TD-TC-018590.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018590 | 2 | [TD-TC-018590.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-018590](#tc-018590), step 2, `TD-TC-018590.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d17"></a>

## Defect 17: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 2 shown (37 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 37 test cases of the run with this defect (click to expand)</summary>

[TC-018309](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L125), [TC-018315](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L131), [TC-018316](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L132), [TC-018324](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L140), [TC-018348](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L163), [TC-018354](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L169), [TC-018355](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L170), [TC-018363](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L178), [TC-018387](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L201), [TC-018394](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L206), [TC-018402](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L214), [TC-018424](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L233), [TC-018431](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L238), [TC-018439](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L246), [TC-018457](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L261), [TC-018464](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L266), [TC-018472](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L274), [TC-018490](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L289), [TC-018497](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L294), [TC-018505](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L302), [TC-018523](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L317), [TC-018530](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L322), [TC-018538](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L330), [TC-018556](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L345), [TC-018563](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L350), [TC-018571](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L358), [TC-018819](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L544), [TC-018820](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L545), [TC-018821](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L546), [TC-018822](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L547), [TC-018823](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L548), [TC-018825](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L549), [TC-018826](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L550), [TC-018827](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L551), [TC-018829](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L553), [TC-018830](#tc-018830), [TC-018831](#tc-018831)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018830](#tc-018830) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-018830.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json) |
| [TC-018831](#tc-018831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555)) | `pending_sme` | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-018831.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018830 | - | test case record [test_cases.jsonl line 554](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |
| TC-018831 | - | test case record [test_cases.jsonl line 555](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |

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
| Information | Join Account Number and expiry with '=' in the wire message | [TC-018245](#tc-018245), [TC-018261](#tc-018261), [TC-018178](#tc-018178), [TC-018277](#tc-018277), [TC-018190](#tc-018190), [TC-018207](#tc-018207), [TC-018423](#tc-018423), [TC-018179](#tc-018179), [TC-018322](#tc-018322), [TC-018336](#tc-018336) | `5567342158741041 / 0431` | [TD-TC-018245.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L14), [TD-TC-018245.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567342158741041=0431. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-018245](#tc-018245), [TC-018261](#tc-018261), [TC-018178](#tc-018178), [TC-018277](#tc-018277), [TC-018322](#tc-018322) | `000002` | [TD-TC-018245.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `182451`). |
| Intended violation of a negative test (correct) | Account Number is not valid | [TC-018830](#tc-018830) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-018830.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-018423](#tc-018423) | `(empty)` | [TD-TC-018423.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-018179](#tc-018179) | `JX41894821002` | [TD-TC-018179.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-018245"></a>

### TC-018245 (BR17_TS5_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65) · **Every field against ATL105:** [Result_MD_Folder/TC-018245.md](Result_MD_Folder/TC-018245.md) · **Step-by-step guide:** [TC-018245-Manual-Validation.md](Manual%20Validation/TC-018245-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018245.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018245.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0431` | [TD-TC-018245.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3104` - the expiry as YYMM (the original's MMYY `0431` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018245.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L9), [TD-TC-018245.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567342158741041` | [TD-TC-018245.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0431` | [TD-TC-018245.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567342158741041` | [TD-TC-018245.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0431` | [TD-TC-018245.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-018245.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `182451`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567342158741041 / 0431` | [TD-TC-018245.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L14), [TD-TC-018245.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567342158741041=0431. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018245.step1.purchase.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5567342158741041",
      "CardDiscretionaryBlockData": "0431",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182451",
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

<details open><summary>Test data - expected, step 1: TD-TC-018245.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5567342158741041",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0431",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182451",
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

<details><summary>Test data - actual, step 2: TD-TC-018245.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5567342158741041",
      "CardDiscretionaryBlockData": "0431",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "2HZ0BH",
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

<details open><summary>Test data - expected, step 2: TD-TC-018245.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5567342158741041",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3104",  // INFO: the wire message sends AccountNumber '=' this value: 5567342158741041=0431; D-16: expiry as YYMM - the original's MMYY 0431 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('182451') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "2HZ0BH",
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

<a id="tc-018261"></a>

### TC-018261 (BR17_TS6_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 80](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L80) · **Every field against ATL105:** [Result_MD_Folder/TC-018261.md](Result_MD_Folder/TC-018261.md) · **Step-by-step guide:** [TC-018261-Manual-Validation.md](Manual%20Validation/TC-018261-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018261.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018261.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0227` | [TD-TC-018261.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2702` - the expiry as YYMM (the original's MMYY `0227` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018261.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json#L9), [TD-TC-018261.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567869114599741` | [TD-TC-018261.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0227` | [TD-TC-018261.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567869114599741` | [TD-TC-018261.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0227` | [TD-TC-018261.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-018261.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `182611`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567869114599741 / 0227` | [TD-TC-018261.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L14), [TD-TC-018261.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567869114599741=0227. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018261.step1.purchase.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5567869114599741",
      "CardDiscretionaryBlockData": "0227",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182611",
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

<details open><summary>Test data - expected, step 1: TD-TC-018261.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5567869114599741",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0227",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182611",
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

<details><summary>Test data - actual, step 2: TD-TC-018261.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5567869114599741",
      "CardDiscretionaryBlockData": "0227",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "PM8CZH",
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

<details open><summary>Test data - expected, step 2: TD-TC-018261.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5567869114599741",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2702",  // INFO: the wire message sends AccountNumber '=' this value: 5567869114599741=0227; D-16: expiry as YYMM - the original's MMYY 0227 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('182611') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "PM8CZH",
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

<a id="tc-018178"></a>

### TC-018178 (BR17_TS1_TC3) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L2) · **Every field against ATL105:** [Result_MD_Folder/TC-018178.md](Result_MD_Folder/TC-018178.md) · **Step-by-step guide:** [TC-018178-Manual-Validation.md](Manual%20Validation/TC-018178-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018178.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018178.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018178.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=814A0FF5C8374EDB, 9F36=AD0A, 9F37=E2849FED, 95=8000008000` | [TD-TC-018178.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018178.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L9), [TD-TC-018178.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565761605152274` | [TD-TC-018178.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30082017167642267710` | [TD-TC-018178.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565761605152274` | [TD-TC-018178.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3008` | [TD-TC-018178.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-018178.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `181781`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565761605152274 / 3008` | [TD-TC-018178.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L14), [TD-TC-018178.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565761605152274=3008. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018178.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5565761605152274",
      "CardDiscretionaryBlockData": "30082017167642267710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181781",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608814A0FF5C8374EDB9F2701809F3303E0F0C89F34035E03029F3501229F3602AD0A9F3704E2849FED9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018178.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5565761605152274",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30082017167642267710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181781",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608814A0FF5C8374EDB9F2701809F3303E0F0C89F34035E03029F3501229F3602AD0A9F3704E2849FED9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018178.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5565761605152274",
      "CardDiscretionaryBlockData": "3008",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "V3R1D2",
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

<details open><summary>Test data - expected, step 2: TD-TC-018178.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5565761605152274",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3008",  // INFO: the wire message sends AccountNumber '=' this value: 5565761605152274=3008; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('181781') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "V3R1D2",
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

<a id="tc-018277"></a>

### TC-018277 (BR17_TS7_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L95) · **Every field against ATL105:** [Result_MD_Folder/TC-018277.md](Result_MD_Folder/TC-018277.md) · **Step-by-step guide:** [TC-018277-Manual-Validation.md](Manual%20Validation/TC-018277-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018277.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-018277.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018277.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `1031` | [TD-TC-018277.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3110` - the expiry as YYMM (the original's MMYY `1031` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-018277.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018277.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L9), [TD-TC-018277.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561739514232654` | [TD-TC-018277.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1031` | [TD-TC-018277.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561739514232654` | [TD-TC-018277.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1031` | [TD-TC-018277.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1031` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-018277.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `182771`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5561739514232654 / 1031` | [TD-TC-018277.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L14), [TD-TC-018277.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5561739514232654=1031. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018277.step1.purchase.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5561739514232654",
      "CardDiscretionaryBlockData": "1031",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182771",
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

<details open><summary>Test data - expected, step 1: TD-TC-018277.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5561739514232654",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1031",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182771",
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

<details><summary>Test data - actual, step 2: TD-TC-018277.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5561739514232654",
      "CardDiscretionaryBlockData": "1031",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "KXNWQ0",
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

<details open><summary>Test data - expected, step 2: TD-TC-018277.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5561739514232654",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3110",  // INFO: the wire message sends AccountNumber '=' this value: 5561739514232654=1031; D-16: expiry as YYMM - the original's MMYY 1031 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('182771') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "KXNWQ0",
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

<a id="tc-018830"></a>

### TC-018830 (BR17_TS26_TC1) - Account Number one byte over its documented maximum length (24)

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined. **What the test does:** step 1 sends `E078` (Balance Inquiry), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 554](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554) · **Every field against ATL105:** [Result_MD_Folder/TC-018830.md](Result_MD_Folder/TC-018830.md) · **Step-by-step guide:** [TC-018830-Manual-Validation.md](Manual%20Validation/TC-018830-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `E078` | [TD-TC-018830.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '078' = see Appendix E. |
| D-09 | The card data is empty (Card Discretionary Block Data) | Test data defect | `(empty)` | [TD-TC-018830.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 554](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018830.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=11DC8DF52F339702, 9F36=7D0D, 9F37=4319B652, 95=8000008000` | [TD-TC-018830.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-018830.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018830.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Account Number is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-018830.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |

<details><summary>Test data - actual, step 1: TD-TC-018830.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "073",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "078"
      },
      "AccountNumber": "AAAAAAAAAAAAAAAAAAAAAAAAA",
      "CardDiscretionaryBlockData": "",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188301",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601259C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260811DC8DF52F3397029F2701809F3303E0F0C89F34035E03029F3501229F36027D0D9F37044319B6529F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018830.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "073",  // I-01: recalculate: 060 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '078' = see Appendix E.
        "TransactionType": "E",
        "CardType": "078"
      },
      "AccountNumber": "AAAAAAAAAAAAAAAAAAAAAAAAA",  // N-01: different from step None ('A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).') on purpose - the rule this negative test breaks; keep
      "CardDiscretionaryBlockData": "",  // D-09: Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card pr
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188301",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601259C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260811DC8DF52F3397029F2701809F3303E0F0C89F34035E03029F3501229F36027D0D9F37044319B6529F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-018190"></a>

### TC-018190 (BR17_TS1_TC15) - Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14) · **Every field against ATL105:** [Result_MD_Folder/TC-018190.md](Result_MD_Folder/TC-018190.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018190.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018190.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-018190.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 2 expected_response` = `null` | test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018190.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=8A12BD32434C4884, 9F36=EDB2, 9F37=5036B1E1, 95=8000008000` | [TD-TC-018190.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `G2F09JV4, 6RTI8DPY, 244VHX1O` | [TD-TC-018190.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018190.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L9), [TD-TC-018190.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565098374252963` | [TD-TC-018190.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28092013224373987610` | [TD-TC-018190.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565098374252963` | [TD-TC-018190.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2809` | [TD-TC-018190.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565098374252963 / 2809` | [TD-TC-018190.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json#L14), [TD-TC-018190.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565098374252963=2809. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018190.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5565098374252963",
      "CardDiscretionaryBlockData": "28092013224373987610",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088A12BD32434C48849F2701809F3303E0F0C89F34035E03029F3501229F3602EDB29F37045036B1E19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018190.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5565098374252963",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28092013224373987610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088A12BD32434C48849F2701809F3303E0F0C89F34035E03029F3501229F3602EDB29F37045036B1E19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018190.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5565098374252963",
      "CardDiscretionaryBlockData": "2809",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181901",
      "ApprovalNumber": "9HM89F",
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

<details open><summary>Test data - expected, step 2: TD-TC-018190.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5565098374252963",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2809",  // INFO: the wire message sends AccountNumber '=' this value: 5565098374252963=2809; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181901",
      "ApprovalNumber": "9HM89F",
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

<details><summary>Test data - actual, step 3: TD-TC-018190.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "G2F09JV4",
      "SoftwareVersion": "6RTI8DPY",
      "FirmwareVersion": "244VHX1O",
      "SequenceNumber": "181902",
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

<details open><summary>Test data - expected, step 3: TD-TC-018190.step3.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "G2F09JV4",
      "SoftwareVersion": "6RTI8DPY",
      "FirmwareVersion": "244VHX1O",
      "SequenceNumber": "181902",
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

<a id="tc-018207"></a>

### TC-018207 (BR17_TS2_TC16) - Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30) · **Every field against ATL105:** [Result_MD_Folder/TC-018207.md](Result_MD_Folder/TC-018207.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018207.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018207.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-018207.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 2 expected_response` = `null` | test case record [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30) → `step 2 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018207.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=8047CF6A4AC2F7E8, 9F36=7DC4, 9F37=671161FC, 95=8000008000` | [TD-TC-018207.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-018207.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `2Z2DAAKG, OFEFA5T6, MZFHQ4JO` | [TD-TC-018207.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018207.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L9), [TD-TC-018207.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560944713580702` | [TD-TC-018207.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31102019016076028110` | [TD-TC-018207.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560944713580702` | [TD-TC-018207.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3110` | [TD-TC-018207.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560944713580702 / 3110` | [TD-TC-018207.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json#L14), [TD-TC-018207.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560944713580702=3110. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018207.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5560944713580702",
      "CardDiscretionaryBlockData": "31102019016076028110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182071",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088047CF6A4AC2F7E89F2701809F3303E0F0C89F34035E03029F3501229F36027DC49F3704671161FC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018207.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5560944713580702",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31102019016076028110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182071",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088047CF6A4AC2F7E89F2701809F3303E0F0C89F34035E03029F3501229F36027DC49F3704671161FC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018207.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5560944713580702",
      "CardDiscretionaryBlockData": "3110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182071",
      "ApprovalNumber": "UH3QAI",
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

<details open><summary>Test data - expected, step 2: TD-TC-018207.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5560944713580702",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3110",  // INFO: the wire message sends AccountNumber '=' this value: 5560944713580702=3110; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182071",
      "ApprovalNumber": "UH3QAI",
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

<details><summary>Test data - actual, step 3: TD-TC-018207.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "2Z2DAAKG",
      "SoftwareVersion": "OFEFA5T6",
      "FirmwareVersion": "MZFHQ4JO",
      "SequenceNumber": "182072",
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

<details open><summary>Test data - expected, step 3: TD-TC-018207.step3.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "2Z2DAAKG",
      "SoftwareVersion": "OFEFA5T6",
      "FirmwareVersion": "MZFHQ4JO",
      "SequenceNumber": "182072",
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

<a id="tc-018423"></a>

### TC-018423 (BR17_TS11_TC34) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C078` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L232) · **Every field against ATL105:** [Result_MD_Folder/TC-018423.md](Result_MD_Folder/TC-018423.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C078` | [TD-TC-018423.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '078' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018423.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568508906362640` | [TD-TC-018423.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3012` | [TD-TC-018423.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-018423.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568508906362640 / 3012` | [TD-TC-018423.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json#L14), [TD-TC-018423.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568508906362640=3012. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018423.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5568508906362640",
      "CardDiscretionaryBlockData": "3012",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "184231",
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

<details open><summary>Test data - expected, step 1: TD-TC-018423.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '078' = see Appendix E.
        "TransactionType": "C",
        "CardType": "078"
      },
      "AccountNumber": "5568508906362640",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3012",  // INFO: the wire message sends AccountNumber '=' this value: 5568508906362640=3012; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "184231",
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

<a id="tc-018177"></a>

### TC-018177 (BR17_TS1_TC2) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-018177.md](Result_MD_Folder/TC-018177.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018177.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018177.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=5FA64B816966A65F, 9F36=66DE, 9F37=EA6234EB, 95=8000008000` | [TD-TC-018177.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018177.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564258098230916` | [TD-TC-018177.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31012013746667380410` | [TD-TC-018177.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-018177.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5564258098230916",
      "CardDiscretionaryBlockData": "31012013746667380410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181771",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601049C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085FA64B816966A65F9F2701809F3303E0F0C89F34035E03029F3501229F360266DE9F3704EA6234EB9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018177.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5564258098230916",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31012013746667380410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181771",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601049C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085FA64B816966A65F9F2701809F3303E0F0C89F34035E03029F3501229F360266DE9F3704EA6234EB9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-018276"></a>

### TC-018276 (BR17_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 94](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L94) · **Every field against ATL105:** [Result_MD_Folder/TC-018276.md](Result_MD_Folder/TC-018276.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018276.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-018276.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018276.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532909177508767` | [TD-TC-018276.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0131` | [TD-TC-018276.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0131` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-018276.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5532909177508767",
      "CardDiscretionaryBlockData": "0131",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182761",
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

<details open><summary>Test data - expected, step 1: TD-TC-018276.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5532909177508767",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0131",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "182761",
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

<a id="tc-018337"></a>

### TC-018337 (BR17_TS9_TC31) - Running total / state: Authorization Only approved -> Totals Request

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 153](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L153) · **Every field against ATL105:** [Result_MD_Folder/TC-018337.md](Result_MD_Folder/TC-018337.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-018337.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `AO  ` | [TD-TC-018337.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00000000` | [TD-TC-018337.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json#L5) → `Totals Data Segment` | Leave out the AO bucket and send Grand Total 00000000 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018337.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=719ED9C80C138DBD, 9F36=61D6, 9F37=56F14833, 95=8000008000` | [TD-TC-018337.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `O44UOGLX, 4DOUNTP7, MDPU4O1P` | [TD-TC-018337.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018337.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532527194362412` | [TD-TC-018337.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31032015396656468410` | [TD-TC-018337.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-018337.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5532527194362412",
      "CardDiscretionaryBlockData": "31032015396656468410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "183371",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608719ED9C80C138DBD9F2701809F3303E0F0C89F34035E03029F3501229F360261D69F370456F148339F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018337.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5532527194362412",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31032015396656468410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "183371",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608719ED9C80C138DBD9F2701809F3303E0F0C89F34035E03029F3501229F360261D69F370456F148339F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018337.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "O44UOGLX",
      "SoftwareVersion": "4DOUNTP7",
      "FirmwareVersion": "MDPU4O1P",
      "SequenceNumber": "183372",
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

<details open><summary>Test data - expected, step 2: TD-TC-018337.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "O44UOGLX",
      "SoftwareVersion": "4DOUNTP7",
      "FirmwareVersion": "MDPU4O1P",
      "SequenceNumber": "183372",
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

<a id="tc-018831"></a>

### TC-018831 (BR17_TS2_TC1) - Account Number exactly at its documented maximum length (24 bytes) is accepted

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 555](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555) · **Every field against ATL105:** [Result_MD_Folder/TC-018831.md](Result_MD_Folder/TC-018831.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018831.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-15 | Account Number is not at its documented maximum length | Test data defect | `5561053414691104` | [TD-TC-018831.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L14) → `Standard Message Data Segment → AccountNumber` | A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 555](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018831.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=0233E95557AB7E32, 9F36=AB8E, 9F37=5913BE6D, 95=8000008000` | [TD-TC-018831.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-018831.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018831.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561053414691104` | [TD-TC-018831.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27062014934888485210` | [TD-TC-018831.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-018831.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5561053414691104",
      "CardDiscretionaryBlockData": "27062014934888485210",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188311",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080233E95557AB7E329F2701809F3303E0F0C89F34035E03029F3501229F3602AB8E9F37045913BE6D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018831.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5561053414691104",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
      "CardDiscretionaryBlockData": "27062014934888485210",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188311",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080233E95557AB7E329F2701809F3303E0F0C89F34035E03029F3501229F3602AB8E9F37045913BE6D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-018179"></a>

### TC-018179 (BR17_TS1_TC4) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 3](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L3) · **Every field against ATL105:** [Result_MD_Folder/TC-018179.md](Result_MD_Folder/TC-018179.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018179.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018179.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018179.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=DF0DF82602C3CBBE, 9F36=BD9D, 9F37=2F00EBAD, 95=8000008000` | [TD-TC-018179.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018179.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564863103592596` | [TD-TC-018179.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30012011179918405310` | [TD-TC-018179.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564863103592596` | [TD-TC-018179.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3001` | [TD-TC-018179.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-018179.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-018179.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564863103592596 / 3001` | [TD-TC-018179.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L14), [TD-TC-018179.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564863103592596=3001. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018179.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5564863103592596",
      "CardDiscretionaryBlockData": "30012011179918405310",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181791",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601289C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DF0DF82602C3CBBE9F2701809F3303E0F0C89F34035E03029F3501229F3602BD9D9F37042F00EBAD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018179.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5564863103592596",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30012011179918405310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181791",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601289C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DF0DF82602C3CBBE9F2701809F3303E0F0C89F34035E03029F3501229F3602BD9D9F37042F00EBAD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018179.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5564863103592596",
      "CardDiscretionaryBlockData": "3001",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181791",
      "ApprovalNumber": "RHXM1Z",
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

<details open><summary>Test data - expected, step 2: TD-TC-018179.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5564863103592596",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3001",  // INFO: the wire message sends AccountNumber '=' this value: 5564863103592596=3001; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "181791",
      "ApprovalNumber": "RHXM1Z",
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

<a id="tc-018322"></a>

### TC-018322 (BR17_TS9_TC16) - Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `0078` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 138](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L138) · **Every field against ATL105:** [Result_MD_Folder/TC-018322.md](Result_MD_Folder/TC-018322.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-018322.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018322.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018322.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=C86B5E87305C559B, 9F36=950F, 9F37=628ECF53, 95=8000008000` | [TD-TC-018322.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018322.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json#L9), [TD-TC-018322.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569278349378459` | [TD-TC-018322.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30052016601628869610` | [TD-TC-018322.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569278349378459` | [TD-TC-018322.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3005` | [TD-TC-018322.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-018322.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-018322.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `183221`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569278349378459 / 3005` | [TD-TC-018322.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json#L14), [TD-TC-018322.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569278349378459=3005. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018322.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5569278349378459",
      "CardDiscretionaryBlockData": "30052016601628869610",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "183221",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C86B5E87305C559B9F2701809F3303E0F0C89F34035E03029F3501229F3602950F9F3704628ECF539F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018322.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5569278349378459",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30052016601628869610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "183221",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C86B5E87305C559B9F2701809F3303E0F0C89F34035E03029F3501229F3602950F9F3704628ECF539F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018322.step2.completion.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5569278349378459",
      "CardDiscretionaryBlockData": "3005",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "BM9C9G",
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

<details open><summary>Test data - expected, step 2: TD-TC-018322.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5569278349378459",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3005",  // INFO: the wire message sends AccountNumber '=' this value: 5569278349378459=3005; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('183221') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "BM9C9G",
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

<a id="tc-018336"></a>

### TC-018336 (BR17_TS9_TC30) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 152](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L152) · **Every field against ATL105:** [Result_MD_Folder/TC-018336.md](Result_MD_Folder/TC-018336.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-018336.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018336.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-018336.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018336.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=12925699F582C153, 9F36=A0B8, 9F37=D9C13FA8, 95=8000008000` | [TD-TC-018336.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `EIPA1VJE, F43X33AV, LCVY24T0` | [TD-TC-018336.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018336.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json#L9), [TD-TC-018336.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561908845440993` | [TD-TC-018336.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27112014203567388210` | [TD-TC-018336.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561908845440993` | [TD-TC-018336.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2711` | [TD-TC-018336.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-018336.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-018336.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5561908845440993 / 2711` | [TD-TC-018336.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json#L14), [TD-TC-018336.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5561908845440993=2711. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018336.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5561908845440993",
      "CardDiscretionaryBlockData": "27112014203567388210",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "183361",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260812925699F582C1539F2701809F3303E0F0C89F34035E03029F3501229F3602A0B89F3704D9C13FA89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018336.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5561908845440993",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27112014203567388210",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "183361",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260812925699F582C1539F2701809F3303E0F0C89F34035E03029F3501229F3602A0B89F3704D9C13FA89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018336.step2.completion.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5561908845440993",
      "CardDiscretionaryBlockData": "2711",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "183361",
      "ApprovalNumber": "N6HQ7S",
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

<details open><summary>Test data - expected, step 2: TD-TC-018336.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5561908845440993",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2711",  // INFO: the wire message sends AccountNumber '=' this value: 5561908845440993=2711; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "183361",
      "ApprovalNumber": "N6HQ7S",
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

<details><summary>Test data - actual, step 3: TD-TC-018336.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "EIPA1VJE",
      "SoftwareVersion": "F43X33AV",
      "FirmwareVersion": "LCVY24T0",
      "SequenceNumber": "183362",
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

<details open><summary>Test data - expected, step 3: TD-TC-018336.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "EIPA1VJE",
      "SoftwareVersion": "F43X33AV",
      "FirmwareVersion": "LCVY24T0",
      "SequenceNumber": "183362",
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

<a id="tc-018590"></a>

### TC-018590 (BR17_TS17_TC3) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7078` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 374](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L374) · **Every field against ATL105:** [Result_MD_Folder/TC-018590.md](Result_MD_Folder/TC-018590.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7078` | [TD-TC-018590.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '078' = see Appendix E. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 374](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L374) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018590.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=09E44AF21405CB0C, 9F36=73AD, 9F37=9F643EC4, 95=8000008000` | [TD-TC-018590.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `8HGAZTGQ, T4P0AUB0, PBRLH5ES` | [TD-TC-018590.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018590.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560995979497817` | [TD-TC-018590.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30112018171930223510` | [TD-TC-018590.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-018590.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-018590.step1.return.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "078"
      },
      "AccountNumber": "5560995979497817",
      "CardDiscretionaryBlockData": "30112018171930223510",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "185901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260809E44AF21405CB0C9F2701809F3303E0F0C89F34035E03029F3501229F360273AD9F37049F643EC49F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018590.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '078' = see Appendix E.
        "TransactionType": "7",
        "CardType": "078"
      },
      "AccountNumber": "5560995979497817",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30112018171930223510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "185901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260809E44AF21405CB0C9F2701809F3303E0F0C89F34035E03029F3501229F360273AD9F37049F643EC49F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018590.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "8HGAZTGQ",
      "SoftwareVersion": "T4P0AUB0",
      "FirmwareVersion": "PBRLH5ES",
      "SequenceNumber": "185902",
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

<details open><summary>Test data - expected, step 2: TD-TC-018590.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "8HGAZTGQ",
      "SoftwareVersion": "T4P0AUB0",
      "FirmwareVersion": "PBRLH5ES",
      "SequenceNumber": "185902",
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

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-018245](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-018245.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0431`; expected: `CardDiscretionaryBlockData` = `3104` - the expiry as YYMM (the original's MMYY `0431` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-018245](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-018245.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0078`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-018190](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-018190.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Leave out the CC bucket and send Grand Total 00000000
4. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-018423](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L232) and read the test name and objective, then open test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
5. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-018245](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-018245.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L9), [TD-TC-018245.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
6. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-018190](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-018190.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0078`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
7. **Positive boundary test: the value is not at the documented limit or is not a valid value** - open [TC-018831](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555) and read the test name and objective, then open [TD-TC-018831.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5561053414691104`; expected: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
8. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-018179](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-018179.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
9. **EMV chip data is generated, not captured from a card or simulator** - open [TC-018178](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L2) and read the test name and objective, then open [TD-TC-018178.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
10. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-018245](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-018245.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5567342158741041`; expected: Client to supply the value; recalculate the segment length when it is filled in.
11. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-018277](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L95) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `1031`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-018190](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response`: actual `step 2 expected_response` = `null`; expected: State the expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals Request device versions are generated placeholders** - open [TC-018190](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-018190.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json#L5) → `Totals Data Segment`: actual `G2F09JV4, 6RTI8DPY, 244VHX1O`; expected: Use the versions of the certified device that runs the test.
14. **Other points to confirm** - open [TC-018322](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L138) and read the test name and objective, then open TD-TC-018322.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
15. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-018336](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L152) and read the test name and objective, then open [TD-TC-018336.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json#L5) → `Totals Data Segment`: actual `CC  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
16. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-018590](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L374) and read the test name and objective, then open [TD-TC-018590.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
17. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-018830](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554) and read the test name and objective, then open test case record [test_cases.jsonl line 554](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554) → `spec_basis[1]`: actual `spec_basis[1]` = `p.363: "Account Number: ANS max 24"`; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**17 defects in 16 of the 16 test cases; 7 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 1 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 3 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 8 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 4 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 16 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 8 test case(s) (also in 27-11 (11 test cases)).
- Positive boundary test: the value is not at the documented limit or is not a valid value - 1 test case(s) (new in this run (0 test cases in 27-11)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (11); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (15); Expiry format for stored credentials (entry mode 10) not stated (2); Expected Response Code not stated for a step, or several codes accepted (3); Totals Request device versions are generated placeholders (5); Other points to confirm (2); Totals: Authorization Only (AO) bucket after the flow (1); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (2).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 59 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 127 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 32 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 1 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 553 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 427 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | 1 | - | - | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 34 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 144 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 553 | - | SEG-RULE-073, SEG-RULE-002 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 220 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 92 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 59 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-05 | Other points to confirm | 22 | - | - | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 8 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 8 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 36 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (831), 105 (92), 111 (832), 130 (145). Appendix I tables sent in Segment 111: 003 (10), 004 (1), 005 (832), 006 (8), 007 (7), 012 (8), 014 (8), 018 (8), 028 (3), 029 (3), 030 (237), 031 (832), 032 (91), 040 (6), 041 (8), 042 (8), 049 (91), 055 (8), 060 (8), 082 (8).

4 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049

Also new or updated, but about other card brands or networks only (not checked for a InComm Stored Value run): CODE-RULE-063, ELEM-B-RULE-140, VARINFO-RULE-195, VARINFO-RULE-197, ADDINFO-RULE-046, ADDINFO-RULE-051, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `incomm_stored_value:main:20261130-165656-7924e3` - 24 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:39: NEEDS_SME 8 · CONFIRMED 7 · REJECTED 7 · COMPLIANT 1 · NEW_DEFECT 1. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `4ed6ad91` | **NEEDS_SME** | TC-018182 | NONE | Segment 111 -> Table 082 | `3391; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A1: Opened TD-TC-018182.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 2 | `bb9c987e` | **COMPLIANT** | TC-018276 | NONE | Segment 111 -> Table 032 | `08001C` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A2: Opened TD-TC-018276.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 3 | `5ba5ccec` | **NEEDS_SME** | TC-018276 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A3: Opened TD-TC-018276.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 4 | `c713de77` | **NEEDS_SME** | TC-018276 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A4: Opened TD-TC-018276.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 5 | `d38551ed` | **CONFIRMED** | TC-018245 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0431 (step 1 keyed MMYY 0431; Table 005=011)` | 3104 (expiry as YYMM in the follow-on) | - | medium | Worklist main C1: Opened TD-TC-018245.step1.purchase.json and TD-TC-018245.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0431) and repeats 0431, which read in the storage format YYMM is month 31 - not a valid month. The stored value card tr | copilot |
| 6 | `2be3fec3` | **REJECTED** | TC-018178 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0078 (card type 078)` | An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-018178.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a InComm Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framewor | copilot |
| 7 | `4540f221` | **CONFIRMED** | TC-018190 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `CC count 00001, amount 00000000, grand total 00000000` | bucket not sent, grand total 00000000 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, gra | copilot |
| 8 | `ddb80ac1` | **REJECTED** | TC-018423 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) ->` | Keep the negative test: Mail/Phone Reversal is not a supported stored value card (SVC) transaction | - | high | Worklist main C4: Opened TD-TC-018423.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of InComm Stored Value: the stored value card (SVC) list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded | copilot |
| 9 | `83282add` | **REJECTED** | TC-018177 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0078 (card type 078)` | An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit | - | high | Worklist main C5: Opened TD-TC-018177.json. The validator expects card type 020 (Credit) on every request, but this is a InComm Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positiv | copilot |
| 10 | `e2b3ad0c` | **CONFIRMED** | TC-018831 | D-15 (X_BOUNDARY_NOT_AT_LIMIT) | Segment 100 -> AccountNumber | `5561053414691104 (16 characters)` | A valid value of exactly 24 characters | - | high | Worklist main C6: Opened TD-TC-018831.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. | copilot |
| 11 | `e955527c` | **REJECTED** | TC-018179 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C7: Opened TD-TC-018179.step1.purchase.json, TD-TC-018179.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 12 | `6ce98dc3` | **NEEDS_SME** | TC-018190 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `? (FLAG)` | An operation-specific Response Code oracle | - | medium | Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-018190.step1.purchase.json, TD-T | copilot |
| 13 | `e1c5d478` | **NEEDS_SME** | TC-018276 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0131` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C9: Opened TD-TC-018276.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 14 | `f99cbe45` | **NEEDS_SME** | TC-018322 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C10: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-018322.step1.auth-only.json, TD-TC-018322.step2.complet | copilot |
| 15 | `e330a8de` | **NEEDS_SME** | TC-018336 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `CC  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C11: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-018336.step1.au | copilot |
| 16 | `e7977792` | **NEEDS_SME** | TC-018590 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C12: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-018590.step1.return.json, TD-TC-018590.step2.totals.json. | copilot |
| 17 | `c19493a4` | **CONFIRMED** | TC-018177 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5564258098230916` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-018177.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 18 | `a4adba8c` | **CONFIRMED** | TC-018178 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5565761605152274` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-018178.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 19 | `cf15dc30` | **CONFIRMED** | TC-018245 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0431 (step 1 keyed MMYY 0431; Table 005=011)` | 3104 (expiry as YYMM in the follow-on) | - | medium | Worklist main E3: Opened TD-TC-018245.step1.purchase.json and TD-TC-018245.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0431) and repeats 0431, which read in the storage format YYMM is month 31 - not a valid month. The stored value card tr | copilot |
| 20 | `3d964eb4` | **CONFIRMED** | TC-018831 | D-15 (X_BOUNDARY_NOT_AT_LIMIT) | Segment 100 -> AccountNumber | `5561053414691104 (16 characters)` | A valid value of exactly 24 characters | - | high | Worklist main E4: Opened TD-TC-018831.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. | copilot |
| 21 | `a1c1563e` | **REJECTED** | TC-018277 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a InComm Stored Value card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-018277.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 22 | `394fc85e` | **REJECTED** | TC-018276 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a InComm Stored Value card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-018276.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 23 | `62417e3b` | **REJECTED** | TC-018337 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'AO'` | 'AO' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P9 (FIELD_105_13, not in the worklist): opened TD-TC-018337.step1.auth-only.json, TD-TC-018337.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The valida | copilot |
| 24 | `22d8e5ce` | **NEW_DEFECT** | TC-018190 | NEW | Step 3 Segment 105 -> CardLabel | `'CC  '` | 'SV2 ' for the InComm Stored Value transactions of this flow | - | high | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-018190.step1.purchase.json, TD-TC-018190.step2.reversal.json, TD-TC-018190.step3.totals.json. The fina | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 1]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 2]: "Table 032 sub-table 11 → Reserved"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 3]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 4]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ATL105 2026-3, PDF p.129** [result 5]: "followed by the 4-digit expiration date (Storage format:  YYMM)"
- **compendium p.275** [result 6]: "078 Phone Stored value"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 7]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.126** [result 8]: "The following point-of-sale transactions are supported for SVC processing:"
- **compendium p.275** [result 9]: "078 Phone Stored value"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 13]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 15]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 16]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.129** [result 19]: "followed by the 4-digit expiration date (Storage format:  YYMM)"
- **ATL105 2026-3, PDF p.142** [result 21]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.142** [result 22]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 23]: "AO Authorization only"
- **ATL105 2026-3, PDF p.69** [result 24]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,920 files with their SHA-256; 1,920 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl) | `27ec189c51ba2399…` | yes |
| [test_data/TD-TC-018245.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json) | `fd0daa5b9e6de43e…` | yes |
| [test_data/TD-TC-018245.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json) | `10456a79706ba519…` | yes |
| [test_data/TD-TC-018261.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step1.purchase.json) | `a80a71ab466809ee…` | yes |
| [test_data/TD-TC-018261.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018261.step2.reversal.json) | `5152e58fca0eec75…` | yes |
| [test_data/TD-TC-018178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step1.purchase.json) | `93547ddba38d10af…` | yes |
| [test_data/TD-TC-018178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018178.step2.reversal.json) | `ec18fdc456d773ca…` | yes |
| [test_data/TD-TC-018277.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json) | `37551bc604dcd7c0…` | yes |
| [test_data/TD-TC-018277.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018277.step2.reversal.json) | `7403e71f20cfeb4a…` | yes |
| [test_data/TD-TC-018830.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json) | `de16e4cadc3d5825…` | yes |
| [test_data/TD-TC-018190.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json) | `874088bd176f99e2…` | yes |
| [test_data/TD-TC-018190.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json) | `3ab0f80451d9c50c…` | yes |
| [test_data/TD-TC-018190.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json) | `a69daad2b6e4156e…` | yes |
| [test_data/TD-TC-018207.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step1.purchase.json) | `5e3c341e15913609…` | yes |
| [test_data/TD-TC-018207.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step2.reversal.json) | `2b726888c41dc67e…` | yes |
| [test_data/TD-TC-018207.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018207.step3.totals.json) | `cd3622b250d13f12…` | yes |
| [test_data/TD-TC-018423.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018423.json) | `44fb0b267641c89e…` | yes |
| [test_data/TD-TC-018177.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018177.json) | `3d32352fd2a12bee…` | yes |
| [test_data/TD-TC-018276.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018276.json) | `e71556355c55279b…` | yes |
| [test_data/TD-TC-018337.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step1.auth-only.json) | `a3804992995adf7e…` | yes |
| [test_data/TD-TC-018337.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json) | `2f1ed6b2f0e566e4…` | yes |
| [test_data/TD-TC-018831.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json) | `bdc0db2c7a15830e…` | yes |
| [test_data/TD-TC-018179.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json) | `2e11a8ad00c4077e…` | yes |
| [test_data/TD-TC-018179.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json) | `343e0cce625677cf…` | yes |
| [test_data/TD-TC-018322.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step1.auth-only.json) | `ef3616af887577dc…` | yes |
| [test_data/TD-TC-018322.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018322.step2.completion.json) | `b8aca05f22eb2f7b…` | yes |
| [test_data/TD-TC-018336.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step1.auth-only.json) | `e419b4fc2d48c8b4…` | yes |
| [test_data/TD-TC-018336.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step2.completion.json) | `dfaf40b855d572c5…` | yes |
| [test_data/TD-TC-018336.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018336.step3.totals.json) | `e89c67f2fe9d9f45…` | yes |
| [test_data/TD-TC-018590.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step1.return.json) | `3499659d8fe2630c…` | yes |
| [test_data/TD-TC-018590.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018590.step2.totals.json) | `98ec47f7f320768c…` | yes |

The other 894 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-018245.md](Result_MD_Folder/TC-018245.md) | BR17_TS5_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018261.md](Result_MD_Folder/TC-018261.md) | BR17_TS6_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018178.md](Result_MD_Folder/TC-018178.md) | BR17_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018277.md](Result_MD_Folder/TC-018277.md) | BR17_TS7_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018830.md](Result_MD_Folder/TC-018830.md) | BR17_TS26_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018190.md](Result_MD_Folder/TC-018190.md) | BR17_TS1_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018207.md](Result_MD_Folder/TC-018207.md) | BR17_TS2_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018423.md](Result_MD_Folder/TC-018423.md) | BR17_TS11_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018177.md](Result_MD_Folder/TC-018177.md) | BR17_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018276.md](Result_MD_Folder/TC-018276.md) | BR17_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018337.md](Result_MD_Folder/TC-018337.md) | BR17_TS9_TC31: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018831.md](Result_MD_Folder/TC-018831.md) | BR17_TS2_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018179.md](Result_MD_Folder/TC-018179.md) | BR17_TS1_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018322.md](Result_MD_Folder/TC-018322.md) | BR17_TS9_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018336.md](Result_MD_Folder/TC-018336.md) | BR17_TS9_TC30: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018590.md](Result_MD_Folder/TC-018590.md) | BR17_TS17_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-018245-Manual-Validation.md](Manual%20Validation/TC-018245-Manual-Validation.md) | BR17_TS5_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-018261-Manual-Validation.md](Manual%20Validation/TC-018261-Manual-Validation.md) | BR17_TS6_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-018178-Manual-Validation.md](Manual%20Validation/TC-018178-Manual-Validation.md) | BR17_TS1_TC3: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-018277-Manual-Validation.md](Manual%20Validation/TC-018277-Manual-Validation.md) | BR17_TS7_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-018830-Manual-Validation.md](Manual%20Validation/TC-018830-Manual-Validation.md) | BR17_TS26_TC1: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\incomm_stored_value --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\incomm_stored_value" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 555 test cases of the run; this sheet covers the test cases above.

