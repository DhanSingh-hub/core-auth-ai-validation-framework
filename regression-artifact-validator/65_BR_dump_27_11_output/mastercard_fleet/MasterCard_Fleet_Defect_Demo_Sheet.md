# MasterCard Fleet run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [MasterCard_Fleet_Defect_Sheet_Easy_Read.md](MasterCard_Fleet_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `mastercard_fleet` (main run, 559 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [mastercard_fleet](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-fa81c8f742` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-013508](#tc-013508), [TC-013542](#tc-013542), [TC-013361](#tc-013361), [TC-013881](#tc-013881), [TC-013882](#tc-013882), [TC-013902](#tc-013902), [TC-013903](#tc-013903), [TC-013643](#tc-013643), [TC-013659](#tc-013659), [TC-013460](#tc-013460), [TC-013349](#tc-013349), [TC-013377](#tc-013377), [TC-013461](#tc-013461), [TC-013595](#tc-013595), [TC-013890](#tc-013890), [TC-013378](#tc-013378), [TC-013745](#tc-013745) |
| AI result | FAIL 17 |
| Readiness | 7 `needs_client_input`, 6 `requires_review`, 3 `pending_sme`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (559 test cases, 851 test data files: FAIL 555 · BLOCKED 3 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `mastercard_fleet:main:20261130-170734-afc341`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | no D-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | 3 test case(s) still have C-02 | **Still open** |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 27-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 27-11 (839 TCs) | this run (559 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 16 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 141 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 414 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 2 | fewer |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | Test data defect | 0 | 1 | **new** |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 45 | **new** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 3 | **new** |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | Test case issue to correct | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 115 | fewer |
| Q-01 | Quote not found in ATL105 or missing (generator note or other text cited as ATL105) | Citation issue | 0 | 2 | **new** |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 6 | more |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 55 | more |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 557 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 176 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 40 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 58 | fewer |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 27 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 47 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 8 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 32 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: **Q-01**, **C-02**, **D-16**, **C-03**, **D-15**. Gone: none.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 125 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 118 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 7 |

## Defects in this sheet

**In the run** = test cases of the whole run (559) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 45 | 2 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 141 | 8 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Card read from the chip or stripe, but the card data is only an MMYY expiry](#d3) | 2 | 2 | Test data defect | D-13 (also in 27-11 (4 test cases)) | High |
| [4. Totals Request does not match the transactions of the flow](#d4) | 16 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [5. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d5) | 3 | 2 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [6. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d6) | 557 | 16 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [7. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d7) | 414 | 9 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [8. Positive boundary test: the value is not at the documented limit or is not a valid value](#d8) | 1 | 1 | Test data defect | D-15 (new in this run (0 test cases in 27-11)) | High |
| [9. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d9) | 27 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [10. EMV chip data is generated, not captured from a card or simulator](#d10) | 176 | 10 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [11. Expiry format for stored credentials (entry mode 10) not stated](#d11) | 47 | 2 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [12. Other points to confirm](#d12) | 32 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [13. Totals Request device versions are generated placeholders](#d13) | 40 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [14. Totals: Authorization Only (AO) bucket after the flow](#d14) | 8 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [15. Expected Response Code not stated for a step, or several codes accepted](#d15) | 115 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [16. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d16) | 58 | 1 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [17. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d17) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [18. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d18) | 55 | 7 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (45 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 45 test cases of the run with this defect (click to expand)</summary>

[TC-013508](#tc-013508), [TC-013509](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L150), [TC-013510](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L151), [TC-013511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L152), [TC-013516](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L156), [TC-013517](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L157), [TC-013518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L158), [TC-013519](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L159), [TC-013520](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L160), [TC-013521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L161), [TC-013522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L162), [TC-013523](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L163), [TC-013542](#tc-013542), [TC-013543](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L179), [TC-013544](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L180), [TC-013545](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L181), [TC-013550](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L185), [TC-013551](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L186), [TC-013552](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L187), [TC-013553](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L188), [TC-013554](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L189), [TC-013555](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L190), [TC-013556](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L191), [TC-013557](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L192), [TC-013565](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L199), [TC-013577](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L208), [TC-013578](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L209), [TC-013579](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L210), [TC-013580](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L211), [TC-013583](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L214), [TC-013584](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L215), [TC-013585](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L216), [TC-013586](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L217), [TC-013587](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L218), [TC-013588](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L219), [TC-013589](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L220), [TC-013590](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L221), [TC-013697](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L323), [TC-013698](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L324), [TC-013710](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L336), [TC-013711](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L337), [TC-013723](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L349), [TC-013724](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L350), [TC-013791](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L416), [TC-013794](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L419)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013508](#tc-013508) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-013508.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json), [TD-TC-013508.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json) |
| [TC-013542](#tc-013542) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L178)) | `pending_sme` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-013542.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step1.purchase.json), [TD-TC-013542.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013508 | 2 | [TD-TC-013508.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0927` | Card Discretionary Block Data is not valid |
| TC-013542 | 2 | [TD-TC-013542.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0130` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `2709` - the expiry as YYMM (the original's MMYY `0927` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0927' (September 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2709'; the file repeats '0927', which read as YYMM is month '27' - not a valid month.
- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0130' (January 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3001'; the file repeats '0130', which read as YYMM is month '30' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-013508](#tc-013508), step 2, `TD-TC-013508.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0927",
// expected
"CardDiscretionaryBlockData": "2709",  // INFO: the wire message sends AccountNumber '=' this value: 5560862111816587=0927; D-16: expiry as YYMM - the original's MMYY 0927 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (141 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 141 test cases of the run with this defect (click to expand)</summary>

[TC-013361](#tc-013361), [TC-013362](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L14), [TC-013363](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L15), [TC-013364](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L16), [TC-013371](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L23), [TC-013372](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L24), [TC-013398](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L50), [TC-013399](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L51), [TC-013400](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L52), [TC-013401](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L53), [TC-013409](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L61), [TC-013410](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L62), [TC-013435](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L84), [TC-013436](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L85), [TC-013437](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L86), [TC-013438](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L87), [TC-013445](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L93), [TC-013446](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L94), [TC-013459](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L107), [TC-013460](#tc-013460), [TC-013462](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L110), [TC-013475](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L120), [TC-013476](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L121), [TC-013477](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L122), [TC-013478](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L123), [TC-013485](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L129), [TC-013486](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L130), [TC-013508](#tc-013508), [TC-013509](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L150), [TC-013510](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L151), [TC-013511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L152), [TC-013518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L158), [TC-013519](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L159), [TC-013542](#tc-013542), [TC-013543](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L179), [TC-013544](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L180), [TC-013545](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L181), [TC-013552](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L187), [TC-013553](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L188), [TC-013577](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L208), [TC-013578](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L209), [TC-013579](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L210), [TC-013580](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L211), [TC-013585](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L216), [TC-013586](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L217), [TC-013610](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L237), [TC-013611](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L238), [TC-013612](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L239), [TC-013613](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L240), [TC-013620](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L246), [TC-013621](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L247), [TC-013634](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L260), [TC-013635](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L261), [TC-013646](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L272), [TC-013647](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L273), [TC-013650](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L276), [TC-013651](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L277), [TC-013662](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L288), [TC-013663](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L289), [TC-013668](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L294), [TC-013669](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L295), [TC-013677](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L303), [TC-013678](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L304), [TC-013681](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L307), [TC-013682](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L308), [TC-013690](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L316), [TC-013691](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L317), [TC-013694](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L320), [TC-013695](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L321), [TC-013703](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L329), [TC-013704](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L330), [TC-013707](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L333), [TC-013708](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L334), [TC-013716](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L342), [TC-013717](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L343), [TC-013720](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L346), [TC-013721](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L347), [TC-013729](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L355), [TC-013730](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L356), [TC-013733](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L359), [TC-013734](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L360), [TC-013742](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L368), [TC-013743](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L369), [TC-013747](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L373), [TC-013751](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L377), [TC-013754](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L380), [TC-013757](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L383), [TC-013760](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L386), [TC-013763](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L389), [TC-013766](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L392), [TC-013769](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L395), [TC-013778](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L404), [TC-013779](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L405), [TC-013781](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L407), [TC-013782](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L408), [TC-013785](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L410), [TC-013786](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L411), [TC-013788](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L413), [TC-013789](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L414), [TC-013791](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L416), [TC-013792](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L417), [TC-013794](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L419), [TC-013795](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L420), [TC-013797](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L422), [TC-013798](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L423), [TC-013801](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L426), [TC-013804](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L429), [TC-013807](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L432), [TC-013810](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L435), [TC-013813](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L438), [TC-013816](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L441), [TC-013819](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L444), [TC-013828](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L453), [TC-013830](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L455), [TC-013833](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L457), [TC-013835](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L459), [TC-013837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L461), [TC-013845](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L469), [TC-013853](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L477), [TC-013861](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L485), [TC-013867](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L491), [TC-013873](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L497), [TC-013876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L500), [TC-013877](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L501), [TC-013878](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L502), [TC-013879](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L503), [TC-013880](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L504), [TC-013881](#tc-013881), [TC-013882](#tc-013882), [TC-013883](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L507), [TC-013884](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L508), [TC-013886](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L509), [TC-013889](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L510), [TC-013896](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L515), [TC-013897](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L516), [TC-013899](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L518), [TC-013900](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L519), [TC-013901](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L520), [TC-013902](#tc-013902), [TC-013903](#tc-013903), [TC-013904](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L523)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013508](#tc-013508) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-013508.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json), [TD-TC-013508.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json) |
| [TC-013542](#tc-013542) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L178)) | `pending_sme` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-013542.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step1.purchase.json), [TD-TC-013542.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json) |
| [TC-013361](#tc-013361) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L13)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-013361.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json), [TD-TC-013361.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json) |
| [TC-013881](#tc-013881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505)) | `pending_sme` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.590 requires it | [TD-TC-013881.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json) |
| [TC-013882](#tc-013882) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506)) | `ready` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-013882.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json) |
| [TC-013902](#tc-013902) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined | Required field Variable Information Indicator sent empty | [TD-TC-013902.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json) |
| [TC-013903](#tc-013903) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-013903.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json) |
| [TC-013460](#tc-013460) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) -> declined | [TD-TC-013460.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013508 | 1 | [TD-TC-013508.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013508 | 2 | [TD-TC-013508.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8080` | Prompt Code is not valid |
| TC-013542 | 1 | [TD-TC-013542.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013542 | 2 | [TD-TC-013542.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8080` | Prompt Code is not valid |
| TC-013361 | 1 | [TD-TC-013361.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013361 | 2 | [TD-TC-013361.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8080` | Prompt Code is not valid |
| TC-013881 | 1 | [TD-TC-013881.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013881 | 1 | [TD-TC-013881.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-013881 | 1 | [TD-TC-013881.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-013882 | 1 | [TD-TC-013882.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L10) → `Standard Message Data Segment → PromptCode` | `3080` | Prompt Code is not valid |
| TC-013882 | 1 | [TD-TC-013882.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L58) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-013902 | 1 | [TD-TC-013902.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013903 | 1 | [TD-TC-013903.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L10) → `Standard Message Data Segment → PromptCode` | `7080` | Prompt Code is not valid |
| TC-013460 | 1 | [TD-TC-013460.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json#L10) → `Standard Message Data Segment → PromptCode` | `C080` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '080' = see Appendix E.
- Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.
- Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E.
- 021
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '080' = see Appendix E.
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '080' = see Appendix E.

### Why this is a defect

- '0080' has Card Type '080', not 020 (Credit).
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
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." ([ATL105 text line 30379](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30379))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)" ([ATL105 text line 29411](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29411))
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))

**Test data excerpt - [TC-013508](#tc-013508), step 1, `TD-TC-013508.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
```

<a id="d3"></a>

## Defect 3: Card read from the chip or stripe, but the card data is only an MMYY expiry

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (2 in the run) · **Defect id:** D-13 (also in 27-11 (4 test cases))

<details><summary>All 2 test cases of the run with this defect (click to expand)</summary>

[TC-013902](#tc-013902), [TC-013903](#tc-013903)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013902](#tc-013902) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined | Required field Variable Information Indicator sent empty | [TD-TC-013902.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json) |
| [TC-013903](#tc-013903) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-013903.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013902 | 1 | [TD-TC-013902.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0728` | Card Discretionary Block Data is not valid |
| TC-013903 | 1 | [TD-TC-013903.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0832` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.

### Why this is a defect

- '0728' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.

**BA explanation:** "Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself."

### Acceptance criteria

- A read card sends its Track 2 (equivalent) data after the '=' in Card Discretionary Block Data, or the test uses a keyed entry mode when only the expiry is known.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ([ATL105 text line 21710](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21710))

**Test data excerpt - [TC-013902](#tc-013902), step 1, `TD-TC-013902.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// actual - line 15
"CardDiscretionaryBlockData": "0728",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2807 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2807 (YYMM), service code, discretionary data - from the client's test card
```

<a id="d4"></a>

## Defect 4: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (16 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 16 test cases of the run with this defect (click to expand)</summary>

[TC-013643](#tc-013643), [TC-013644](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L270), [TC-013659](#tc-013659), [TC-013660](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L286), [TC-013675](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L301), [TC-013676](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L302), [TC-013688](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L314), [TC-013689](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L315), [TC-013701](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L327), [TC-013702](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L328), [TC-013714](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L340), [TC-013715](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L341), [TC-013727](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L353), [TC-013728](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L354), [TC-013740](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L366), [TC-013741](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L367)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013643](#tc-013643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013643.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json), [TD-TC-013643.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json), [TD-TC-013643.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) |
| [TC-013659](#tc-013659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013659.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json), [TD-TC-013659.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json), [TD-TC-013659.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013643 | 3 | [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-013659 | 3 | [TD-TC-013659.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-013643](#tc-013643), step 3, `TD-TC-013643.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d5"></a>

## Defect 5: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 2 shown (3 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11))

<details><summary>All 3 test cases of the run with this defect (click to expand)</summary>

[TC-013460](#tc-013460), [TC-013876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L500), [TC-013881](#tc-013881)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013881](#tc-013881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505)) | `pending_sme` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.590 requires it | [TD-TC-013881.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json) |
| [TC-013460](#tc-013460) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) -> declined | [TD-TC-013460.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013881 | - | test case record [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) → `test_objective` | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.590 requires it`; expected Response Code `1`; `spec_basis[0]` = p.590: "Installment payment indicator must be submitted in Data Segment 111, Table ID 013 (Special Payments Indicator Information) with valid value "I" (Installment payment)." | The rule this negative test claims to break is not in ATL105 |
| TC-013460 | - | test case record [test_cases.jsonl line 108](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

### Expected behavior

- Remove the test or rewrite it around a rule ATL105 states.
- Remove or rewrite the test around a rule ATL105 states.

### Why this is a defect

- PDF p.590 (printed Appendix I-41) does not mention Enhanced Fleet Request at all. The test case's own citation for p.590 (spec_basis, ATL105) reads "Installment payment indicator must be submitted in Data Segment 111, Table ID 013 (Special Payments Indicator Information) with valid value "I" (Installment payment)." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.
- ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.

**BA explanation:** "A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else."

### Acceptance criteria

- Cite the ATL105 rule the test breaks, word for word on the cited page - or remove the test.
- A 'field sent where the spec forbids it' test names the rule that forbids the field; a 'segment omitted' test uses a scenario where ATL105 requires the segment.
- A regression check fails negative tests whose premise is contradicted by Section 11.1 / 12.x.

**Specification reference (ATL105, word for word):**

- Section 11.1 Financial Transactions (Data Section No. 3), PDF p.168 (printed 11-5): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." ([ATL105 text line 8009](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L8009))
- Section 10.1.2 Supported Transaction Types, PDF p.83 (printed 10-4): "The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal" ([ATL105 text line 4095](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4095))

**Test data excerpt - [TC-013881](#tc-013881), step 1, `TD-TC-013881.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d6"></a>

## Defect 6: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 16 shown (557 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 557 test cases of the run with this defect (click to expand)</summary>

[TC-013349](#tc-013349), [TC-013350](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L2), [TC-013351](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L3), [TC-013352](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L4), [TC-013353](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L5), [TC-013354](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L6), [TC-013355](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L7), [TC-013356](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L8), [TC-013357](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L9), [TC-013358](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L10), [TC-013359](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L11), [TC-013360](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L12), [TC-013361](#tc-013361), [TC-013362](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L14), [TC-013363](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L15), [TC-013364](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L16), [TC-013365](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L17), [TC-013366](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L18), [TC-013367](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L19), [TC-013368](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L20), [TC-013369](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L21), [TC-013370](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L22), [TC-013371](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L23), [TC-013372](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L24), [TC-013373](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L25), [TC-013374](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L26), [TC-013375](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L27), [TC-013376](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L28), [TC-013377](#tc-013377), [TC-013378](#tc-013378), [TC-013379](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L31), [TC-013380](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L32), [TC-013381](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L33), [TC-013382](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L34), [TC-013383](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L35), [TC-013384](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L36), [TC-013385](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L37), [TC-013386](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L38), [TC-013387](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L39), [TC-013388](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L40), [TC-013389](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L41), [TC-013390](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L42), [TC-013391](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L43), [TC-013392](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L44), [TC-013393](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L45), [TC-013394](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L46), [TC-013395](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L47), [TC-013396](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L48), [TC-013397](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L49), [TC-013398](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L50), [TC-013399](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L51), [TC-013400](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L52), [TC-013401](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L53), [TC-013402](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L54), [TC-013403](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L55), [TC-013404](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L56), [TC-013405](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L57), [TC-013406](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L58), [TC-013407](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L59), [TC-013408](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L60), [TC-013409](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L61), [TC-013410](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L62), [TC-013411](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L63), [TC-013412](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L64), [TC-013413](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L65), [TC-013414](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L66), [TC-013415](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L67), [TC-013416](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L68), [TC-013417](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L69), [TC-013418](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L70), [TC-013419](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L71), [TC-013420](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L72), [TC-013421](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L73), [TC-013422](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L74), [TC-013423](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L75), [TC-013424](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L76), [TC-013425](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L77), [TC-013426](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L78), [TC-013427](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L79), [TC-013429](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L80), [TC-013430](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L81), [TC-013431](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L82), [TC-013432](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L83), [TC-013435](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L84), [TC-013436](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L85), [TC-013437](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L86), [TC-013438](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L87), [TC-013439](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L88), [TC-013441](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L89), [TC-013442](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L90), [TC-013443](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L91), [TC-013444](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L92), [TC-013445](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L93), [TC-013446](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L94), [TC-013447](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L95), [TC-013448](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L96), [TC-013449](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L97), [TC-013450](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L98), [TC-013451](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L99), [TC-013452](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L100), [TC-013453](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L101), [TC-013454](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L102), [TC-013455](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L103), [TC-013456](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L104), [TC-013457](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L105), [TC-013458](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L106), [TC-013459](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L107), [TC-013460](#tc-013460), [TC-013461](#tc-013461), [TC-013462](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L110), [TC-013463](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L111), [TC-013464](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L112), [TC-013465](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L113), [TC-013466](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L114), [TC-013467](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L115), [TC-013469](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L116), [TC-013470](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L117), [TC-013471](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L118), [TC-013472](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L119), [TC-013475](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L120), [TC-013476](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L121), [TC-013477](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L122), [TC-013478](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L123), [TC-013479](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L124), [TC-013481](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L125), [TC-013482](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L126), [TC-013483](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L127), [TC-013484](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L128), [TC-013485](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L129), [TC-013486](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L130), [TC-013487](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L131), [TC-013488](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L132), [TC-013489](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L133), [TC-013490](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L134), [TC-013491](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L135), [TC-013492](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L136), [TC-013493](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L137), [TC-013494](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L138), [TC-013495](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L139), [TC-013496](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L140), [TC-013497](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L141), [TC-013498](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L142), [TC-013499](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L143), [TC-013500](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L144), [TC-013502](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L145), [TC-013503](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L146), [TC-013504](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L147), [TC-013505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L148), [TC-013508](#tc-013508), [TC-013509](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L150), [TC-013510](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L151), [TC-013511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L152), [TC-013512](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L153), [TC-013514](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L154), [TC-013515](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L155), [TC-013516](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L156), [TC-013517](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L157), [TC-013518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L158), [TC-013519](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L159), [TC-013520](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L160), [TC-013521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L161), [TC-013522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L162), [TC-013523](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L163), [TC-013524](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L164), [TC-013525](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L165), [TC-013526](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L166), [TC-013527](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L167), [TC-013528](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L168), [TC-013529](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L169), [TC-013531](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L170), [TC-013532](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L171), [TC-013533](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L172), [TC-013534](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L173), [TC-013536](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L174), [TC-013537](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L175), [TC-013538](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L176), [TC-013539](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L177), [TC-013542](#tc-013542), [TC-013543](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L179), [TC-013544](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L180), [TC-013545](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L181), [TC-013546](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L182), [TC-013548](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L183), [TC-013549](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L184), [TC-013550](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L185), [TC-013551](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L186), [TC-013552](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L187), [TC-013553](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L188), [TC-013554](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L189), [TC-013555](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L190), [TC-013556](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L191), [TC-013557](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L192), [TC-013558](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L193), [TC-013559](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L194), [TC-013560](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L195), [TC-013561](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L196), [TC-013562](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L197), [TC-013563](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L198), [TC-013565](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L199), [TC-013566](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L200), [TC-013567](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L201), [TC-013568](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L202), [TC-013569](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L203), [TC-013571](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L204), [TC-013572](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L205), [TC-013573](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L206), [TC-013574](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L207), [TC-013577](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L208), [TC-013578](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L209), [TC-013579](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L210), [TC-013580](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L211), [TC-013581](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L212), [TC-013582](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L213), [TC-013583](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L214), [TC-013584](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L215), [TC-013585](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L216), [TC-013586](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L217), [TC-013587](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L218), [TC-013588](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L219), [TC-013589](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L220), [TC-013590](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L221), [TC-013591](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L222), [TC-013592](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L223), [TC-013593](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L224), [TC-013595](#tc-013595), [TC-013596](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L226), [TC-013597](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L227), [TC-013598](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L228), [TC-013599](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L229), [TC-013600](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L230), [TC-013601](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L231), [TC-013602](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L232), [TC-013604](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L233), [TC-013605](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L234), [TC-013606](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L235), [TC-013607](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L236), [TC-013610](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L237), [TC-013611](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L238), [TC-013612](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L239), [TC-013613](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L240), [TC-013614](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L241), [TC-013616](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L242), [TC-013617](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L243), [TC-013618](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L244), [TC-013619](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L245), [TC-013620](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L246), [TC-013621](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L247), [TC-013622](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L248), [TC-013623](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L249), [TC-013624](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L250) and 307 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013508](#tc-013508) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-013508.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json), [TD-TC-013508.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json) |
| [TC-013542](#tc-013542) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L178)) | `pending_sme` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-013542.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step1.purchase.json), [TD-TC-013542.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json) |
| [TC-013361](#tc-013361) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L13)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-013361.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json), [TD-TC-013361.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json) |
| [TC-013881](#tc-013881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505)) | `pending_sme` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.590 requires it | [TD-TC-013881.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json) |
| [TC-013902](#tc-013902) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined | Required field Variable Information Indicator sent empty | [TD-TC-013902.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json) |
| [TC-013903](#tc-013903) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-013903.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json) |
| [TC-013643](#tc-013643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013643.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json), [TD-TC-013643.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json), [TD-TC-013643.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) |
| [TC-013659](#tc-013659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013659.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json), [TD-TC-013659.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json), [TD-TC-013659.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) |
| [TC-013460](#tc-013460) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) -> declined | [TD-TC-013460.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json) |
| [TC-013349](#tc-013349) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-013349.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json) |
| [TC-013377](#tc-013377) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L29)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-013377.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json), [TD-TC-013377.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json) |
| [TC-013461](#tc-013461) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-013461.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json) |
| + 4 more: [TC-013595](#tc-013595), [TC-013890](#tc-013890), [TC-013378](#tc-013378), [TC-013745](#tc-013745) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013508 | - | [TD-TC-013508.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json#L9), [TD-TC-013508.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013542 | - | [TD-TC-013542.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step1.purchase.json#L9), [TD-TC-013542.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013361 | - | [TD-TC-013361.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json#L9), [TD-TC-013361.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013881 | - | [TD-TC-013881.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013902 | - | [TD-TC-013902.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013903 | - | [TD-TC-013903.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013643 | - | [TD-TC-013643.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json#L9), [TD-TC-013643.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013659 | - | [TD-TC-013659.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L9), [TD-TC-013659.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013460 | - | [TD-TC-013460.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013349 | - | [TD-TC-013349.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013377 | - | [TD-TC-013377.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013461 | - | [TD-TC-013461.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013595 | - | [TD-TC-013595.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013890 | - | [TD-TC-013890.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `VZ15598162001` | The Terminal Identifier is a placeholder |
| TC-013378 | - | [TD-TC-013378.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013745 | - | [TD-TC-013745.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-013508](#tc-013508), step 1, `TD-TC-013508.step1.purchase.json` (selected fields, actual then expected):**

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

**Priority:** High · **Kind:** Test data defect · **Test cases:** 9 shown (414 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 414 test cases of the run with this defect (click to expand)</summary>

[TC-013349](#tc-013349), [TC-013350](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L2), [TC-013351](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L3), [TC-013352](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L4), [TC-013353](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L5), [TC-013354](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L6), [TC-013355](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L7), [TC-013356](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L8), [TC-013357](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L9), [TC-013358](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L10), [TC-013359](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L11), [TC-013360](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L12), [TC-013365](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L17), [TC-013366](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L18), [TC-013367](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L19), [TC-013368](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L20), [TC-013369](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L21), [TC-013370](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L22), [TC-013373](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L25), [TC-013374](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L26), [TC-013375](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L27), [TC-013376](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L28), [TC-013377](#tc-013377), [TC-013378](#tc-013378), [TC-013379](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L31), [TC-013380](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L32), [TC-013381](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L33), [TC-013382](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L34), [TC-013383](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L35), [TC-013384](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L36), [TC-013385](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L37), [TC-013386](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L38), [TC-013387](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L39), [TC-013388](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L40), [TC-013389](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L41), [TC-013390](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L42), [TC-013391](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L43), [TC-013392](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L44), [TC-013393](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L45), [TC-013394](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L46), [TC-013395](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L47), [TC-013396](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L48), [TC-013397](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L49), [TC-013402](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L54), [TC-013403](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L55), [TC-013404](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L56), [TC-013405](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L57), [TC-013406](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L58), [TC-013407](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L59), [TC-013408](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L60), [TC-013411](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L63), [TC-013412](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L64), [TC-013413](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L65), [TC-013414](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L66), [TC-013415](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L67), [TC-013416](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L68), [TC-013417](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L69), [TC-013418](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L70), [TC-013419](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L71), [TC-013420](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L72), [TC-013421](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L73), [TC-013422](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L74), [TC-013423](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L75), [TC-013424](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L76), [TC-013425](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L77), [TC-013426](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L78), [TC-013427](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L79), [TC-013429](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L80), [TC-013430](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L81), [TC-013431](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L82), [TC-013432](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L83), [TC-013439](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L88), [TC-013441](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L89), [TC-013442](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L90), [TC-013443](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L91), [TC-013444](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L92), [TC-013447](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L95), [TC-013448](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L96), [TC-013449](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L97), [TC-013450](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L98), [TC-013451](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L99), [TC-013452](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L100), [TC-013453](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L101), [TC-013454](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L102), [TC-013455](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L103), [TC-013456](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L104), [TC-013457](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L105), [TC-013458](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L106), [TC-013461](#tc-013461), [TC-013463](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L111), [TC-013464](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L112), [TC-013465](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L113), [TC-013466](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L114), [TC-013467](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L115), [TC-013469](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L116), [TC-013470](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L117), [TC-013471](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L118), [TC-013472](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L119), [TC-013479](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L124), [TC-013481](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L125), [TC-013482](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L126), [TC-013483](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L127), [TC-013484](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L128), [TC-013487](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L131), [TC-013488](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L132), [TC-013489](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L133), [TC-013490](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L134), [TC-013491](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L135), [TC-013492](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L136), [TC-013493](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L137), [TC-013494](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L138), [TC-013495](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L139), [TC-013496](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L140), [TC-013497](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L141), [TC-013498](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L142), [TC-013499](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L143), [TC-013500](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L144), [TC-013502](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L145), [TC-013503](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L146), [TC-013504](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L147), [TC-013505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L148), [TC-013512](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L153), [TC-013514](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L154), [TC-013515](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L155), [TC-013516](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L156), [TC-013517](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L157), [TC-013520](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L160), [TC-013521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L161), [TC-013522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L162), [TC-013523](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L163), [TC-013524](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L164), [TC-013525](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L165), [TC-013526](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L166), [TC-013527](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L167), [TC-013528](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L168), [TC-013529](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L169), [TC-013531](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L170), [TC-013532](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L171), [TC-013533](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L172), [TC-013534](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L173), [TC-013536](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L174), [TC-013537](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L175), [TC-013538](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L176), [TC-013539](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L177), [TC-013546](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L182), [TC-013548](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L183), [TC-013549](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L184), [TC-013550](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L185), [TC-013551](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L186), [TC-013554](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L189), [TC-013555](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L190), [TC-013556](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L191), [TC-013557](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L192), [TC-013558](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L193), [TC-013559](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L194), [TC-013560](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L195), [TC-013561](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L196), [TC-013562](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L197), [TC-013563](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L198), [TC-013565](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L199), [TC-013566](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L200), [TC-013567](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L201), [TC-013568](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L202), [TC-013569](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L203), [TC-013571](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L204), [TC-013572](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L205), [TC-013573](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L206), [TC-013574](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L207), [TC-013581](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L212), [TC-013582](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L213), [TC-013583](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L214), [TC-013584](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L215), [TC-013587](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L218), [TC-013588](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L219), [TC-013589](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L220), [TC-013590](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L221), [TC-013591](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L222), [TC-013592](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L223), [TC-013593](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L224), [TC-013595](#tc-013595), [TC-013596](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L226), [TC-013597](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L227), [TC-013598](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L228), [TC-013599](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L229), [TC-013600](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L230), [TC-013601](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L231), [TC-013602](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L232), [TC-013604](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L233), [TC-013605](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L234), [TC-013606](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L235), [TC-013607](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L236), [TC-013614](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L241), [TC-013616](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L242), [TC-013617](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L243), [TC-013618](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L244), [TC-013619](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L245), [TC-013622](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L248), [TC-013623](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L249), [TC-013624](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L250), [TC-013625](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L251), [TC-013626](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L252), [TC-013627](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L253), [TC-013628](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L254), [TC-013629](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L255), [TC-013630](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L256), [TC-013631](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L257), [TC-013632](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L258), [TC-013633](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L259), [TC-013636](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L262), [TC-013637](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L263), [TC-013638](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L264), [TC-013639](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L265), [TC-013640](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L266), [TC-013641](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L267), [TC-013642](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L268), [TC-013643](#tc-013643), [TC-013644](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L270), [TC-013645](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L271), [TC-013648](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L274), [TC-013649](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L275), [TC-013652](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L278), [TC-013653](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L279), [TC-013654](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L280), [TC-013655](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L281), [TC-013656](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L282), [TC-013657](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L283), [TC-013658](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L284), [TC-013659](#tc-013659), [TC-013660](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L286), [TC-013661](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L287), [TC-013664](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L290), [TC-013665](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L291), [TC-013666](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L292), [TC-013667](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L293), [TC-013670](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L296), [TC-013671](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L297), [TC-013672](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L298), [TC-013673](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L299), [TC-013674](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L300), [TC-013675](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L301), [TC-013676](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L302), [TC-013679](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L305), [TC-013680](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L306), [TC-013683](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L309), [TC-013684](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L310), [TC-013685](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L311), [TC-013686](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L312), [TC-013687](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L313), [TC-013688](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L314), [TC-013689](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L315) and 164 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013643](#tc-013643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013643.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json), [TD-TC-013643.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json), [TD-TC-013643.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) |
| [TC-013659](#tc-013659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013659.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json), [TD-TC-013659.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json), [TD-TC-013659.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) |
| [TC-013349](#tc-013349) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-013349.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json) |
| [TC-013377](#tc-013377) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L29)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-013377.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json), [TD-TC-013377.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json) |
| [TC-013461](#tc-013461) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-013461.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json) |
| [TC-013595](#tc-013595) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L225)) | `pending_sme` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned | [TD-TC-013595.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json) |
| [TC-013890](#tc-013890) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Vehicle Number exactly at its documented maximum length (10 bytes) is accepted → approved | Vehicle Number exactly at its documented maximum length (10 bytes) is accepted | [TD-TC-013890.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json) |
| [TC-013378](#tc-013378) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved | Interaction (pairwise): Purchase/Capture on a POS terminal with online pin | [TD-TC-013378.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json) |
| [TC-013745](#tc-013745) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013745.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json), [TD-TC-013745.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013643 | 1 | [TD-TC-013643.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3080` | Prompt Code is not valid |
| TC-013643 | 2 | [TD-TC-013643.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013643 | 3 | [TD-TC-013643.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |
| TC-013659 | 1 | [TD-TC-013659.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3080` | Prompt Code is not valid |
| TC-013659 | 2 | [TD-TC-013659.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013659 | 3 | [TD-TC-013659.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |
| TC-013349 | 1 | [TD-TC-013349.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013377 | 1 | [TD-TC-013377.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013377 | 2 | [TD-TC-013377.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |
| TC-013461 | 1 | [TD-TC-013461.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L10) → `Standard Message Data Segment → PromptCode` | `S080` | Prompt Code is not valid |
| TC-013461 | 1 | [TD-TC-013461.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `(empty)` | Approval Number is empty |
| TC-013595 | 1 | [TD-TC-013595.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013595 | 1 | [TD-TC-013595.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049, 056` | The Credential on File indicators are missing |
| TC-013890 | 1 | [TD-TC-013890.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L10) → `Standard Message Data Segment → PromptCode` | `5080` | Prompt Code is not valid |
| TC-013378 | 1 | [TD-TC-013378.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L10) → `Standard Message Data Segment → PromptCode` | `0080` | Prompt Code is not valid |
| TC-013745 | 1 | [TD-TC-013745.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7080` | Prompt Code is not valid |
| TC-013745 | 2 | [TD-TC-013745.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |

### Expected behavior

- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type 'S' = Cancellation; Card Type '080' = see Appendix E.
- Populate Approval Number.
- Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
- A value that meets: Transaction Type '5' = Customer-activated Authorization Only; Card Type '080' = see Appendix E.
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '080' = see Appendix E.

### Why this is a defect

- '3080' has Card Type '080', not 020 (Credit).
- 'FL  ' is not the CC bucket of a MasterCard Credit card.
- The field is empty, but the Approval Number is required on a cancellation.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)" ([ATL105 text line 29411](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29411))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ([ATL105 text line 29448](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29448))
- Section 10.1.2.2 Authorization Only Reversal Transaction, PDF p.85 (printed 10-6): "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." ([ATL105 text line 4184](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4184))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Fixed length of six alphanumeric characters; space-filled" ([ATL105 text line 21567](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21567))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))

**Test data excerpt - [TC-013643](#tc-013643), step 1, `TD-TC-013643.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E.
```

<a id="d8"></a>

## Defect 8: Positive boundary test: the value is not at the documented limit or is not a valid value

**Priority:** High · **Kind:** Test data defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** D-15 (new in this run (0 test cases in 27-11))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-013890](#tc-013890)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013890](#tc-013890) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Vehicle Number exactly at its documented maximum length (10 bytes) is accepted → approved | Vehicle Number exactly at its documented maximum length (10 bytes) is accepted | [TD-TC-013890.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013890 | 1 | [TD-TC-013890.json line 31](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L31) → `Fleet Data Segment → VehicleNumber` | `0042` | Vehicle Number is not at its documented maximum length |

### Expected behavior

- A valid Vehicle Number of exactly 10 characters, or drop the test if no such value can be approved.

### Why this is a defect

- The test is meant to send Vehicle Number at exactly 10 characters, but '0042' has 4, so the boundary is not tested.

### Acceptance criteria

- Send a valid value of exactly the documented maximum length; if no such value can be approved (a MasterCard card number is 16 digits, not 24), drop the positive boundary test.

**Test data excerpt - [TC-013890](#tc-013890), step 1, `TD-TC-013890.json` (selected fields, actual then expected):**

```jsonc
// actual - line 31
"VehicleNumber": "0042",
// expected
"VehicleNumber": "0042",  // D-15: A valid Vehicle Number of exactly 10 characters, or drop the test if no such value can be approved.
```

<a id="d9"></a>

## Defect 9: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (27 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 27 test cases of the run with this defect (click to expand)</summary>

[TC-013362](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L14), [TC-013364](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L16), [TC-013399](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L51), [TC-013401](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L53), [TC-013436](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L85), [TC-013438](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L87), [TC-013476](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L121), [TC-013478](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L123), [TC-013509](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L150), [TC-013511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L152), [TC-013543](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L179), [TC-013545](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L181), [TC-013578](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L209), [TC-013580](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L211), [TC-013611](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L238), [TC-013613](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L240), [TC-013635](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L261), [TC-013651](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L277), [TC-013669](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L295), [TC-013682](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L308), [TC-013695](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L321), [TC-013708](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L334), [TC-013721](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L347), [TC-013734](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L360), [TC-013882](#tc-013882), [TC-013883](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L507), [TC-013898](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L517)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013882](#tc-013882) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506)) | `ready` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-013882.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013882 | 1 | [TD-TC-013882.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

### Expected behavior

- Use a second real terminal of the same merchant.

### Why it matters

- Step 1 uses the generated Terminal Identifier 'None' (method deliberate_violation_missing_mandatory). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

**BA explanation:** "To prove that a follow-on from another device is declined, the other device must be a real terminal of the same merchant. With a made-up terminal the decline only proves that unknown terminals are rejected."

### Acceptance criteria

- The follow-on step uses a second real Terminal Identifier of the same merchant, assigned by BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Section 2.3.1 Time-out by Customer's Host/Controller/POS System, PDF p.40 (printed 2-5): "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." ([ATL105 text line 2181](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L2181))

**Test data excerpt - [TC-013882](#tc-013882), step 1, `TD-TC-013882.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "075",
// expected
"SegmentLength": "075",  // C-07: recalculate: 075 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "",
// expected
"TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step None ('Populate Terminal Identifier.') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step None)
```

<a id="d10"></a>

## Defect 10: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 10 shown (176 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 176 test cases of the run with this defect (click to expand)</summary>

[TC-013349](#tc-013349), [TC-013350](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L2), [TC-013351](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L3), [TC-013352](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L4), [TC-013353](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L5), [TC-013354](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L6), [TC-013355](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L7), [TC-013356](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L8), [TC-013357](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L9), [TC-013358](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L10), [TC-013359](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L11), [TC-013360](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L12), [TC-013361](#tc-013361), [TC-013362](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L14), [TC-013363](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L15), [TC-013364](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L16), [TC-013365](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L17), [TC-013366](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L18), [TC-013367](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L19), [TC-013368](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L20), [TC-013369](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L21), [TC-013370](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L22), [TC-013371](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L23), [TC-013372](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L24), [TC-013373](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L25), [TC-013374](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L26), [TC-013375](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L27), [TC-013376](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L28), [TC-013377](#tc-013377), [TC-013378](#tc-013378), [TC-013379](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L31), [TC-013380](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L32), [TC-013381](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L33), [TC-013382](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L34), [TC-013383](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L35), [TC-013384](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L36), [TC-013385](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L37), [TC-013386](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L38), [TC-013387](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L39), [TC-013388](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L40), [TC-013389](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L41), [TC-013390](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L42), [TC-013391](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L43), [TC-013392](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L44), [TC-013393](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L45), [TC-013394](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L46), [TC-013395](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L47), [TC-013396](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L48), [TC-013397](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L49), [TC-013398](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L50), [TC-013399](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L51), [TC-013400](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L52), [TC-013401](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L53), [TC-013402](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L54), [TC-013403](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L55), [TC-013404](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L56), [TC-013405](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L57), [TC-013406](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L58), [TC-013407](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L59), [TC-013408](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L60), [TC-013409](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L61), [TC-013410](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L62), [TC-013411](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L63), [TC-013412](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L64), [TC-013413](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L65), [TC-013414](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L66), [TC-013415](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L67), [TC-013416](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L68), [TC-013417](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L69), [TC-013418](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L70), [TC-013419](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L71), [TC-013420](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L72), [TC-013421](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L73), [TC-013632](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L258), [TC-013633](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L259), [TC-013634](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L260), [TC-013635](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L261), [TC-013636](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L262), [TC-013637](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L263), [TC-013638](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L264), [TC-013639](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L265), [TC-013640](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L266), [TC-013641](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L267), [TC-013642](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L268), [TC-013643](#tc-013643), [TC-013644](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L270), [TC-013645](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L271), [TC-013646](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L272), [TC-013647](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L273), [TC-013648](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L274), [TC-013649](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L275), [TC-013650](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L276), [TC-013651](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L277), [TC-013652](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L278), [TC-013653](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L279), [TC-013654](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L280), [TC-013655](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L281), [TC-013656](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L282), [TC-013657](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L283), [TC-013658](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L284), [TC-013659](#tc-013659), [TC-013660](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L286), [TC-013661](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L287), [TC-013662](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L288), [TC-013663](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L289), [TC-013744](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L370), [TC-013745](#tc-013745), [TC-013746](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L372), [TC-013747](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L373), [TC-013748](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L374), [TC-013749](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L375), [TC-013750](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L376), [TC-013751](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L377), [TC-013770](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L396), [TC-013771](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L397), [TC-013777](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L403), [TC-013778](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L404), [TC-013779](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L405), [TC-013780](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L406), [TC-013781](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L407), [TC-013782](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L408), [TC-013799](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L424), [TC-013800](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L425), [TC-013801](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L426), [TC-013802](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L427), [TC-013803](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L428), [TC-013804](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L429), [TC-013820](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L445), [TC-013821](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L446), [TC-013827](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L452), [TC-013828](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L453), [TC-013829](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L454), [TC-013830](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L455), [TC-013838](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L462), [TC-013839](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L463), [TC-013840](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L464), [TC-013841](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L465), [TC-013842](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L466), [TC-013843](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L467), [TC-013844](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L468), [TC-013845](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L469), [TC-013846](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L470), [TC-013847](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L471), [TC-013848](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L472), [TC-013849](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L473), [TC-013850](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L474), [TC-013851](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L475), [TC-013852](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L476), [TC-013853](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L477), [TC-013874](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L498), [TC-013875](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L499), [TC-013876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L500), [TC-013878](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L502), [TC-013879](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L503), [TC-013880](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L504), [TC-013883](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L507), [TC-013884](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L508), [TC-013886](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L509), [TC-013889](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L510), [TC-013890](#tc-013890), [TC-013892](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L512), [TC-013893](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L513), [TC-013894](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L514), [TC-013896](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L515), [TC-013897](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L516), [TC-013900](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L519), [TC-013901](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L520), [TC-013902](#tc-013902), [TC-013903](#tc-013903), [TC-013904](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L523), [TC-013905](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L524), [TC-013906](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L525), [TC-013919](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L538), [TC-013920](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L539), [TC-013930](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L549), [TC-013931](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L550)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013361](#tc-013361) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L13)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-013361.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json), [TD-TC-013361.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json) |
| [TC-013902](#tc-013902) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined | Required field Variable Information Indicator sent empty | [TD-TC-013902.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json) |
| [TC-013903](#tc-013903) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-013903.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json) |
| [TC-013643](#tc-013643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013643.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json), [TD-TC-013643.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json), [TD-TC-013643.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) |
| [TC-013659](#tc-013659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013659.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json), [TD-TC-013659.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json), [TD-TC-013659.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) |
| [TC-013349](#tc-013349) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-013349.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json) |
| [TC-013377](#tc-013377) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L29)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-013377.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json), [TD-TC-013377.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json) |
| [TC-013890](#tc-013890) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Vehicle Number exactly at its documented maximum length (10 bytes) is accepted → approved | Vehicle Number exactly at its documented maximum length (10 bytes) is accepted | [TD-TC-013890.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json) |
| [TC-013378](#tc-013378) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved | Interaction (pairwise): Purchase/Capture on a POS terminal with online pin | [TD-TC-013378.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json) |
| [TC-013745](#tc-013745) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013745.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json), [TD-TC-013745.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013361 | - | [TD-TC-013361.step1.purchase.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013361 | - | [TD-TC-013361.step1.purchase.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json#L85) → `EMV Request Data Segment → EMVChipData` | `9F26=DBB27DEB8D2EDA23, 9F36=BCC4, 9F37=C03A75E2, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013902 | - | [TD-TC-013902.json line 87](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L87) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013902 | - | [TD-TC-013902.json line 90](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L90) → `EMV Request Data Segment → EMVChipData` | `9F26=4773A252E426D713, 9F36=E180, 9F37=CF64C855, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013903 | - | [TD-TC-013903.json line 87](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L87) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013903 | - | [TD-TC-013903.json line 90](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L90) → `EMV Request Data Segment → EMVChipData` | `9F26=FD88F6B1309A1764, 9F36=F627, 9F37=E2C380EB, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013643 | - | [TD-TC-013643.step1.auth-only.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013643 | - | [TD-TC-013643.step1.auth-only.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json#L85) → `EMV Request Data Segment → EMVChipData` | `9F26=421325B2C23634FF, 9F36=D6B6, 9F37=889CA3E4, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013659 | - | [TD-TC-013659.step1.auth-only.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013659 | - | [TD-TC-013659.step1.auth-only.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L85) → `EMV Request Data Segment → EMVChipData` | `9F26=07B00AC3178BD529, 9F36=023B, 9F37=7A205B52, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013659 | - | [TD-TC-013659.step1.auth-only.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L85) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-013349 | - | [TD-TC-013349.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013349 | - | [TD-TC-013349.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json#L85) → `EMV Request Data Segment → EMVChipData` | `9F26=D4E068DE7EE7858E, 9F36=AD1D, 9F37=F85F3D67, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013377 | - | [TD-TC-013377.step1.purchase.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013377 | - | [TD-TC-013377.step1.purchase.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json#L85) → `EMV Request Data Segment → EMVChipData` | `9F26=885711DDD88A6CBC, 9F36=71DE, 9F37=AD85BBA0, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013890 | - | [TD-TC-013890.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013890 | - | [TD-TC-013890.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L85) → `EMV Request Data Segment → EMVChipData` | `9F26=D084B656FFC0AD8E, 9F36=6357, 9F37=CEB69773, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013378 | - | [TD-TC-013378.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013378 | - | [TD-TC-013378.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L85) → `EMV Request Data Segment → EMVChipData` | `9F26=2ABC1F08CEF7772E, 9F36=EF82, 9F37=D3EB2878, 95=8000048000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013745 | - | [TD-TC-013745.step1.return.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013745 | - | [TD-TC-013745.step1.return.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json#L85) → `EMV Request Data Segment → EMVChipData` | `9F26=BD0DE31486079819, 9F36=A952, 9F37=4E50A91E, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

<a id="d11"></a>

## Defect 11: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (47 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 47 test cases of the run with this defect (click to expand)</summary>

[TC-013565](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L199), [TC-013566](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L200), [TC-013567](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L201), [TC-013568](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L202), [TC-013569](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L203), [TC-013571](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L204), [TC-013572](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L205), [TC-013573](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L206), [TC-013574](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L207), [TC-013577](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L208), [TC-013578](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L209), [TC-013579](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L210), [TC-013580](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L211), [TC-013581](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L212), [TC-013582](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L213), [TC-013583](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L214), [TC-013584](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L215), [TC-013585](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L216), [TC-013586](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L217), [TC-013587](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L218), [TC-013588](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L219), [TC-013589](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L220), [TC-013590](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L221), [TC-013591](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L222), [TC-013592](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L223), [TC-013593](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L224), [TC-013595](#tc-013595), [TC-013596](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L226), [TC-013597](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L227), [TC-013598](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L228), [TC-013718](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L344), [TC-013719](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L345), [TC-013720](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L346), [TC-013721](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L347), [TC-013722](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L348), [TC-013723](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L349), [TC-013724](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L350), [TC-013725](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L351), [TC-013726](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L352), [TC-013727](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L353), [TC-013728](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L354), [TC-013729](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L355), [TC-013730](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L356), [TC-013764](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L390), [TC-013765](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L391), [TC-013766](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L392), [TC-013881](#tc-013881)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013881](#tc-013881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505)) | `pending_sme` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.590 requires it | [TD-TC-013881.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json) |
| [TC-013595](#tc-013595) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L225)) | `pending_sme` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned | [TD-TC-013595.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013881 | - | Card Discretionary Block Data (entry mode 10 steps) | `0627` | Expiry format for stored credentials is not stated |
| TC-013595 | - | Card Discretionary Block Data (entry mode 10 steps) | `0327` | Expiry format for stored credentials is not stated |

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

## Defect 12: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (32 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 32 test cases of the run with this defect (click to expand)</summary>

[TC-013634](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L260), [TC-013635](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L261), [TC-013636](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L262), [TC-013637](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L263), [TC-013638](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L264), [TC-013639](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L265), [TC-013640](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L266), [TC-013641](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L267), [TC-013642](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L268), [TC-013643](#tc-013643), [TC-013646](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L272), [TC-013650](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L276), [TC-013651](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L277), [TC-013652](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L278), [TC-013653](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L279), [TC-013654](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L280), [TC-013655](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L281), [TC-013656](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L282), [TC-013657](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L283), [TC-013658](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L284), [TC-013659](#tc-013659), [TC-013662](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L288), [TC-013840](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L464), [TC-013841](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L465), [TC-013842](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L466), [TC-013843](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L467), [TC-013844](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L468), [TC-013848](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L472), [TC-013849](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L473), [TC-013850](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L474), [TC-013851](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L475), [TC-013852](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L476)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013643](#tc-013643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013643.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json), [TD-TC-013643.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json), [TD-TC-013643.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) |
| [TC-013659](#tc-013659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013659.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json), [TD-TC-013659.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json), [TD-TC-013659.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013643 | 2 | TD-TC-013643.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-013659 | 2 | TD-TC-013659.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

### Expected behavior

- Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.

### Why it matters

- ATL105 says EMV data is not required on reversal transactions, but it says nothing about completions. The completion is a preauthorized Purchase/Capture (it carries the authorization's Approval Number).

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Section 10.14.2.4 Supported Transaction Types (EMV), PDF p.161 (printed 10-82): "EMV data is not required on Reversal transactions." ([ATL105 text line 7663](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7663))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

<a id="d13"></a>

## Defect 13: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (40 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 40 test cases of the run with this defect (click to expand)</summary>

[TC-013376](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L28), [TC-013377](#tc-013377), [TC-013414](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L66), [TC-013415](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L67), [TC-013450](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L98), [TC-013451](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L99), [TC-013490](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L134), [TC-013491](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L135), [TC-013523](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L163), [TC-013524](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L164), [TC-013557](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L192), [TC-013558](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L193), [TC-013590](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L221), [TC-013591](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L222), [TC-013625](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L251), [TC-013626](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L252), [TC-013643](#tc-013643), [TC-013644](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L270), [TC-013659](#tc-013659), [TC-013660](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L286), [TC-013675](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L301), [TC-013676](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L302), [TC-013688](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L314), [TC-013689](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L315), [TC-013701](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L327), [TC-013702](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L328), [TC-013714](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L340), [TC-013715](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L341), [TC-013727](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L353), [TC-013728](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L354), [TC-013740](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L366), [TC-013741](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L367), [TC-013745](#tc-013745), [TC-013749](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L375), [TC-013753](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L379), [TC-013756](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L382), [TC-013759](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L385), [TC-013762](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L388), [TC-013765](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L391), [TC-013768](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L394)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013643](#tc-013643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013643.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json), [TD-TC-013643.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json), [TD-TC-013643.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) |
| [TC-013659](#tc-013659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013659.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json), [TD-TC-013659.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json), [TD-TC-013659.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) |
| [TC-013377](#tc-013377) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L29)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-013377.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json), [TD-TC-013377.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json) |
| [TC-013745](#tc-013745) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013745.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json), [TD-TC-013745.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013643 | 3 | [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → `Totals Data Segment` | `PGMTWWV5, 00RJI6EV, V08I9NK7` | The device version fields of the Totals Request are generated values |
| TC-013659 | 3 | [TD-TC-013659.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json#L5) → `Totals Data Segment` | `GZQF8RY3, N6PYF6PF, Q5W68JL5` | The device version fields of the Totals Request are generated values |
| TC-013377 | 2 | [TD-TC-013377.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json#L5) → `Totals Data Segment` | `E5KR90P9, DXK6F49O, 9OGNY0QU` | The device version fields of the Totals Request are generated values |
| TC-013745 | 2 | [TD-TC-013745.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json#L5) → `Totals Data Segment` | `ME69M88T, 0YF13HWV, YMPIODXE` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-013643](#tc-013643), step 3, `TD-TC-013643.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d14"></a>

## Defect 14: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (8 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-013643](#tc-013643), [TC-013659](#tc-013659), [TC-013675](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L301), [TC-013688](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L314), [TC-013701](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L327), [TC-013714](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L340), [TC-013727](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L353), [TC-013740](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L366)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013643](#tc-013643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013643.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json), [TD-TC-013643.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json), [TD-TC-013643.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) |
| [TC-013659](#tc-013659) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-013659.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json), [TD-TC-013659.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json), [TD-TC-013659.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013643 | 3 | [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → `Totals Data Segment` | `FL  ` | The Authorization Only step has no AO bucket in the totals |
| TC-013659 | 3 | [TD-TC-013659.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json#L5) → `Totals Data Segment` | `FL  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the FL bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-013643](#tc-013643), step 3, `TD-TC-013643.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d15"></a>

## Defect 15: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (115 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 115 test cases of the run with this defect (click to expand)</summary>

[TC-013369](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L21), [TC-013370](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L22), [TC-013371](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L23), [TC-013373](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L25), [TC-013374](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L26), [TC-013375](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L27), [TC-013376](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L28), [TC-013407](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L59), [TC-013408](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L60), [TC-013409](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L61), [TC-013411](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L63), [TC-013412](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L64), [TC-013413](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L65), [TC-013414](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L66), [TC-013422](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L74), [TC-013423](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L75), [TC-013443](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L91), [TC-013444](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L92), [TC-013445](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L93), [TC-013447](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L95), [TC-013448](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L96), [TC-013449](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L97), [TC-013450](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L98), [TC-013461](#tc-013461), [TC-013463](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L111), [TC-013483](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L127), [TC-013484](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L128), [TC-013485](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L129), [TC-013487](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L131), [TC-013488](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L132), [TC-013489](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L133), [TC-013490](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L134), [TC-013516](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L156), [TC-013517](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L157), [TC-013518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L158), [TC-013520](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L160), [TC-013521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L161), [TC-013522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L162), [TC-013523](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L163), [TC-013550](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L185), [TC-013551](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L186), [TC-013552](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L187), [TC-013554](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L189), [TC-013555](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L190), [TC-013556](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L191), [TC-013557](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L192), [TC-013565](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L199), [TC-013583](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L214), [TC-013584](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L215), [TC-013585](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L216), [TC-013587](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L218), [TC-013588](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L219), [TC-013589](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L220), [TC-013590](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L221), [TC-013618](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L244), [TC-013619](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L245), [TC-013620](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L246), [TC-013622](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L248), [TC-013623](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L249), [TC-013624](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L250), [TC-013625](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L251), [TC-013637](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L263), [TC-013638](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L264), [TC-013653](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L279), [TC-013654](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L280), [TC-013671](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L297), [TC-013672](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L298), [TC-013684](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L310), [TC-013685](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L311), [TC-013697](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L323), [TC-013698](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L324), [TC-013710](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L336), [TC-013711](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L337), [TC-013723](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L349), [TC-013724](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L350), [TC-013736](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L362), [TC-013737](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L363), [TC-013744](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L370), [TC-013745](#tc-013745), [TC-013746](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L372), [TC-013748](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L374), [TC-013749](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L375), [TC-013750](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L376), [TC-013752](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L378), [TC-013753](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L379), [TC-013755](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L381), [TC-013756](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L382), [TC-013758](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L384), [TC-013759](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L385), [TC-013761](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L387), [TC-013762](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L388), [TC-013764](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L390), [TC-013765](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L391), [TC-013767](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L393), [TC-013768](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L394), [TC-013778](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L404), [TC-013781](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L407), [TC-013785](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L410), [TC-013788](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L413), [TC-013791](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L416), [TC-013794](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L419), [TC-013797](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L422), [TC-013820](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L445), [TC-013821](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L446), [TC-013822](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L447), [TC-013823](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L448), [TC-013824](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L449), [TC-013825](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L450), [TC-013826](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L451), [TC-013910](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L529), [TC-013911](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L530), [TC-013924](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L543), [TC-013925](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L544), [TC-013935](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L554), [TC-013936](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L555)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013461](#tc-013461) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-013461.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json) |
| [TC-013745](#tc-013745) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013745.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json), [TD-TC-013745.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013461 | - | test case record [test_cases.jsonl line 109](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |
| TC-013745 | - | test case record [test_cases.jsonl line 371](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
- State the expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the cancellation step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d16"></a>

## Defect 16: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (58 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 58 test cases of the run with this defect (click to expand)</summary>

[TC-013378](#tc-013378), [TC-013404](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L56), [TC-013452](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L100), [TC-013492](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L136), [TC-013525](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L165), [TC-013559](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L194), [TC-013627](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L253), [TC-013646](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L272), [TC-013647](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L273), [TC-013662](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L288), [TC-013663](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L289), [TC-013677](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L303), [TC-013678](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L304), [TC-013690](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L316), [TC-013691](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L317), [TC-013703](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L329), [TC-013704](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L330), [TC-013716](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L342), [TC-013717](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L343), [TC-013729](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L355), [TC-013730](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L356), [TC-013742](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L368), [TC-013743](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L369), [TC-013747](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L373), [TC-013751](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L377), [TC-013754](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L380), [TC-013757](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L383), [TC-013760](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L386), [TC-013763](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L389), [TC-013766](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L392), [TC-013769](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L395), [TC-013779](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L405), [TC-013782](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L408), [TC-013786](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L411), [TC-013789](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L414), [TC-013792](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L417), [TC-013795](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L420), [TC-013798](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L423), [TC-013801](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L426), [TC-013804](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L429), [TC-013807](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L432), [TC-013810](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L435), [TC-013813](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L438), [TC-013816](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L441), [TC-013819](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L444), [TC-013828](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L453), [TC-013830](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L455), [TC-013833](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L457), [TC-013835](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L459), [TC-013837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L461), [TC-013845](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L469), [TC-013853](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L477), [TC-013861](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L485), [TC-013867](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L491), [TC-013873](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L497), [TC-013892](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L512), [TC-013893](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L513), [TC-013894](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L514)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013378](#tc-013378) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved | Interaction (pairwise): Purchase/Capture on a POS terminal with online pin | [TD-TC-013378.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013378 | 1 | [TD-TC-013378.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `FC54B7E75313E247E4580DD55A5272545BDC` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-013378.meta.json lists EncryptedPINBlockData = 'FC54B7E75313E247E4580DD55A5272545BDC' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'FC54B7E75313E247E4580DD55A5272545BDC'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-013378](#tc-013378), step 1, `TD-TC-013378.json` (selected fields, actual then expected):**

```jsonc
// actual - line 16
"EncryptedPINBlockData": "FC54B7E75313E247E4580DD55A5272545BDC",
// expected
"EncryptedPINBlockData": "FC54B7E75313E247E4580DD55A5272545BDC",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d17"></a>

## Defect 17: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-013745](#tc-013745), [TC-013749](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L375), [TC-013753](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L379), [TC-013756](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L382), [TC-013759](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L385), [TC-013762](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L388), [TC-013765](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L391), [TC-013768](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L394)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013745](#tc-013745) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371)) | `requires_review` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013745.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json), [TD-TC-013745.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013745 | 2 | [TD-TC-013745.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-013745](#tc-013745), step 2, `TD-TC-013745.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d18"></a>

## Defect 18: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 7 shown (55 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 55 test cases of the run with this defect (click to expand)</summary>

[TC-013349](#tc-013349), [TC-013355](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L7), [TC-013356](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L8), [TC-013359](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L11), [TC-013386](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L38), [TC-013392](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L44), [TC-013393](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L45), [TC-013396](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L48), [TC-013422](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L74), [TC-013424](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L76), [TC-013430](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L81), [TC-013431](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L82), [TC-013459](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L107), [TC-013460](#tc-013460), [TC-013462](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L110), [TC-013464](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L112), [TC-013470](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L117), [TC-013471](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L118), [TC-013497](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L141), [TC-013503](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L146), [TC-013504](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L147), [TC-013531](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L170), [TC-013537](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L175), [TC-013538](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L176), [TC-013565](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L199), [TC-013566](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L200), [TC-013572](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L205), [TC-013573](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L206), [TC-013599](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L229), [TC-013605](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L234), [TC-013606](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L235), [TC-013664](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L290), [TC-013876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L500), [TC-013877](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L501), [TC-013878](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L502), [TC-013879](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L503), [TC-013880](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L504), [TC-013881](#tc-013881), [TC-013882](#tc-013882), [TC-013883](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L507), [TC-013884](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L508), [TC-013886](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L509), [TC-013889](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L510), [TC-013890](#tc-013890), [TC-013892](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L512), [TC-013893](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L513), [TC-013894](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L514), [TC-013896](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L515), [TC-013897](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L516), [TC-013899](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L518), [TC-013900](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L519), [TC-013901](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L520), [TC-013902](#tc-013902), [TC-013903](#tc-013903), [TC-013904](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L523)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013881](#tc-013881) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505)) | `pending_sme` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.590 requires it | [TD-TC-013881.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json) |
| [TC-013882](#tc-013882) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506)) | `ready` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-013882.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json) |
| [TC-013902](#tc-013902) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined | Required field Variable Information Indicator sent empty | [TD-TC-013902.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json) |
| [TC-013903](#tc-013903) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-013903.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json) |
| [TC-013460](#tc-013460) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) -> declined | [TD-TC-013460.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json) |
| [TC-013349](#tc-013349) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-013349.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json) |
| [TC-013890](#tc-013890) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511)) | `needs_client_input` | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Vehicle Number exactly at its documented maximum length (10 bytes) is accepted → approved | Vehicle Number exactly at its documented maximum length (10 bytes) is accepted | [TD-TC-013890.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013881 | - | test case record [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) → `spec_basis[9]` | `spec_basis[9]` = p.148: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." | The quote cited for p.148 is not word-for-word in ATL105 |
| TC-013881 | - | test case record [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) → `spec_basis[11]` | `spec_basis[11]` = p.154: "Transaction Transaction Attributes Sequence o SIC Information should be MCC/SIC code of third-party payment provider underlying retailer (Data Element 111, Table ID 007) o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.154 is not word-for-word in ATL105 |
| TC-013881 | - | test case record [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) → `spec_basis[12]` | `spec_basis[12]` = p.156: "Transaction Transaction Attributes Sequence Additional Data (Elelment 111, Table ID 56, Sub Table ID 01 to 08) if cards are issued in India and amount is above $52. o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.156 is not word-for-word in ATL105 |
| TC-013882 | - | test case record [test_cases.jsonl line 506](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) → `spec_basis[0]` | `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" | The quote cited for p.637 is not word-for-word in ATL105 |
| TC-013882 | - | test case record [test_cases.jsonl line 506](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) → `spec_basis[1]` | `spec_basis[1]` = `p.417: "Terminal Identifier: AN max 22"` | The quote cited for p.417 is not word-for-word in ATL105 |
| TC-013902 | - | test case record [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) → `spec_basis[0]` | `spec_basis[0]` = p.149: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." | The quote cited for p.149 is not word-for-word in ATL105 |
| TC-013902 | - | test case record [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) → `spec_basis[3]` | `spec_basis[3]` = p.154: "Transaction Transaction Attributes Sequence o SIC Information should be MCC/SIC code of third-party payment provider underlying retailer (Data Element 111, Table ID 007) o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.154 is not word-for-word in ATL105 |
| TC-013902 | - | test case record [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) → `spec_basis[4]` | `spec_basis[4]` = p.152: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.152 is not word-for-word in ATL105 |
| TC-013902 | - | test case record [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) → `spec_basis[5]` | `spec_basis[5]` = p.156: "Transaction Transaction Attributes Sequence Additional Data (Elelment 111, Table ID 56, Sub Table ID 01 to 08) if cards are issued in India and amount is above $52. o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.156 is not word-for-word in ATL105 |
| TC-013902 | - | test case record [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) → `spec_basis[6]` | `spec_basis[6]` = `p.422: "Variable Information Indicator: AN max 3"` | The quote cited for p.422 is not word-for-word in ATL105 |
| TC-013903 | - | test case record [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) → `spec_basis[0]` | `spec_basis[0]` = p.149: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." | The quote cited for p.149 is not word-for-word in ATL105 |
| TC-013903 | - | test case record [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) → `spec_basis[3]` | `spec_basis[3]` = p.154: "Transaction Transaction Attributes Sequence o SIC Information should be MCC/SIC code of third-party payment provider underlying retailer (Data Element 111, Table ID 007) o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.154 is not word-for-word in ATL105 |
| TC-013903 | - | test case record [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) → `spec_basis[4]` | `spec_basis[4]` = p.152: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.152 is not word-for-word in ATL105 |
| TC-013903 | - | test case record [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) → `spec_basis[5]` | `spec_basis[5]` = p.156: "Transaction Transaction Attributes Sequence Additional Data (Elelment 111, Table ID 56, Sub Table ID 01 to 08) if cards are issued in India and amount is above $52. o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.156 is not word-for-word in ATL105 |
| TC-013903 | - | test case record [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) → `spec_basis[6]` | `spec_basis[6]` = `p.422: "Variable Information Indicator: AN max 3"` | The quote cited for p.422 is not word-for-word in ATL105 |
| TC-013460 | - | test case record [test_cases.jsonl line 108](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108) → `spec_basis[0]` | `spec_basis[0]` = `p.522: "080 MasterCard fleet - Card Type Description: FLEET"` | The quote cited for p.522 is not word-for-word in ATL105 |
| TC-013349 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1) → `spec_basis[1]` | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |
| TC-013890 | - | test case record [test_cases.jsonl line 511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511) → `spec_basis[1]` | `spec_basis[1]` = `p.421: "Vehicle Number: N max 10"` | The quote cited for p.421 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.
- Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.".

### Why it matters

- The test case quotes "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." for p.148. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-013508](#tc-013508), [TC-013542](#tc-013542), [TC-013361](#tc-013361), [TC-013643](#tc-013643), [TC-013659](#tc-013659), [TC-013460](#tc-013460), [TC-013461](#tc-013461) | `5560862111816587 / 0927` | [TD-TC-013508.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L14), [TD-TC-013508.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560862111816587=0927. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-013508](#tc-013508), [TC-013542](#tc-013542), [TC-013361](#tc-013361) | `000002` | [TD-TC-013508.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `135081`). |
| Intended violation of a negative test (correct) | Terminal Identifier is empty | [TC-013882](#tc-013882), [TC-013460](#tc-013460) | `(empty)` | [TD-TC-013882.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Terminal Identifier.`). |
| Intended violation of a negative test (correct) | Table 005 value is not valid | [TC-013902](#tc-013902), [TC-013903](#tc-013903) | `229` | [TD-TC-013902.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L58) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| Intended violation of a negative test (correct) | Variable Information Indicator '' is not an ATL105 table ID | [TC-013902](#tc-013902), [TC-013903](#tc-013903) | `(empty)` | [TD-TC-013902.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L58) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-013508"></a>

### TC-013508 (BR4_TS5_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0080` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8080` (Purchase reversal), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 149](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149) · **Every field against ATL105:** [Result_MD_Folder/TC-013508.md](Result_MD_Folder/TC-013508.md) · **Step-by-step guide:** [TC-013508-Manual-Validation.md](Manual%20Validation/TC-013508-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013508.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8080` | [TD-TC-013508.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '080' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0927` | [TD-TC-013508.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2709` - the expiry as YYMM (the original's MMYY `0927` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013508.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json#L9), [TD-TC-013508.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-013508.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `135081`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560862111816587 / 0927` | [TD-TC-013508.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L14), [TD-TC-013508.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560862111816587=0927. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-013508.step1.purchase.json (click to expand)</summary>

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
        "CardType": "080"
      },
      "AccountNumber": "5560862111816587",
      "CardDiscretionaryBlockData": "0927",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "135081",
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

<details open><summary>Test data - expected, step 1: TD-TC-013508.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560862111816587",
      "CardDiscretionaryBlockData": "0927",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "135081",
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

<details><summary>Test data - actual, step 2: TD-TC-013508.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5560862111816587",
      "CardDiscretionaryBlockData": "0927",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "3JCU99",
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

<details open><summary>Test data - expected, step 2: TD-TC-013508.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '080' = see Appendix E.
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5560862111816587",
      "CardDiscretionaryBlockData": "2709",  // INFO: the wire message sends AccountNumber '=' this value: 5560862111816587=0927; D-16: expiry as YYMM - the original's MMYY 0927 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('135081') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "3JCU99",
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

<a id="tc-013542"></a>

### TC-013542 (BR4_TS6_TC9) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0080` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8080` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 178](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L178) · **Every field against ATL105:** [Result_MD_Folder/TC-013542.md](Result_MD_Folder/TC-013542.md) · **Step-by-step guide:** [TC-013542-Manual-Validation.md](Manual%20Validation/TC-013542-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013542.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8080` | [TD-TC-013542.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '080' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0130` | [TD-TC-013542.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3001` - the expiry as YYMM (the original's MMYY `0130` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013542.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step1.purchase.json#L9), [TD-TC-013542.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-013542.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `135421`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5563193095832367 / 0130` | [TD-TC-013542.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L14), [TD-TC-013542.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5563193095832367=0130. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-013542.step1.purchase.json (click to expand)</summary>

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
        "CardType": "080"
      },
      "AccountNumber": "5563193095832367",
      "CardDiscretionaryBlockData": "0130",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "135421",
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

<details open><summary>Test data - expected, step 1: TD-TC-013542.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5563193095832367",
      "CardDiscretionaryBlockData": "0130",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "135421",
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

<details><summary>Test data - actual, step 2: TD-TC-013542.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5563193095832367",
      "CardDiscretionaryBlockData": "0130",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "H24G23",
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

<details open><summary>Test data - expected, step 2: TD-TC-013542.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '080' = see Appendix E.
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5563193095832367",
      "CardDiscretionaryBlockData": "3001",  // INFO: the wire message sends AccountNumber '=' this value: 5563193095832367=0130; D-16: expiry as YYMM - the original's MMYY 0130 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('135421') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "H24G23",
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

<a id="tc-013361"></a>

### TC-013361 (BR4_TS1_TC18) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0080` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8080` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 13](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L13) · **Every field against ATL105:** [Result_MD_Folder/TC-013361.md](Result_MD_Folder/TC-013361.md) · **Step-by-step guide:** [TC-013361-Manual-Validation.md](Manual%20Validation/TC-013361-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013361.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8080` | [TD-TC-013361.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '080' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013361.step1.purchase.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=DBB27DEB8D2EDA23, 9F36=BCC4, 9F37=C03A75E2, 95=8000008000` | [TD-TC-013361.step1.purchase.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json#L85) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013361.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json#L9), [TD-TC-013361.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-013361.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `133611`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533505371049498 / 3209` | [TD-TC-013361.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json#L14), [TD-TC-013361.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533505371049498=3209. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-013361.step1.purchase.json (click to expand)</summary>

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
        "CardType": "080"
      },
      "AccountNumber": "5533505371049498",
      "CardDiscretionaryBlockData": "32092019794719427612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133611",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DBB27DEB8D2EDA239F2701809F3303E0F0C89F34035E03029F3501229F3602BCC49F3704C03A75E29F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013361.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5533505371049498",
      "CardDiscretionaryBlockData": "32092019794719427612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133611",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DBB27DEB8D2EDA239F2701809F3303E0F0C89F34035E03029F3501229F3602BCC49F3704C03A75E29F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-013361.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5533505371049498",
      "CardDiscretionaryBlockData": "3209",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "1IQZEB",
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

<details open><summary>Test data - expected, step 2: TD-TC-013361.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '080' = see Appendix E.
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5533505371049498",
      "CardDiscretionaryBlockData": "3209",  // INFO: the wire message sends AccountNumber '=' this value: 5533505371049498=3209
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('133611') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "1IQZEB",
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

<a id="tc-013881"></a>

### TC-013881 (BR4_TS7_TC1) - Enhanced Fleet Request (segment 145) omitted where p.590 requires it

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined. **What the test does:** step 1 sends `0080` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) · **Every field against ATL105:** [Result_MD_Folder/TC-013881.md](Result_MD_Folder/TC-013881.md) · **Step-by-step guide:** [TC-013881-Manual-Validation.md](Manual%20Validation/TC-013881-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013881.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-013881.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L58) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-013881.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L58) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.590 requires it`; expected Response Code `1`; `spec_basis[0]` = p.590: "Installment payment indicator must be submitted in Data Segment 111, Table ID 013 (Special Payments Indicator Information) with valid value "I" (Installment payment)." | test case record [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) → `test_objective` | Remove the test or rewrite it around a rule ATL105 states. |
| Q-03 | The quote cited for p.148 is not word-for-word in ATL105 | Citation issue | `spec_basis[9]` = p.148: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." | test case record [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) → `spec_basis[9]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.154 is not word-for-word in ATL105 | Citation issue | `spec_basis[11]` = p.154: "Transaction Transaction Attributes Sequence o SIC Information should be MCC/SIC code of third-party payment provider underlying retailer (Data Element 111, Table ID 007) o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) → `spec_basis[11]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.156 is not word-for-word in ATL105 | Citation issue | `spec_basis[12]` = p.156: "Transaction Transaction Attributes Sequence Additional Data (Elelment 111, Table ID 56, Sub Table ID 01 to 08) if cards are issued in India and amount is above $52. o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) → `spec_basis[12]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013881.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0627` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-013881.json (click to expand)</summary>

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
        "CardType": "080"
      },
      "AccountNumber": "5560884231909118",
      "CardDiscretionaryBlockData": "0627",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "138811",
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

<details open><summary>Test data - expected, step 1: TD-TC-013881.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560884231909118",
      "CardDiscretionaryBlockData": "0627",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "138811",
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

<a id="tc-013882"></a>

### TC-013882 (BR4_TS11_TC1) - Required field Terminal Identifier omitted

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined. **What the test does:** step 1 sends `3080` (POS Authorization Only), expected Response Code `1`.

**Status:** `ready` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 506](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) · **Every field against ATL105:** [Result_MD_Folder/TC-013882.md](Result_MD_Folder/TC-013882.md) · **Step-by-step guide:** [TC-013882-Manual-Validation.md](Manual%20Validation/TC-013882-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `3080` | [TD-TC-013882.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E. |
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-013882.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L58) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.637 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" | test case record [test_cases.jsonl line 506](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.417 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.417: "Terminal Identifier: AN max 22"` | test case record [test_cases.jsonl line 506](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) → `spec_basis[1]` | Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.". |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-013882.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Terminal Identifier is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-013882.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Terminal Identifier.`). |

<details><summary>Test data - actual, step 1: TD-TC-013882.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "075",
      "InformationByte": "0",
      "TerminalIdentifier": "",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "080"
      },
      "AccountNumber": "5569613935455362",
      "CardDiscretionaryBlockData": "32071018382205900812",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "138821",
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

<details open><summary>Test data - expected, step 1: TD-TC-013882.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "075",  // C-07: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step None ('Populate Terminal Identifier.') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step None)
      "PromptCode": {  // D-09: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E.
        "TransactionType": "3",
        "CardType": "080"
      },
      "AccountNumber": "5569613935455362",
      "CardDiscretionaryBlockData": "32071018382205900812",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "138821",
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

<a id="tc-013902"></a>

### TC-013902 (BR4_TS1_TC2) - Required field Variable Information Indicator sent empty

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined. **What the test does:** step 1 sends `0080` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) · **Every field against ATL105:** [Result_MD_Folder/TC-013902.md](Result_MD_Folder/TC-013902.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013902.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0728` | [TD-TC-013902.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| Q-03 | The quote cited for p.149 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = p.149: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." | test case record [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.154 is not word-for-word in ATL105 | Citation issue | `spec_basis[3]` = p.154: "Transaction Transaction Attributes Sequence o SIC Information should be MCC/SIC code of third-party payment provider underlying retailer (Data Element 111, Table ID 007) o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) → `spec_basis[3]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.152 is not word-for-word in ATL105 | Citation issue | `spec_basis[4]` = p.152: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) → `spec_basis[4]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.156 is not word-for-word in ATL105 | Citation issue | `spec_basis[5]` = p.156: "Transaction Transaction Attributes Sequence Additional Data (Elelment 111, Table ID 56, Sub Table ID 01 to 08) if cards are issued in India and amount is above $52. o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) → `spec_basis[5]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.422 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = `p.422: "Variable Information Indicator: AN max 3"` | test case record [test_cases.jsonl line 521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) → `spec_basis[6]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013902.json line 87](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L87) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=4773A252E426D713, 9F36=E180, 9F37=CF64C855, 95=8000008000` | [TD-TC-013902.json line 90](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L90) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013902.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Table 005 value is not valid | Intended violation of a negative test (correct) | `229` | [TD-TC-013902.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L58) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| N-01 | Variable Information Indicator '' is not an ATL105 table ID | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-013902.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L58) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |

<details><summary>Test data - actual, step 1: TD-TC-013902.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5532688277710636",
      "CardDiscretionaryBlockData": "0728",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "139021",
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
      "SegmentLength": "048",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "",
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
          "VariableInformation": "229"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084773A252E426D7139F2701809F3303E0F0C89F34035E03029F3501229F3602E1809F3704CF64C8559F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013902.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5532688277710636",
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2807 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2807 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "139021",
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
      "SegmentLength": "048",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "",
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
          "VariableInformation": "229"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084773A252E426D7139F2701809F3303E0F0C89F34035E03029F3501229F3602E1809F3704CF64C8559F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-013903"></a>

### TC-013903 (BR4_TS18_TC1) - Variable Information Indicator one byte over its documented maximum length (3)

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined. **What the test does:** step 1 sends `7080` (Merchandise return), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) · **Every field against ATL105:** [Result_MD_Folder/TC-013903.md](Result_MD_Folder/TC-013903.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `7080` | [TD-TC-013903.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '080' = see Appendix E. |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0832` | [TD-TC-013903.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| Q-03 | The quote cited for p.149 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = p.149: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." | test case record [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.154 is not word-for-word in ATL105 | Citation issue | `spec_basis[3]` = p.154: "Transaction Transaction Attributes Sequence o SIC Information should be MCC/SIC code of third-party payment provider underlying retailer (Data Element 111, Table ID 007) o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) → `spec_basis[3]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.152 is not word-for-word in ATL105 | Citation issue | `spec_basis[4]` = p.152: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) → `spec_basis[4]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.156 is not word-for-word in ATL105 | Citation issue | `spec_basis[5]` = p.156: "Transaction Transaction Attributes Sequence Additional Data (Elelment 111, Table ID 56, Sub Table ID 01 to 08) if cards are issued in India and amount is above $52. o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) → `spec_basis[5]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.422 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = `p.422: "Variable Information Indicator: AN max 3"` | test case record [test_cases.jsonl line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) → `spec_basis[6]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013903.json line 87](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L87) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=FD88F6B1309A1764, 9F36=F627, 9F37=E2C380EB, 95=8000008000` | [TD-TC-013903.json line 90](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L90) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013903.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Table 005 value is not valid | Intended violation of a negative test (correct) | `382` | [TD-TC-013903.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L58) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| N-01 | Variable Information Indicator 'AAAA' is not an ATL105 table ID | Intended violation of a negative test (correct) | `AAAA` | [TD-TC-013903.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L58) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |

<details><summary>Test data - actual, step 1: TD-TC-013903.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "080"
      },
      "AccountNumber": "5560900894360835",
      "CardDiscretionaryBlockData": "0832",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "139031",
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
          "VariableInformation": "382"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FD88F6B1309A17649F2701809F3303E0F0C89F34035E03029F3501229F3602F6279F3704E2C380EB9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013903.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '7' = Merchandise return; Card Type '080' = see Appendix E.
        "TransactionType": "7",
        "CardType": "080"
      },
      "AccountNumber": "5560900894360835",
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3208 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3208 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "139031",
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
          "VariableInformation": "382"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FD88F6B1309A17649F2701809F3303E0F0C89F34035E03029F3501229F3602F6279F3704E2C380EB9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-013643"></a>

### TC-013643 (BR4_TS9_TC14) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3080` (POS Authorization Only), expected Response Code `2`; step 2 sends `0080` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 269](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) · **Every field against ATL105:** [Result_MD_Folder/TC-013643.md](Result_MD_Folder/TC-013643.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3080` | [TD-TC-013643.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013643.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-013643.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013643.step1.auth-only.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=421325B2C23634FF, 9F36=D6B6, 9F37=889CA3E4, 95=8000008000` | [TD-TC-013643.step1.auth-only.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json#L85) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `PGMTWWV5, 00RJI6EV, V08I9NK7` | [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013643.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json#L9), [TD-TC-013643.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-013643.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `FL  ` | [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567507029481916 / 2804` | [TD-TC-013643.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json#L14), [TD-TC-013643.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567507029481916=2804. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-013643.step1.auth-only.json (click to expand)</summary>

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
        "TransactionType": "3",
        "CardType": "080"
      },
      "AccountNumber": "5567507029481916",
      "CardDiscretionaryBlockData": "28042015705765344312",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "136431",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608421325B2C23634FF9F2701809F3303E0F0C89F34035E03029F3501229F3602D6B69F3704889CA3E49F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013643.step1.auth-only.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E.
        "TransactionType": "3",
        "CardType": "080"
      },
      "AccountNumber": "5567507029481916",
      "CardDiscretionaryBlockData": "28042015705765344312",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "136431",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608421325B2C23634FF9F2701809F3303E0F0C89F34035E03029F3501229F3602D6B69F3704889CA3E49F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-013643.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5567507029481916",
      "CardDiscretionaryBlockData": "2804",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "136431",
      "ApprovalNumber": "YOK3WH",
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

<details open><summary>Test data - expected, step 2: TD-TC-013643.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5567507029481916",
      "CardDiscretionaryBlockData": "2804",  // INFO: the wire message sends AccountNumber '=' this value: 5567507029481916=2804
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "136431",
      "ApprovalNumber": "YOK3WH",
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

<details><summary>Test data - actual, step 3: TD-TC-013643.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "PGMTWWV5",
      "SoftwareVersion": "00RJI6EV",
      "FirmwareVersion": "V08I9NK7",
      "SequenceNumber": "136432",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-013643.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "PGMTWWV5",
      "SoftwareVersion": "00RJI6EV",
      "FirmwareVersion": "V08I9NK7",
      "SequenceNumber": "136432",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-013659"></a>

### TC-013659 (BR4_TS10_TC12) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3080` (POS Authorization Only), expected Response Code `2`; step 2 sends `0080` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 285](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) · **Every field against ATL105:** [Result_MD_Folder/TC-013659.md](Result_MD_Folder/TC-013659.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3080` | [TD-TC-013659.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013659.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-013659.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-013659.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013659.step1.auth-only.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=07B00AC3178BD529, 9F36=023B, 9F37=7A205B52, 95=8000008000` | [TD-TC-013659.step1.auth-only.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L85) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-013659.step1.auth-only.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L85) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `GZQF8RY3, N6PYF6PF, Q5W68JL5` | [TD-TC-013659.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013659.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L9), [TD-TC-013659.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-013659.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `FL  ` | [TD-TC-013659.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533169074312420 / 2810` | [TD-TC-013659.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json#L14), [TD-TC-013659.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533169074312420=2810. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-013659.step1.auth-only.json (click to expand)</summary>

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
        "TransactionType": "3",
        "CardType": "080"
      },
      "AccountNumber": "5533169074312420",
      "CardDiscretionaryBlockData": "28102010981136393612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "136591",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260807B00AC3178BD5299F2701809F3303E0F0C89F34035E03029F3501229F3602023B9F37047A205B529F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013659.step1.auth-only.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E.
        "TransactionType": "3",
        "CardType": "080"
      },
      "AccountNumber": "5533169074312420",
      "CardDiscretionaryBlockData": "28102010981136393612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "136591",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260807B00AC3178BD5299F2701809F3303E0F0C89F34035E03029F3501229F3602023B9F37047A205B529F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-013659.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5533169074312420",
      "CardDiscretionaryBlockData": "2810",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "136591",
      "ApprovalNumber": "SF8H4M",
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

<details open><summary>Test data - expected, step 2: TD-TC-013659.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5533169074312420",
      "CardDiscretionaryBlockData": "2810",  // INFO: the wire message sends AccountNumber '=' this value: 5533169074312420=2810
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "136591",
      "ApprovalNumber": "SF8H4M",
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

<details><summary>Test data - actual, step 3: TD-TC-013659.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "GZQF8RY3",
      "SoftwareVersion": "N6PYF6PF",
      "FirmwareVersion": "Q5W68JL5",
      "SequenceNumber": "136592",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-013659.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "GZQF8RY3",
      "SoftwareVersion": "N6PYF6PF",
      "FirmwareVersion": "Q5W68JL5",
      "SequenceNumber": "136592",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-013460"></a>

### TC-013460 (BR4_TS3_TC35) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C080` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 108](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108) · **Every field against ATL105:** [Result_MD_Folder/TC-013460.md](Result_MD_Folder/TC-013460.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C080` | [TD-TC-013460.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '080' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 108](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| Q-03 | The quote cited for p.522 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.522: "080 MasterCard fleet - Card Type Description: FLEET"` | test case record [test_cases.jsonl line 108](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013460.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-013460.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560845251147012 / 2906` | [TD-TC-013460.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json#L14), [TD-TC-013460.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560845251147012=2906. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-013460.json (click to expand)</summary>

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
        "CardType": "080"
      },
      "AccountNumber": "5560845251147012",
      "CardDiscretionaryBlockData": "2906",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "134601",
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

<details open><summary>Test data - expected, step 1: TD-TC-013460.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '080' = see Appendix E.
        "TransactionType": "C",
        "CardType": "080"
      },
      "AccountNumber": "5560845251147012",
      "CardDiscretionaryBlockData": "2906",  // INFO: the wire message sends AccountNumber '=' this value: 5560845251147012=2906
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "134601",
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

<a id="tc-013349"></a>

### TC-013349 (BR4_TS1_TC6) - Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved. **What the test does:** step 1 sends `0080` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-013349.md](Result_MD_Folder/TC-013349.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013349.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013349.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=D4E068DE7EE7858E, 9F36=AD1D, 9F37=F85F3D67, 95=8000008000` | [TD-TC-013349.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json#L85) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013349.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-013349.json (click to expand)</summary>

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
        "CardType": "080"
      },
      "AccountNumber": "5532433406782846",
      "CardDiscretionaryBlockData": "29122011918773546812",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133491",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D4E068DE7EE7858E9F2701809F3303E0F0C89F34035E03029F3501229F3602AD1D9F3704F85F3D679F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013349.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5532433406782846",
      "CardDiscretionaryBlockData": "29122011918773546812",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133491",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D4E068DE7EE7858E9F2701809F3303E0F0C89F34035E03029F3501229F3602AD1D9F3704F85F3D679F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-013377"></a>

### TC-013377 (BR4_TS1_TC34) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0080` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L29) · **Every field against ATL105:** [Result_MD_Folder/TC-013377.md](Result_MD_Folder/TC-013377.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013377.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-013377.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013377.step1.purchase.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=885711DDD88A6CBC, 9F36=71DE, 9F37=AD85BBA0, 95=8000008000` | [TD-TC-013377.step1.purchase.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json#L85) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `E5KR90P9, DXK6F49O, 9OGNY0QU` | [TD-TC-013377.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013377.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-013377.step1.purchase.json (click to expand)</summary>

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
        "CardType": "080"
      },
      "AccountNumber": "5560959619588161",
      "CardDiscretionaryBlockData": "28102013944428791412",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133771",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601129C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608885711DDD88A6CBC9F2701809F3303E0F0C89F34035E03029F3501229F360271DE9F3704AD85BBA09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013377.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560959619588161",
      "CardDiscretionaryBlockData": "28102013944428791412",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133771",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601129C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608885711DDD88A6CBC9F2701809F3303E0F0C89F34035E03029F3501229F360271DE9F3704AD85BBA09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-013377.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "E5KR90P9",
      "SoftwareVersion": "DXK6F49O",
      "FirmwareVersion": "9OGNY0QU",
      "SequenceNumber": "133772",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "FL  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-013377.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "E5KR90P9",
      "SoftwareVersion": "DXK6F49O",
      "FirmwareVersion": "9OGNY0QU",
      "SequenceNumber": "133772",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "FL  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-013461"></a>

### TC-013461 (BR4_TS3_TC36) - Happy path: Cancellation as described on p.85 (support to confirm)

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved. **What the test does:** step 1 sends `S080` (Cancellation), expected Response Code 0/2.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 109](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109) · **Every field against ATL105:** [Result_MD_Folder/TC-013461.md](Result_MD_Folder/TC-013461.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `S080` | [TD-TC-013461.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'S' = Cancellation; Card Type '080' = see Appendix E. |
| D-11 | Approval Number is empty | Test data defect | `(empty)` | [TD-TC-013461.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Populate Approval Number. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 109](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013461.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564556257447704 / 2705` | [TD-TC-013461.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L14), [TD-TC-013461.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564556257447704=2705. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-013461.json (click to expand)</summary>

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
        "TransactionType": "S",
        "CardType": "080"
      },
      "AccountNumber": "5564556257447704",
      "CardDiscretionaryBlockData": "2705",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "134611",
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

<details open><summary>Test data - expected, step 1: TD-TC-013461.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type 'S' = Cancellation; Card Type '080' = see Appendix E.
        "TransactionType": "S",
        "CardType": "080"
      },
      "AccountNumber": "5564556257447704",
      "CardDiscretionaryBlockData": "2705",  // INFO: the wire message sends AccountNumber '=' this value: 5564556257447704=2705
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "134611",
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

<a id="tc-013595"></a>

### TC-013595 (BR4_TS7_TC28) - Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved. **What the test does:** step 1 sends `0080` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 225](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L225) · **Every field against ATL105:** [Result_MD_Folder/TC-013595.md](Result_MD_Folder/TC-013595.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013595.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049, 056` | [TD-TC-013595.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json#L58) → `Variable Information Data Segment` | Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013595.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0327` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-013595.json (click to expand)</summary>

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
        "CardType": "080"
      },
      "AccountNumber": "5560893600980923",
      "CardDiscretionaryBlockData": "0327",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "135951",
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

<details open><summary>Test data - expected, step 1: TD-TC-013595.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560893600980923",
      "CardDiscretionaryBlockData": "0327",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "135951",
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

<a id="tc-013890"></a>

### TC-013890 (BR4_TS178_TC1) - Vehicle Number exactly at its documented maximum length (10 bytes) is accepted

**Test name:** BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Vehicle Number exactly at its documented maximum length (10 bytes) is accepted → approved. **What the test does:** step 1 sends `5080` (Customer-activated Authorization Only), expected Response Code `2`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511) · **Every field against ATL105:** [Result_MD_Folder/TC-013890.md](Result_MD_Folder/TC-013890.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `5080` | [TD-TC-013890.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '5' = Customer-activated Authorization Only; Card Type '080' = see Appendix E. |
| D-15 | Vehicle Number is not at its documented maximum length | Test data defect | `0042` | [TD-TC-013890.json line 31](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L31) → `Fleet Data Segment → VehicleNumber` | A valid Vehicle Number of exactly 10 characters, or drop the test if no such value can be approved. |
| Q-03 | The quote cited for p.421 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.421: "Vehicle Number: N max 10"` | test case record [test_cases.jsonl line 511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013890.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=D084B656FFC0AD8E, 9F36=6357, 9F37=CEB69773, 95=8000008000` | [TD-TC-013890.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L85) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `VZ15598162001` | [TD-TC-013890.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-013890.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "090",
      "InformationByte": "0",
      "TerminalIdentifier": "VZ15598162001",
      "PromptCode": {
        "TransactionType": "5",
        "CardType": "080"
      },
      "AccountNumber": "5565270928211932",
      "CardDiscretionaryBlockData": "31102013018156288512",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "138901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601219C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D084B656FFC0AD8E9F2701809F3303E0F0C89F34035E03029F3501229F360263579F3704CEB697739F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013890.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "090",  // I-01: recalculate: 077 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '5' = Customer-activated Authorization Only; Card Type '080' = see Appendix E.
        "TransactionType": "5",
        "CardType": "080"
      },
      "AccountNumber": "5565270928211932",
      "CardDiscretionaryBlockData": "31102013018156288512",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "138901",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",  // D-15: A valid Vehicle Number of exactly 10 characters, or drop the test if no such value can be approved.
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601219C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D084B656FFC0AD8E9F2701809F3303E0F0C89F34035E03029F3501229F360263579F3704CEB697739F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-013378"></a>

### TC-013378 (BR4_TS1_TC35) - Interaction (pairwise): Purchase/Capture on a POS terminal with online pin

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved. **What the test does:** step 1 sends `0080` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L30) · **Every field against ATL105:** [Result_MD_Folder/TC-013378.md](Result_MD_Folder/TC-013378.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0080` | [TD-TC-013378.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013378.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=2ABC1F08CEF7772E, 9F36=EF82, 9F37=D3EB2878, 95=8000048000` | [TD-TC-013378.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L85) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013378.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `FC54B7E75313E247E4580DD55A5272545BDC` | [TD-TC-013378.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-013378.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5532433406782846",
      "CardDiscretionaryBlockData": "29122011918773546812",
      "EncryptedPINBlockData": "FC54B7E75313E247E4580DD55A5272545BDC",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133781",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000480009A032601069C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082ABC1F08CEF7772E9F2701809F3303E0F0C89F34034203009F3501229F3602EF829F3704D3EB28789F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013378.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5532433406782846",
      "CardDiscretionaryBlockData": "29122011918773546812",
      "EncryptedPINBlockData": "FC54B7E75313E247E4580DD55A5272545BDC",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133781",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000480009A032601069C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082ABC1F08CEF7772E9F2701809F3303E0F0C89F34034203009F3501229F3602EF829F3704D3EB28789F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-013745"></a>

### TC-013745 (BR4_TS17_TC5) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7080` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 371](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371) · **Every field against ATL105:** [Result_MD_Folder/TC-013745.md](Result_MD_Folder/TC-013745.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7080` | [TD-TC-013745.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '080' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-013745.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 371](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013745.step1.return.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=BD0DE31486079819, 9F36=A952, 9F37=4E50A91E, 95=8000008000` | [TD-TC-013745.step1.return.json line 85](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json#L85) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `ME69M88T, 0YF13HWV, YMPIODXE` | [TD-TC-013745.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013745.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-013745.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-013745.step1.return.json (click to expand)</summary>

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
        "TransactionType": "7",
        "CardType": "080"
      },
      "AccountNumber": "5533667136336923",
      "CardDiscretionaryBlockData": "31062012973675440612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "137451",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BD0DE314860798199F2701809F3303E0F0C89F34035E03029F3501229F3602A9529F37044E50A91E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013745.step1.return.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '080' = see Appendix E.
        "TransactionType": "7",
        "CardType": "080"
      },
      "AccountNumber": "5533667136336923",
      "CardDiscretionaryBlockData": "31062012973675440612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "137451",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BD0DE314860798199F2701809F3303E0F0C89F34035E03029F3501229F3602A9529F37044E50A91E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-013745.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "ME69M88T",
      "SoftwareVersion": "0YF13HWV",
      "FirmwareVersion": "YMPIODXE",
      "SequenceNumber": "137452",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-013745.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "ME69M88T",
      "SoftwareVersion": "0YF13HWV",
      "FirmwareVersion": "YMPIODXE",
      "SequenceNumber": "137452",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-013508](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149) and read the test name and objective, then open [TD-TC-013508.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0927`; expected: `CardDiscretionaryBlockData` = `2709` - the expiry as YYMM (the original's MMYY `0927` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-013508](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149) and read the test name and objective, then open [TD-TC-013508.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0080`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
3. **Card read from the chip or stripe, but the card data is only an MMYY expiry** - open [TC-013902](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) and read the test name and objective, then open [TD-TC-013902.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0728`; expected: `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.
4. **Totals Request does not match the transactions of the flow** - open [TC-013643](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) and read the test name and objective, then open [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
5. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-013881](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) and read the test name and objective, then open test case record [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) → `test_objective`: actual `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.590 requires it`; expected Response Code `1`; `spec_basis[0]` = p.590: "Installment payment indicator must be submitted in Data Segment 111, Table ID 013 (Special Payments Indicator Information) with valid value "I" (Installment payment)."; expected: Remove the test or rewrite it around a rule ATL105 states.
6. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-013508](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149) and read the test name and objective, then open [TD-TC-013508.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json#L9), [TD-TC-013508.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
7. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-013643](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) and read the test name and objective, then open [TD-TC-013643.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3080`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E.
8. **Positive boundary test: the value is not at the documented limit or is not a valid value** - open [TC-013890](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511) and read the test name and objective, then open [TD-TC-013890.json line 31](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L31) → `Fleet Data Segment → VehicleNumber`: actual `0042`; expected: A valid Vehicle Number of exactly 10 characters, or drop the test if no such value can be approved.
9. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-013882](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) and read the test name and objective, then open [TD-TC-013882.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
10. **EMV chip data is generated, not captured from a card or simulator** - open [TC-013361](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-013361.step1.purchase.json line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json#L82) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
11. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-013881](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0627`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
12. **Other points to confirm** - open [TC-013643](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) and read the test name and objective, then open TD-TC-013643.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
13. **Totals Request device versions are generated placeholders** - open [TC-013643](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) and read the test name and objective, then open [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → `Totals Data Segment`: actual `PGMTWWV5, 00RJI6EV, V08I9NK7`; expected: Use the versions of the certified device that runs the test.
14. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-013643](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) and read the test name and objective, then open [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → `Totals Data Segment`: actual `FL  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
15. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-013461](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109) and read the test name and objective, then open test case record [test_cases.jsonl line 109](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109) → `expected_response.response_code (step 1)`: actual `expected_response.response_code (step 1)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
16. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-013378](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L30) and read the test name and objective, then open [TD-TC-013378.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData`: actual `FC54B7E75313E247E4580DD55A5272545BDC`; expected: Client to supply the value; recalculate the segment length when it is filled in.
17. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-013745](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371) and read the test name and objective, then open [TD-TC-013745.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
18. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-013881](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) and read the test name and objective, then open test case record [test_cases.jsonl line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) → `spec_basis[9]`: actual `spec_basis[9]` = p.148: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions."; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**18 defects in 17 of the 17 test cases; 8 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 2 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 2 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 8 test case(s) (also in 27-11 (3 test cases)).
- Card read from the chip or stripe, but the card data is only an MMYY expiry - 2 test case(s) (also in 27-11 (4 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 16 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 9 test case(s) (also in 27-11 (11 test cases)).
- Positive boundary test: the value is not at the documented limit or is not a valid value - 1 test case(s) (new in this run (0 test cases in 27-11)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (10); Expiry format for stored credentials (entry mode 10) not stated (2); Other points to confirm (2); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (2); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (1); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (7).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 45 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 141 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | 2 | ELEM-A-RULE-010, ELEM-A-RULE-036 | VARINFO-RULE-013, ELEM-A-RULE-012 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 16 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 3 | - | SEG-RULE-061, SEG-RULE-043 | - |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | 1 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| I-01 | Terminal Identifier is a generated placeholder | 557 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 414 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | 1 | - | - | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 27 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 176 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 115 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 40 | - | SEG-RULE-055, SEG-RULE-056 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 58 | - | SEG-RULE-073, SEG-RULE-002 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 47 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-05 | Other points to confirm | 32 | - | - | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 8 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 8 | - | CODE-RULE-052 | - |
| Q-01 | Quote not found in ATL105 or missing (generator note or other text cited as ATL105) | 2 | - | - | - |
| Q-02 | Quote is on a different page than cited | 6 | - | - | - |
| Q-03 | Quote is not word-for-word | 55 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"
- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (810), 101 (807), 102 (810), 105 (40), 111 (811), 130 (177). Appendix I tables sent in Segment 111: 003 (10), 004 (2), 005 (811), 006 (8), 007 (27), 014 (8), 017 (1), 018 (8), 028 (3), 029 (3), 030 (260), 031 (811), 032 (84), 039 (8), 040 (10), 041 (8), 042 (8), 049 (83), 056 (84), 060 (8), 072 (3), 073 (8), 082 (8).

12 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 102
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [new in v2026-5]: "Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81" - about segment 102
- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [updated in v2026-5]: "Visa Fleet EMV 2.0 or MasterCard Enhanced Fleet EMV + I-049/18 = 2/3 + network returns → Table 034 (≤32); I-049/18 = 0/1 or absent → not returned (updated v2026-5) pK-26" - about info table I-049
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [updated in v2026-5]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent (updated v2026-5) pK-31" - about info table I-049
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-057** (compendium p.264; spec pK-30, pI-78–pI-79) [new in v2026-5]: "Table 038 received → merchant retains TLID and sends it in I-072 on subsequent MasterCard/Maestro txns (new v2026-5) pK-30, pI-78–pI-79" - about info table I-072
- **VARINFO-RULE-184** (compendium p.262; spec pI-78–pI-79) [new in v2026-5]: "Subsequent MasterCard/Maestro txn whose original response contained K-038 → Table 072 carries the retained TLID (ans, ≤22, special characters allowed) (new v2026-5) pI-78–pI-79" - about info table I-072

Also new or updated, but about other card brands or networks only (not checked for a MasterCard Fleet run): VARINFO-RULE-195, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `mastercard_fleet:main:20261130-170734-afc341` - 31 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: NEEDS_SME 14 · COMPLIANT 6 · CONFIRMED 6 · REJECTED 5. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `a3d5cf63` | **NEEDS_SME** | TC-013349 | NONE | Segment 102 -> non-fuel product; Segment 111 -> Table 078 sub-table 14 | `Segment 102 ProductCode=400 UnitofMeasure=U; Table 078 (absent); no Enhanced Fleet segment` | BUYPASS-confirmed whether this request must carry the non-fuel measurement code in Table 078 sub-table 14 | ELEM-B-RULE-140 | medium | Worklist main A1: Opened TD-TC-013349.json and its sidecar. Segment 102 carries product 400 (General merchandise, a non-fuel product) and no Table 078. The rule says where the non-fuel measurement code is carried, especially for MasterCard Enhanced Fleet EMV, but this request is not an Enhanced Flee | copilot |
| 2 | `079cbafb` | **COMPLIANT** | TC-013349 | NONE | Segment 111 -> Table 078 | `(absent); ProductCode=400` | Table 078 constraints apply when Table 078 is sent | VARINFO-RULE-188 | high | Worklist main A2: Opened TD-TC-013349.json and its sidecar; tables sent: 005, 031, 030, not 078. The rule constrains Table 078 when it is sent and does not require inventing it for this request. | copilot |
| 3 | `7a7f8583` | **COMPLIANT** | TC-013349 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A3: Opened TD-TC-013349.json and its sidecar. The test case is a Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information (BR4_TS1_TC6), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 4 | `017abc91` | **COMPLIANT** | TC-013365 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A4: Opened TD-TC-013365.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 5 | `f5227b49` | **NEEDS_SME** | TC-013367 | NONE | Segment 111 -> Table 082 | `3980; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A5: Opened TD-TC-013367.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 6 | `e1065ae0` | **COMPLIANT** | TC-013367 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 3980` | Optional for MasterCard Fleet; presence or absence alone is not a defect | VARINFO-RULE-197 | high | Worklist main A6: Opened TD-TC-013367.json and its sidecar. This verdict checks the optionality of Table 082 for MasterCard Fleet only, not the execution-time uniqueness of an awaited transaction number. | copilot |
| 7 | `7b0db011` | **NEEDS_SME** | TC-013383 | NONE | Request I-049/18; response K-034 | `I-049=071Y; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A7: Opened TD-TC-013383.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `1f022904` | **NEEDS_SME** | TC-013383 | NONE | Request I-049/22; response K-038 | `I-049=071Y; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A8: Opened TD-TC-013383.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `d0f11727` | **NEEDS_SME** | TC-013383 | NONE | Request I-049/26; response K-039 | `I-049=071Y; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A9: Opened TD-TC-013383.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `5ff36176` | **NEEDS_SME** | TC-013383 | NONE | Request I-049/27; response K-045 | `I-049=071Y; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A10: Opened TD-TC-013383.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `e8b666a0` | **COMPLIANT** | TC-013422 | NONE | Step 2 Segment 111 -> Table 072 | `5GTJF7MQILJ4UAOJ3HYJ5E (22 characters); runtime_link to the step 1 response` | Retain the original response TLID in the subsequent request | ADDINFO-RULE-057 | high | Worklist main A11: Opened TD-TC-013422.step1.purchase.json and TD-TC-013422.step2.reversal.json with both sidecars. Step 1 requests I-049/22=Y; step 2 carries a 22-character Table 072 and the sidecar links it to the step 1 response. This checks the declared wiring, not an executed host response. | copilot |
| 12 | `9fefba90` | **COMPLIANT** | TC-013422 | NONE | Step 2 Segment 111 -> Table 072 | `5GTJF7MQILJ4UAOJ3HYJ5E (22 characters); runtime_link to the step 1 response` | Retain the original response TLID in the subsequent request | VARINFO-RULE-184 | high | Worklist main A12: Opened TD-TC-013422.step1.purchase.json and TD-TC-013422.step2.reversal.json with both sidecars. Step 1 requests I-049/22=Y; step 2 carries a 22-character Table 072 and the sidecar links it to the step 1 response. This checks the declared wiring, not an executed host response. | copilot |
| 13 | `d6e8b6ce` | **NEEDS_SME** | TC-013508 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0927 (step 1 keyed MMYY 0927; Table 005=011)` | BUYPASS-confirmed follow-on card data format for MasterCard Fleet (if YYMM as for credit, debit and stored value: 2709) | - | medium | Worklist main C1: Opened TD-TC-013508.step1.purchase.json and TD-TC-013508.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0927) and repeats 0927, which read in the storage format YYMM is month 27 - not a valid month. ATL105 states the YYMM f | copilot |
| 14 | `0ecdb8c2` | **REJECTED** | TC-013361 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0080 (card type 080)` | An Appendix E-2b financial card type of the fleet card family (080 is listed as '080 MasterCard® fleet Fleet'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-013361.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a MasterCard Fleet test and Appendix E-2b lists 080 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive | copilot |
| 15 | `efc185c1` | **NEEDS_SME** | TC-013902 | D-13 (FIELD_12) | Step 1 Segment 100 -> CardDiscretionaryBlockData | `0728; first Segment 111 table indicator '' (deliberately broken)` | Resolve the card-data layout against the actual source card data | ELEM-A-RULE-010 | medium | Worklist main C3: Opened TD-TC-013902.json (line 15) and the sidecar. The negative objective is 'Required field Variable Information Indicator sent empty', so the entry-mode table's indicator is the deliberate violation and the entry mode cannot be read from it. The basis rules describe Track 2 pars | copilot |
| 16 | `d02c3f91` | **CONFIRMED** | TC-013643 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `FL count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C4: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 17 | `83f22c36` | **NEEDS_SME** | TC-013460 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) -> de` | BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for MasterCard Fleet? | - | medium | Worklist main C5: Opened TD-TC-013460.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of MasterCard Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the tra | copilot |
| 18 | `735f1153` | **REJECTED** | TC-013883 | C-03 (READY_WITH_PLACEHOLDER) | Test case status vs Segment 100 -> TerminalIdentifier | `status ready; TerminalIdentifier AAAAAAAAAAAAAAAAAAAAAAA` | No change: the terminal is an environment value or the deliberate violation of the test | - | high | Worklist main C6: Opened the definition, TD-TC-013883.json and the sidecar. The negative objective is 'Terminal Identifier one byte over its documented maximum length (22)': the Terminal Identifier 'AAAAAAAAAAAAAAAAAAAAAAA' is the intentionally malformed value under test, not a generated valid termi | copilot |
| 19 | `abd43ccc` | **REJECTED** | TC-013349 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0080 (card type 080)` | An Appendix E-2b financial card type of the fleet card family (080 is listed as '080 MasterCard® fleet Fleet'); not 020 Credit | - | high | Worklist main C7: Opened TD-TC-013349.json. The validator expects card type 020 (Credit) on every request, but this is a MasterCard Fleet test and Appendix E-2b lists 080 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this netwo | copilot |
| 20 | `96435e97` | **CONFIRMED** | TC-013890 | D-15 (X_BOUNDARY_NOT_AT_LIMIT) | Segment 100 -> VehicleNumber | `0042 (4 characters)` | A valid value of exactly 10 characters | - | high | Worklist main C8: Opened TD-TC-013890.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 10, but the file sends 4 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. | copilot |
| 21 | `799dd121` | **REJECTED** | TC-013882 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C9: Opened TD-TC-013882.json. The negative objective (Required field Terminal Identifier omitted) does not set a different terminal; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 22 | `b2c226ae` | **NEEDS_SME** | TC-013461 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C10: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-013461.json. | copilot |
| 23 | `8b07ab9a` | **NEEDS_SME** | TC-013595 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0327` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C11: Opened TD-TC-013595.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 24 | `cecff28c` | **NEEDS_SME** | TC-013643 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C12: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-013643.step1.auth-only.json, TD-TC-013643.step2.complet | copilot |
| 25 | `3cb19dc2` | **NEEDS_SME** | TC-013643 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `FL  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C13: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-013643.step1.au | copilot |
| 26 | `f92ab5d9` | **NEEDS_SME** | TC-013745 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C14: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-013745.step1.return.json, TD-TC-013745.step2.totals.json. | copilot |
| 27 | `dc260f1e` | **CONFIRMED** | TC-013646 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5146332580488139` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-013646.step1.auth-only.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not | copilot |
| 28 | `42669245` | **CONFIRMED** | TC-013378 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> EncryptedPINBlockData | `FC54B7E75313E247E4580DD55A5272545BDC` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-013378.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 29 | `2de24d58` | **CONFIRMED** | TC-013881 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P3 (TABLE_030_MISSING, not in the worklist): opened TD-TC-013881.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.590 requires i | copilot |
| 30 | `274d4bdb` | **REJECTED** | TC-013377 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'FL'` | 'FL' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P11 (FIELD_105_13, not in the worklist): opened TD-TC-013377.step1.purchase.json, TD-TC-013377.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC buc | copilot |
| 31 | `73d67732` | **CONFIRMED** | TC-013595 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 049 sub-table 02 | `Table 005=101, 032=08001C, 049=071Y; 049/02 absent` | Table 049 sub-table 02 present with M or C | VARINFO-RULE-098 | high | Additional review of easy-read card P13 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-013595.json and its sidecar. Entry mode 10 and Table 032/08=C identify a subsequent credential-on-file transaction, but Table 049 does not carry the required Transaction Initiation Indicator. | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 1]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code"
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [result 2]: "every product code in 078 also present in Product Code Data Segment 102"
- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 3]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 4]: "Table 032 sub-table 11 → Reserved"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 5]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 6]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 7]: "I-049/18 = 0/1 or absent → not returned"
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [result 8]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 9]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 10]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ADDINFO-RULE-057** (compendium p.264; spec pK-30, pI-78–pI-79) [result 11]: "merchant retains TLID and sends it in I-072 on subsequent MasterCard/Maestro txns"
- **VARINFO-RULE-184** (compendium p.262; spec pI-78–pI-79) [result 12]: "Table 072 carries the retained TLID (ans, ≤22, special characters allowed)"
- **ATL105 2026-3, PDF p.92** [result 13]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **compendium p.275** [result 14]: "080 MasterCard® fleet Fleet"
- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31) [result 15]: "Track 2 swipe → data between sentinels split at ="
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 16]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.121** [result 17]: "Please refer to the most recent version of the following documents for fleet card processing requirements"
- **compendium p.275** [result 19]: "080 MasterCard® fleet Fleet"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 23]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 25]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 26]: "Merchandise Return +count/−amount"
- **VARINFO-RULE-044** (compendium p.258; spec pI-19) [result 29]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars"
- **ATL105 2026-3, PDF p.69** [result 30]: "FL Fleet"
- **VARINFO-RULE-098** (compendium p.260; spec pI-40) [result 31]: "All subsequent COF txns → 049/02 present (M or C)"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,776 files with their SHA-256; 1,776 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl) | `2841dfd147fe8bbb…` | yes |
| [test_data/TD-TC-013508.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json) | `43fd12a171c6853a…` | yes |
| [test_data/TD-TC-013508.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json) | `703b2f4682d45040…` | yes |
| [test_data/TD-TC-013542.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step1.purchase.json) | `8b2a96dcd59e85b7…` | yes |
| [test_data/TD-TC-013542.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json) | `482d740f289b6c3e…` | yes |
| [test_data/TD-TC-013361.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json) | `1ff927f2c98c72a7…` | yes |
| [test_data/TD-TC-013361.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json) | `a42862676d6e1549…` | yes |
| [test_data/TD-TC-013881.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json) | `c3f5d6621aebbd4d…` | yes |
| [test_data/TD-TC-013882.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json) | `ca6fbb93b51a8296…` | yes |
| [test_data/TD-TC-013902.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json) | `f03e54f91dae71ed…` | yes |
| [test_data/TD-TC-013903.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json) | `847c6d2e179deab9…` | yes |
| [test_data/TD-TC-013643.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json) | `91b294045deb08b6…` | yes |
| [test_data/TD-TC-013643.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json) | `6c1786f6bb061268…` | yes |
| [test_data/TD-TC-013643.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) | `fcd432e8390c882c…` | yes |
| [test_data/TD-TC-013659.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json) | `42eca533757fa994…` | yes |
| [test_data/TD-TC-013659.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json) | `bbf58bb80e607592…` | yes |
| [test_data/TD-TC-013659.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) | `0d165827a69022c4…` | yes |
| [test_data/TD-TC-013460.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013460.json) | `81589030a1114e89…` | yes |
| [test_data/TD-TC-013349.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json) | `c081820fa572ddec…` | yes |
| [test_data/TD-TC-013377.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json) | `0223be79ad745033…` | yes |
| [test_data/TD-TC-013377.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json) | `1f5ba979ef4ec34c…` | yes |
| [test_data/TD-TC-013461.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json) | `d3d032198f61c9c6…` | yes |
| [test_data/TD-TC-013595.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json) | `0c465518c04c2839…` | yes |
| [test_data/TD-TC-013890.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json) | `a1a51b2b292f1c75…` | yes |
| [test_data/TD-TC-013378.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json) | `c22e8c80d8460d2d…` | yes |
| [test_data/TD-TC-013745.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step1.return.json) | `37e3167314b71ee1…` | yes |
| [test_data/TD-TC-013745.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json) | `a2cd17df9fe7e112…` | yes |

The other 825 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-013508.md](Result_MD_Folder/TC-013508.md) | BR4_TS5_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013542.md](Result_MD_Folder/TC-013542.md) | BR4_TS6_TC9: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013361.md](Result_MD_Folder/TC-013361.md) | BR4_TS1_TC18: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013881.md](Result_MD_Folder/TC-013881.md) | BR4_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013882.md](Result_MD_Folder/TC-013882.md) | BR4_TS11_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013902.md](Result_MD_Folder/TC-013902.md) | BR4_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013903.md](Result_MD_Folder/TC-013903.md) | BR4_TS18_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013643.md](Result_MD_Folder/TC-013643.md) | BR4_TS9_TC14: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013659.md](Result_MD_Folder/TC-013659.md) | BR4_TS10_TC12: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013460.md](Result_MD_Folder/TC-013460.md) | BR4_TS3_TC35: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013349.md](Result_MD_Folder/TC-013349.md) | BR4_TS1_TC6: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013377.md](Result_MD_Folder/TC-013377.md) | BR4_TS1_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013461.md](Result_MD_Folder/TC-013461.md) | BR4_TS3_TC36: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013595.md](Result_MD_Folder/TC-013595.md) | BR4_TS7_TC28: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013890.md](Result_MD_Folder/TC-013890.md) | BR4_TS178_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013378.md](Result_MD_Folder/TC-013378.md) | BR4_TS1_TC35: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013745.md](Result_MD_Folder/TC-013745.md) | BR4_TS17_TC5: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-013508-Manual-Validation.md](Manual%20Validation/TC-013508-Manual-Validation.md) | BR4_TS5_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-013542-Manual-Validation.md](Manual%20Validation/TC-013542-Manual-Validation.md) | BR4_TS6_TC9: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-013361-Manual-Validation.md](Manual%20Validation/TC-013361-Manual-Validation.md) | BR4_TS1_TC18: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-013881-Manual-Validation.md](Manual%20Validation/TC-013881-Manual-Validation.md) | BR4_TS7_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-013882-Manual-Validation.md](Manual%20Validation/TC-013882-Manual-Validation.md) | BR4_TS11_TC1: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\mastercard_fleet --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\mastercard_fleet" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 559 test cases of the run; this sheet covers the test cases above.

