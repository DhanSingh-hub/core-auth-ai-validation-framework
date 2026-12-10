# COMDATA Fleet Fleet run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md](COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `comdata_fleet_fleet` (main run, 368 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [comdata_fleet_fleet](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-0bb9c86c01` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-025125](#tc-025125), [TC-025159](#tc-025159), [TC-025051](#tc-025051), [TC-025193](#tc-025193), [TC-025419](#tc-025419), [TC-025421](#tc-025421), [TC-025264](#tc-025264), [TC-025282](#tc-025282), [TC-025077](#tc-025077), [TC-025430](#tc-025430), [TC-025038](#tc-025038), [TC-025069](#tc-025069), [TC-025181](#tc-025181), [TC-025052](#tc-025052), [TC-025057](#tc-025057) |
| AI result | FAIL 15 |
| Readiness | 15 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (368 test cases, 609 test data files: FAIL 367 · BLOCKED 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `comdata_fleet_fleet:main:20261130-172403-1545dd`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (368 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 12 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 115 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 252 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 59 | **new** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 3 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 94 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 32 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 0 | **fixed** |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 367 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 0 | **fixed** |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 36 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 34 | fewer |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 26 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 52 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 6 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 0 | **fixed** |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 0 | **fixed** |

New in this run: **C-02**, **D-16**. Gone: D-13, I-04, Q-02, Q-04, S-05, S-06.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 75 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 70 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 5 |

## Defects in this sheet

**In the run** = test cases of the whole run (368) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 59 | 3 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 115 | 9 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 12 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d4) | 3 | 2 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [5. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d5) | 367 | 15 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [6. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d6) | 252 | 6 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [7. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d7) | 26 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [8. Expiry format for stored credentials (entry mode 10) not stated](#d8) | 52 | 4 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [9. Totals Request device versions are generated placeholders](#d9) | 36 | 3 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [10. Totals: Authorization Only (AO) bucket after the flow](#d10) | 6 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [11. Expected Response Code not stated for a step, or several codes accepted](#d11) | 94 | 1 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [12. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d12) | 34 | 1 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [13. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d13) | 32 | 4 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (59 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 59 test cases of the run with this defect (click to expand)</summary>

[TC-025125](#tc-025125), [TC-025126](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L77), [TC-025127](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L78), [TC-025128](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L79), [TC-025135](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L84), [TC-025136](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L85), [TC-025137](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L86), [TC-025138](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L87), [TC-025139](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L88), [TC-025140](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L89), [TC-025141](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L90), [TC-025142](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L91), [TC-025159](#tc-025159), [TC-025160](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L106), [TC-025161](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L107), [TC-025162](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L108), [TC-025169](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L113), [TC-025170](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L114), [TC-025171](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L115), [TC-025172](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L116), [TC-025173](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L117), [TC-025174](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L118), [TC-025175](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L119), [TC-025176](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L120), [TC-025193](#tc-025193), [TC-025194](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L135), [TC-025195](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L136), [TC-025196](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L137), [TC-025201](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L141), [TC-025202](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L142), [TC-025203](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L143), [TC-025204](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L144), [TC-025205](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L145), [TC-025206](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L146), [TC-025207](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L147), [TC-025208](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L148), [TC-025288](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L219), [TC-025289](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L220), [TC-025292](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L223), [TC-025294](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L225), [TC-025295](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L226), [TC-025298](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L229), [TC-025299](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L230), [TC-025306](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L236), [TC-025307](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L237), [TC-025310](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L240), [TC-025312](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L242), [TC-025313](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L243), [TC-025316](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L246), [TC-025317](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L247), [TC-025324](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L253), [TC-025325](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L254), [TC-025328](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L257), [TC-025330](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L259), [TC-025331](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L260), [TC-025334](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L263), [TC-025335](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L264), [TC-025394](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L316), [TC-025397](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L319)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025125](#tc-025125) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L76)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025125.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step1.purchase.json), [TD-TC-025125.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json) |
| [TC-025159](#tc-025159) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L105)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025159.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step1.purchase.json), [TD-TC-025159.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json) |
| [TC-025193](#tc-025193) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L134)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025193.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json), [TD-TC-025193.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025125 | 2 | [TD-TC-025125.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1028` | Card Discretionary Block Data is not valid |
| TC-025159 | 2 | [TD-TC-025159.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0428` | Card Discretionary Block Data is not valid |
| TC-025193 | 2 | [TD-TC-025193.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0727` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `2810` - the expiry as YYMM (the original's MMYY `1028` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1028' (October 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2810'; the file repeats '1028', which read as YYMM is month '28' - not a valid month.
- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0428' (April 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2804'; the file repeats '0428', which read as YYMM is month '28' - not a valid month.
- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0727' (July 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2707'; the file repeats '0727', which read as YYMM is month '27' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-025125](#tc-025125), step 2, `TD-TC-025125.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "1028",
// expected
"CardDiscretionaryBlockData": "2810",  // INFO: the wire message sends AccountNumber '=' this value: 5532382818995829=1028; D-16: expiry as YYMM - the original's MMYY 1028 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 9 shown (115 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 115 test cases of the run with this defect (click to expand)</summary>

[TC-025051](#tc-025051), [TC-025052](#tc-025052), [TC-025053](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L14), [TC-025054](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L15), [TC-025063](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L22), [TC-025064](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L23), [TC-025076](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L34), [TC-025077](#tc-025077), [TC-025078](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L36), [TC-025091](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L47), [TC-025092](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L48), [TC-025093](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L49), [TC-025094](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L50), [TC-025103](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L57), [TC-025104](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L58), [TC-025125](#tc-025125), [TC-025126](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L77), [TC-025127](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L78), [TC-025128](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L79), [TC-025137](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L86), [TC-025138](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L87), [TC-025159](#tc-025159), [TC-025160](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L106), [TC-025161](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L107), [TC-025162](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L108), [TC-025171](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L115), [TC-025172](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L116), [TC-025193](#tc-025193), [TC-025194](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L135), [TC-025195](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L136), [TC-025196](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L137), [TC-025203](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L143), [TC-025204](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L144), [TC-025227](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L163), [TC-025228](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L164), [TC-025229](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L165), [TC-025230](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L166), [TC-025239](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L173), [TC-025240](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L174), [TC-025252](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L185), [TC-025253](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L186), [TC-025254](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L187), [TC-025255](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L188), [TC-025262](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L195), [TC-025267](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L199), [TC-025268](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L200), [TC-025270](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L202), [TC-025271](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L203), [TC-025272](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L204), [TC-025273](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L205), [TC-025280](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L212), [TC-025285](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L216), [TC-025286](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L217), [TC-025288](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L219), [TC-025289](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L220), [TC-025290](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L221), [TC-025291](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L222), [TC-025298](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L229), [TC-025303](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L233), [TC-025304](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L234), [TC-025306](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L236), [TC-025307](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L237), [TC-025308](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L238), [TC-025309](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L239), [TC-025316](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L246), [TC-025321](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L250), [TC-025322](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L251), [TC-025324](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L253), [TC-025325](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L254), [TC-025326](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L255), [TC-025327](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L256), [TC-025334](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L263), [TC-025338](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L267), [TC-025339](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L268), [TC-025341](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L270), [TC-025342](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L271), [TC-025343](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L272), [TC-025344](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L273), [TC-025351](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L280), [TC-025356](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L284), [TC-025357](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L285), [TC-025361](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L288), [TC-025365](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L291), [TC-025369](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L294), [TC-025373](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L297), [TC-025376](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L300), [TC-025380](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L303), [TC-025388](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L310), [TC-025389](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L311), [TC-025391](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L313), [TC-025392](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L314), [TC-025394](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L316), [TC-025395](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L317), [TC-025397](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L319), [TC-025398](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L320), [TC-025400](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L322), [TC-025401](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L323), [TC-025404](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L326), [TC-025407](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L329), [TC-025410](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L332), [TC-025413](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L335), [TC-025416](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L338), [TC-025417](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L339), [TC-025418](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L340), [TC-025419](#tc-025419), [TC-025420](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L342), [TC-025421](#tc-025421), [TC-025422](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L344), [TC-025423](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L345), [TC-025424](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L346), [TC-025425](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L347), [TC-025426](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L348), [TC-025427](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L349), [TC-025428](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L350), [TC-025430](#tc-025430)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025125](#tc-025125) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L76)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025125.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step1.purchase.json), [TD-TC-025125.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json) |
| [TC-025159](#tc-025159) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L105)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025159.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step1.purchase.json), [TD-TC-025159.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json) |
| [TC-025051](#tc-025051) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L12)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025051.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step1.purchase.json), [TD-TC-025051.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step2.reversal.json) |
| [TC-025193](#tc-025193) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L134)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025193.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json), [TD-TC-025193.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json) |
| [TC-025419](#tc-025419) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Approval Number one byte over its documented maximum length (6) → declined | Approval Number one byte over its documented maximum length (6) | [TD-TC-025419.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json) |
| [TC-025421](#tc-025421) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-025421.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json) |
| [TC-025077](#tc-025077) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L35)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) -> declined | [TD-TC-025077.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json) |
| [TC-025430](#tc-025430) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.561 requires it | [TD-TC-025430.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json) |
| [TC-025052](#tc-025052) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-025052.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step1.purchase.json), [TD-TC-025052.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025125 | 1 | [TD-TC-025125.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025125 | 2 | [TD-TC-025125.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-025159 | 1 | [TD-TC-025159.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025159 | 2 | [TD-TC-025159.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-025051 | 1 | [TD-TC-025051.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025051 | 2 | [TD-TC-025051.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-025193 | 1 | [TD-TC-025193.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025193 | 1 | [TD-TC-025193.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-025193 | 2 | [TD-TC-025193.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-025193 | 2 | [TD-TC-025193.step2.reversal.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-025419 | 1 | [TD-TC-025419.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json#L10) → `Standard Message Data Segment → PromptCode` | `A001` | Prompt Code is not valid |
| TC-025419 | 1 | [TD-TC-025419.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json#L58) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-025421 | 1 | [TD-TC-025421.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L10) → `Standard Message Data Segment → PromptCode` | `A001` | Prompt Code is not valid |
| TC-025421 | 1 | [TD-TC-025421.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-025421 | 1 | [TD-TC-025421.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-025077 | 1 | [TD-TC-025077.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json#L10) → `Standard Message Data Segment → PromptCode` | `C001` | Prompt Code is not valid |
| TC-025430 | 1 | [TD-TC-025430.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025430 | 1 | [TD-TC-025430.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-025430 | 1 | [TD-TC-025430.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-025052 | 1 | [TD-TC-025052.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025052 | 2 | [TD-TC-025052.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type 'A' = Account Verification; Card Type '001' = see Appendix E.
- 021
- Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.
- Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '001' = see Appendix E.

### Why this is a defect

- '0001' has Card Type '001', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).
- This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).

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
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "A Account Verification Account verification" ([ATL105 text line 29435](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29435))
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." ([ATL105 text line 30379](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30379))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))

**Test data excerpt - [TC-025125](#tc-025125), step 1, `TD-TC-025125.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (12 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 12 test cases of the run with this defect (click to expand)</summary>

[TC-025264](#tc-025264), [TC-025265](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L198), [TC-025282](#tc-025282), [TC-025283](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L215), [TC-025300](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L231), [TC-025301](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L232), [TC-025318](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L248), [TC-025319](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L249), [TC-025336](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L265), [TC-025337](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L266), [TC-025353](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L282), [TC-025354](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L283)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025264](#tc-025264) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-025264.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json), [TD-TC-025264.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json), [TD-TC-025264.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json) |
| [TC-025282](#tc-025282) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L214)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-025282.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step1.auth-only.json), [TD-TC-025282.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json), [TD-TC-025282.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025264 | 3 | [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-025282 | 3 | [TD-TC-025282.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-025264](#tc-025264), step 3, `TD-TC-025264.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d4"></a>

## Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 2 shown (3 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11))

<details><summary>All 3 test cases of the run with this defect (click to expand)</summary>

[TC-025077](#tc-025077), [TC-025418](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L340), [TC-025430](#tc-025430)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025077](#tc-025077) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L35)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) -> declined | [TD-TC-025077.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json) |
| [TC-025430](#tc-025430) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.561 requires it | [TD-TC-025430.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025077 | - | test case record [test_cases.jsonl line 35](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L35) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |
| TC-025430 | - | test case record [test_cases.jsonl line 352](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352) → `test_objective` | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.561 requires it`; expected Response Code `1`; `spec_basis[0]` = p.561: "Indicates suspected fraud in an eCommerce or card not present transaction. It is sent only in a purchase reversal transaction request." | The rule this negative test claims to break is not in ATL105 |

### Expected behavior

- Remove or rewrite the test around a rule ATL105 states.
- Remove the test or rewrite it around a rule ATL105 states.

### Why this is a defect

- ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.
- PDF p.561 (printed Appendix I-12) does not mention Enhanced Fleet Request at all. The test case's own citation for p.561 (spec_basis, ATL105) reads "Indicates suspected fraud in an eCommerce or card not present transaction. It is sent only in a purchase reversal transaction request." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.

**BA explanation:** "A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else."

### Acceptance criteria

- Cite the ATL105 rule the test breaks, word for word on the cited page - or remove the test.
- A 'field sent where the spec forbids it' test names the rule that forbids the field; a 'segment omitted' test uses a scenario where ATL105 requires the segment.
- A regression check fails negative tests whose premise is contradicted by Section 11.1 / 12.x.

**Specification reference (ATL105, word for word):**

- Section 10.1.2 Supported Transaction Types, PDF p.83 (printed 10-4): "The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal" ([ATL105 text line 4095](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4095))
- Section 11.1 Financial Transactions (Data Section No. 3), PDF p.168 (printed 11-5): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." ([ATL105 text line 8009](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L8009))

**Test data excerpt - [TC-025077](#tc-025077), step 1, `TD-TC-025077.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d5"></a>

## Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (367 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 367 test cases of the run with this defect (click to expand)</summary>

[TC-025038](#tc-025038), [TC-025039](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L2), [TC-025040](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L3), [TC-025041](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L4), [TC-025042](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L5), [TC-025043](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L6), [TC-025044](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L7), [TC-025046](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L8), [TC-025047](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L9), [TC-025048](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L10), [TC-025049](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L11), [TC-025051](#tc-025051), [TC-025052](#tc-025052), [TC-025053](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L14), [TC-025054](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L15), [TC-025055](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L16), [TC-025057](#tc-025057), [TC-025058](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L18), [TC-025059](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L19), [TC-025061](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L20), [TC-025062](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L21), [TC-025063](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L22), [TC-025064](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L23), [TC-025065](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L24), [TC-025066](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L25), [TC-025067](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L26), [TC-025068](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L27), [TC-025069](#tc-025069), [TC-025070](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L29), [TC-025071](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L30), [TC-025073](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L31), [TC-025074](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L32), [TC-025075](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L33), [TC-025076](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L34), [TC-025077](#tc-025077), [TC-025078](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L36), [TC-025079](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L37), [TC-025080](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L38), [TC-025081](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L39), [TC-025082](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L40), [TC-025083](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L41), [TC-025084](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L42), [TC-025086](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L43), [TC-025087](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L44), [TC-025088](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L45), [TC-025089](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L46), [TC-025091](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L47), [TC-025092](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L48), [TC-025093](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L49), [TC-025094](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L50), [TC-025095](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L51), [TC-025097](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L52), [TC-025098](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L53), [TC-025099](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L54), [TC-025101](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L55), [TC-025102](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L56), [TC-025103](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L57), [TC-025104](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L58), [TC-025105](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L59), [TC-025106](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L60), [TC-025107](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L61), [TC-025108](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L62), [TC-025109](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L63), [TC-025110](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L64), [TC-025111](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L65), [TC-025113](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L66), [TC-025114](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L67), [TC-025115](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L68), [TC-025116](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L69), [TC-025117](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L70), [TC-025118](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L71), [TC-025120](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L72), [TC-025121](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L73), [TC-025122](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L74), [TC-025123](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L75), [TC-025125](#tc-025125), [TC-025126](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L77), [TC-025127](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L78), [TC-025128](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L79), [TC-025129](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L80), [TC-025131](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L81), [TC-025132](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L82), [TC-025133](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L83), [TC-025135](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L84), [TC-025136](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L85), [TC-025137](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L86), [TC-025138](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L87), [TC-025139](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L88), [TC-025140](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L89), [TC-025141](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L90), [TC-025142](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L91), [TC-025143](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L92), [TC-025144](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L93), [TC-025145](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L94), [TC-025147](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L95), [TC-025148](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L96), [TC-025149](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L97), [TC-025150](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L98), [TC-025151](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L99), [TC-025152](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L100), [TC-025154](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L101), [TC-025155](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L102), [TC-025156](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L103), [TC-025157](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L104), [TC-025159](#tc-025159), [TC-025160](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L106), [TC-025161](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L107), [TC-025162](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L108), [TC-025163](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L109), [TC-025165](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L110), [TC-025166](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L111), [TC-025167](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L112), [TC-025169](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L113), [TC-025170](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L114), [TC-025171](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L115), [TC-025172](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L116), [TC-025173](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L117), [TC-025174](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L118), [TC-025175](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L119), [TC-025176](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L120), [TC-025177](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L121), [TC-025178](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L122), [TC-025179](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L123), [TC-025181](#tc-025181), [TC-025182](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L125), [TC-025183](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L126), [TC-025184](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L127), [TC-025185](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L128), [TC-025186](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L129), [TC-025188](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L130), [TC-025189](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L131), [TC-025190](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L132), [TC-025191](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L133), [TC-025193](#tc-025193), [TC-025194](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L135), [TC-025195](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L136), [TC-025196](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L137), [TC-025197](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L138), [TC-025198](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L139), [TC-025199](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L140), [TC-025201](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L141), [TC-025202](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L142), [TC-025203](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L143), [TC-025204](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L144), [TC-025205](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L145), [TC-025206](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L146), [TC-025207](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L147), [TC-025208](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L148), [TC-025209](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L149), [TC-025210](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L150), [TC-025211](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L151), [TC-025214](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L152), [TC-025215](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L153), [TC-025216](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L154), [TC-025217](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L155), [TC-025218](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L156), [TC-025219](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L157), [TC-025220](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L158), [TC-025222](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L159), [TC-025223](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L160), [TC-025224](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L161), [TC-025225](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L162), [TC-025227](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L163), [TC-025228](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L164), [TC-025229](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L165), [TC-025230](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L166), [TC-025231](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L167), [TC-025233](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L168), [TC-025234](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L169), [TC-025235](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L170), [TC-025237](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L171), [TC-025238](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L172), [TC-025239](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L173), [TC-025240](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L174), [TC-025241](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L175), [TC-025242](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L176), [TC-025243](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L177), [TC-025244](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L178), [TC-025245](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L179), [TC-025246](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L180), [TC-025247](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L181), [TC-025249](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L182), [TC-025250](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L183), [TC-025251](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L184), [TC-025252](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L185), [TC-025253](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L186), [TC-025254](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L187), [TC-025255](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L188), [TC-025256](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L189), [TC-025257](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L190), [TC-025258](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L191), [TC-025259](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L192), [TC-025260](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L193), [TC-025261](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L194), [TC-025262](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L195), [TC-025263](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L196), [TC-025264](#tc-025264), [TC-025265](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L198), [TC-025267](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L199), [TC-025268](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L200), [TC-025269](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L201), [TC-025270](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L202), [TC-025271](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L203), [TC-025272](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L204), [TC-025273](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L205), [TC-025274](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L206), [TC-025275](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L207), [TC-025276](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L208), [TC-025277](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L209), [TC-025278](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L210), [TC-025279](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L211), [TC-025280](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L212), [TC-025281](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L213), [TC-025282](#tc-025282), [TC-025283](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L215), [TC-025285](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L216), [TC-025286](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L217), [TC-025287](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L218), [TC-025288](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L219), [TC-025289](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L220), [TC-025290](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L221), [TC-025291](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L222), [TC-025292](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L223), [TC-025293](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L224), [TC-025294](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L225), [TC-025295](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L226), [TC-025296](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L227), [TC-025297](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L228), [TC-025298](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L229), [TC-025299](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L230), [TC-025300](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L231), [TC-025301](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L232), [TC-025303](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L233), [TC-025304](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L234), [TC-025305](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L235), [TC-025306](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L236), [TC-025307](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L237), [TC-025308](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L238), [TC-025309](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L239), [TC-025310](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L240), [TC-025311](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L241), [TC-025312](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L242), [TC-025313](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L243), [TC-025314](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L244), [TC-025315](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L245), [TC-025316](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L246), [TC-025317](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L247), [TC-025318](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L248), [TC-025319](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L249), [TC-025321](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L250) and 117 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025125](#tc-025125) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L76)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025125.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step1.purchase.json), [TD-TC-025125.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json) |
| [TC-025159](#tc-025159) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L105)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025159.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step1.purchase.json), [TD-TC-025159.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json) |
| [TC-025051](#tc-025051) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L12)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025051.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step1.purchase.json), [TD-TC-025051.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step2.reversal.json) |
| [TC-025193](#tc-025193) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L134)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025193.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json), [TD-TC-025193.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json) |
| [TC-025419](#tc-025419) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Approval Number one byte over its documented maximum length (6) → declined | Approval Number one byte over its documented maximum length (6) | [TD-TC-025419.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json) |
| [TC-025421](#tc-025421) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-025421.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json) |
| [TC-025264](#tc-025264) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-025264.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json), [TD-TC-025264.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json), [TD-TC-025264.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json) |
| [TC-025282](#tc-025282) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L214)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-025282.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step1.auth-only.json), [TD-TC-025282.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json), [TD-TC-025282.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json) |
| [TC-025077](#tc-025077) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L35)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) -> declined | [TD-TC-025077.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json) |
| [TC-025430](#tc-025430) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.561 requires it | [TD-TC-025430.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json) |
| [TC-025038](#tc-025038) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-025038.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step1.purchase.json), [TD-TC-025038.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step2.reversal.json) |
| [TC-025069](#tc-025069) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L28)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-025069.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step1.purchase.json), [TD-TC-025069.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step2.totals.json) |
| + 3 more: [TC-025181](#tc-025181), [TC-025052](#tc-025052), [TC-025057](#tc-025057) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025125 | - | [TD-TC-025125.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step1.purchase.json#L9), [TD-TC-025125.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025159 | - | [TD-TC-025159.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step1.purchase.json#L9), [TD-TC-025159.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025051 | - | [TD-TC-025051.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step1.purchase.json#L9), [TD-TC-025051.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025193 | - | [TD-TC-025193.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json#L9), [TD-TC-025193.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025419 | - | [TD-TC-025419.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025421 | - | [TD-TC-025421.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025264 | - | [TD-TC-025264.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json#L9), [TD-TC-025264.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025282 | - | [TD-TC-025282.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step1.auth-only.json#L9), [TD-TC-025282.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025077 | - | [TD-TC-025077.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025430 | - | [TD-TC-025430.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025038 | - | [TD-TC-025038.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step1.purchase.json#L9), [TD-TC-025038.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025069 | - | [TD-TC-025069.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025181 | - | [TD-TC-025181.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025181.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025052 | - | [TD-TC-025052.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025057 | - | [TD-TC-025057.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025057.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-025125](#tc-025125), step 1, `TD-TC-025125.step1.purchase.json` (selected fields, actual then expected):**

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

**Priority:** High · **Kind:** Test data defect · **Test cases:** 6 shown (252 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 252 test cases of the run with this defect (click to expand)</summary>

[TC-025038](#tc-025038), [TC-025039](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L2), [TC-025040](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L3), [TC-025041](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L4), [TC-025042](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L5), [TC-025043](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L6), [TC-025044](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L7), [TC-025046](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L8), [TC-025047](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L9), [TC-025048](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L10), [TC-025049](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L11), [TC-025055](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L16), [TC-025057](#tc-025057), [TC-025058](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L18), [TC-025059](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L19), [TC-025061](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L20), [TC-025062](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L21), [TC-025065](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L24), [TC-025066](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L25), [TC-025067](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L26), [TC-025068](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L27), [TC-025069](#tc-025069), [TC-025070](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L29), [TC-025071](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L30), [TC-025073](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L31), [TC-025074](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L32), [TC-025075](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L33), [TC-025079](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L37), [TC-025080](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L38), [TC-025081](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L39), [TC-025082](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L40), [TC-025083](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L41), [TC-025084](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L42), [TC-025086](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L43), [TC-025087](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L44), [TC-025088](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L45), [TC-025089](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L46), [TC-025095](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L51), [TC-025097](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L52), [TC-025098](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L53), [TC-025099](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L54), [TC-025101](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L55), [TC-025102](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L56), [TC-025105](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L59), [TC-025106](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L60), [TC-025107](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L61), [TC-025108](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L62), [TC-025109](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L63), [TC-025110](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L64), [TC-025111](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L65), [TC-025113](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L66), [TC-025114](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L67), [TC-025115](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L68), [TC-025116](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L69), [TC-025117](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L70), [TC-025118](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L71), [TC-025120](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L72), [TC-025121](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L73), [TC-025122](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L74), [TC-025123](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L75), [TC-025129](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L80), [TC-025131](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L81), [TC-025132](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L82), [TC-025133](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L83), [TC-025135](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L84), [TC-025136](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L85), [TC-025139](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L88), [TC-025140](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L89), [TC-025141](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L90), [TC-025142](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L91), [TC-025143](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L92), [TC-025144](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L93), [TC-025145](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L94), [TC-025147](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L95), [TC-025148](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L96), [TC-025149](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L97), [TC-025150](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L98), [TC-025151](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L99), [TC-025152](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L100), [TC-025154](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L101), [TC-025155](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L102), [TC-025156](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L103), [TC-025157](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L104), [TC-025163](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L109), [TC-025165](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L110), [TC-025166](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L111), [TC-025167](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L112), [TC-025169](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L113), [TC-025170](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L114), [TC-025173](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L117), [TC-025174](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L118), [TC-025175](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L119), [TC-025176](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L120), [TC-025177](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L121), [TC-025178](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L122), [TC-025179](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L123), [TC-025181](#tc-025181), [TC-025182](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L125), [TC-025183](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L126), [TC-025184](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L127), [TC-025185](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L128), [TC-025186](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L129), [TC-025188](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L130), [TC-025189](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L131), [TC-025190](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L132), [TC-025191](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L133), [TC-025197](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L138), [TC-025198](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L139), [TC-025199](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L140), [TC-025201](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L141), [TC-025202](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L142), [TC-025205](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L145), [TC-025206](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L146), [TC-025207](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L147), [TC-025208](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L148), [TC-025209](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L149), [TC-025210](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L150), [TC-025211](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L151), [TC-025214](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L152), [TC-025215](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L153), [TC-025216](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L154), [TC-025217](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L155), [TC-025218](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L156), [TC-025219](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L157), [TC-025220](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L158), [TC-025222](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L159), [TC-025223](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L160), [TC-025224](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L161), [TC-025225](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L162), [TC-025231](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L167), [TC-025233](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L168), [TC-025234](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L169), [TC-025235](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L170), [TC-025237](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L171), [TC-025238](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L172), [TC-025241](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L175), [TC-025242](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L176), [TC-025243](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L177), [TC-025244](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L178), [TC-025245](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L179), [TC-025246](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L180), [TC-025247](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L181), [TC-025249](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L182), [TC-025250](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L183), [TC-025251](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L184), [TC-025256](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L189), [TC-025257](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L190), [TC-025258](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L191), [TC-025259](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L192), [TC-025260](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L193), [TC-025261](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L194), [TC-025263](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L196), [TC-025264](#tc-025264), [TC-025265](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L198), [TC-025269](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L201), [TC-025274](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L206), [TC-025275](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L207), [TC-025276](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L208), [TC-025277](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L209), [TC-025278](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L210), [TC-025279](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L211), [TC-025281](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L213), [TC-025282](#tc-025282), [TC-025283](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L215), [TC-025287](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L218), [TC-025292](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L223), [TC-025293](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L224), [TC-025294](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L225), [TC-025295](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L226), [TC-025296](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L227), [TC-025297](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L228), [TC-025299](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L230), [TC-025300](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L231), [TC-025301](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L232), [TC-025305](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L235), [TC-025310](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L240), [TC-025311](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L241), [TC-025312](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L242), [TC-025313](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L243), [TC-025314](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L244), [TC-025315](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L245), [TC-025317](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L247), [TC-025318](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L248), [TC-025319](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L249), [TC-025323](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L252), [TC-025328](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L257), [TC-025329](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L258), [TC-025330](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L259), [TC-025331](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L260), [TC-025332](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L261), [TC-025333](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L262), [TC-025335](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L264), [TC-025336](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L265), [TC-025337](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L266), [TC-025340](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L269), [TC-025345](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L274), [TC-025346](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L275), [TC-025347](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L276), [TC-025348](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L277), [TC-025349](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L278), [TC-025350](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L279), [TC-025352](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L281), [TC-025353](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L282), [TC-025354](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L283), [TC-025358](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L286), [TC-025359](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L287), [TC-025362](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L289), [TC-025363](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L290), [TC-025366](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L292), [TC-025367](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L293), [TC-025370](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L295), [TC-025371](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L296), [TC-025374](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L298), [TC-025375](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L299), [TC-025377](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L301), [TC-025378](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L302), [TC-025381](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L304), [TC-025382](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L305), [TC-025383](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L306), [TC-025384](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L307), [TC-025385](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L308), [TC-025386](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L309), [TC-025390](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L312), [TC-025393](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L315), [TC-025396](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L318), [TC-025399](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L321), [TC-025402](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L324), [TC-025403](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L325), [TC-025405](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L327), [TC-025406](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L328), [TC-025408](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L330), [TC-025409](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L331), [TC-025411](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L333), [TC-025412](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L334), [TC-025414](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L336), [TC-025415](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L337), [TC-025431](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L353), [TC-025432](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L354), [TC-025433](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L355), [TC-025434](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L356), [TC-025435](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L357), [TC-025436](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L358), [TC-025437](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L359), [TC-025438](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L360), [TC-025439](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L361), [TC-025440](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L362), [TC-025441](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L363), [TC-025442](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L364), [TC-025443](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L365), [TC-025444](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L366) and 2 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025264](#tc-025264) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-025264.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json), [TD-TC-025264.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json), [TD-TC-025264.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json) |
| [TC-025282](#tc-025282) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L214)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-025282.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step1.auth-only.json), [TD-TC-025282.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json), [TD-TC-025282.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json) |
| [TC-025038](#tc-025038) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-025038.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step1.purchase.json), [TD-TC-025038.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step2.reversal.json) |
| [TC-025069](#tc-025069) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L28)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-025069.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step1.purchase.json), [TD-TC-025069.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step2.totals.json) |
| [TC-025181](#tc-025181) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L124)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-025181.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025181.json) |
| [TC-025057](#tc-025057) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | Decision table: Purchase/Capture with cvm = online_pin | [TD-TC-025057.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025057.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025264 | 1 | [TD-TC-025264.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3001` | Prompt Code is not valid |
| TC-025264 | 2 | [TD-TC-025264.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025264 | 3 | [TD-TC-025264.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |
| TC-025282 | 1 | [TD-TC-025282.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3001` | Prompt Code is not valid |
| TC-025282 | 2 | [TD-TC-025282.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025282 | 3 | [TD-TC-025282.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |
| TC-025038 | 1 | [TD-TC-025038.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025038 | 2 | [TD-TC-025038.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-025069 | 1 | [TD-TC-025069.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025069 | 2 | [TD-TC-025069.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |
| TC-025181 | 1 | [TD-TC-025181.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025181.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-025181 | 1 | [TD-TC-025181.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025181.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-025057 | 1 | [TD-TC-025057.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025057.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Why this is a defect

- '3001' has Card Type '001', not 020 (Credit).
- 'FL  ' is not the CC bucket of a MasterCard Credit card.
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

**Test data excerpt - [TC-025264](#tc-025264), step 1, `TD-TC-025264.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
```

<a id="d7"></a>

## Defect 7: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (26 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 26 test cases of the run with this defect (click to expand)</summary>

[TC-025052](#tc-025052), [TC-025054](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L15), [TC-025092](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L48), [TC-025094](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L50), [TC-025126](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L77), [TC-025128](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L79), [TC-025160](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L106), [TC-025162](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L108), [TC-025194](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L135), [TC-025196](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L137), [TC-025228](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L164), [TC-025230](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L166), [TC-025253](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L186), [TC-025255](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L188), [TC-025271](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L203), [TC-025273](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L205), [TC-025289](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L220), [TC-025291](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L222), [TC-025307](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L237), [TC-025309](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L239), [TC-025325](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L254), [TC-025327](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L256), [TC-025342](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L271), [TC-025344](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L273), [TC-025425](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L347), [TC-025426](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L348)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025052](#tc-025052) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-025052.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step1.purchase.json), [TD-TC-025052.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025052 | 2 | [TD-TC-025052.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-025052](#tc-025052), step 2, `TD-TC-025052.step2.reversal.json` (selected fields, actual then expected):**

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

<a id="d8"></a>

## Defect 8: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 4 shown (52 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 52 test cases of the run with this defect (click to expand)</summary>

[TC-025181](#tc-025181), [TC-025182](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L125), [TC-025183](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L126), [TC-025184](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L127), [TC-025185](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L128), [TC-025186](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L129), [TC-025188](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L130), [TC-025189](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L131), [TC-025190](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L132), [TC-025191](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L133), [TC-025193](#tc-025193), [TC-025194](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L135), [TC-025195](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L136), [TC-025196](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L137), [TC-025197](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L138), [TC-025198](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L139), [TC-025199](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L140), [TC-025201](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L141), [TC-025202](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L142), [TC-025203](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L143), [TC-025204](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L144), [TC-025205](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L145), [TC-025206](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L146), [TC-025207](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L147), [TC-025208](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L148), [TC-025209](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L149), [TC-025210](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L150), [TC-025211](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L151), [TC-025214](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L152), [TC-025323](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L252), [TC-025324](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L253), [TC-025325](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L254), [TC-025326](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L255), [TC-025327](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L256), [TC-025328](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L257), [TC-025329](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L258), [TC-025330](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L259), [TC-025331](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L260), [TC-025332](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L261), [TC-025333](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L262), [TC-025334](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L263), [TC-025335](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L264), [TC-025336](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L265), [TC-025337](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L266), [TC-025338](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L267), [TC-025339](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L268), [TC-025374](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L298), [TC-025375](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L299), [TC-025376](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L300), [TC-025421](#tc-025421), [TC-025423](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L345), [TC-025430](#tc-025430)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025193](#tc-025193) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L134)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025193.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json), [TD-TC-025193.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json) |
| [TC-025421](#tc-025421) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-025421.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json) |
| [TC-025430](#tc-025430) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.561 requires it | [TD-TC-025430.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json) |
| [TC-025181](#tc-025181) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L124)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-025181.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025181.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025193 | - | Card Discretionary Block Data (entry mode 10 steps) | `0727` | Expiry format for stored credentials is not stated |
| TC-025421 | - | Card Discretionary Block Data (entry mode 10 steps) | `0231` | Expiry format for stored credentials is not stated |
| TC-025430 | - | Card Discretionary Block Data (entry mode 10 steps) | `0729` | Expiry format for stored credentials is not stated |
| TC-025181 | - | Card Discretionary Block Data (entry mode 10 steps) | `1129` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d9"></a>

## Defect 9: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 3 shown (36 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 36 test cases of the run with this defect (click to expand)</summary>

[TC-025068](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L27), [TC-025069](#tc-025069), [TC-025108](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L62), [TC-025109](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L63), [TC-025142](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L91), [TC-025143](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L92), [TC-025176](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L120), [TC-025177](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L121), [TC-025208](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L148), [TC-025209](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L149), [TC-025244](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L178), [TC-025245](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L179), [TC-025263](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L196), [TC-025264](#tc-025264), [TC-025265](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L198), [TC-025281](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L213), [TC-025282](#tc-025282), [TC-025283](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L215), [TC-025299](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L230), [TC-025300](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L231), [TC-025301](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L232), [TC-025317](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L247), [TC-025318](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L248), [TC-025319](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L249), [TC-025335](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L264), [TC-025336](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L265), [TC-025337](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L266), [TC-025352](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L281), [TC-025353](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L282), [TC-025354](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L283), [TC-025359](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L287), [TC-025363](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L290), [TC-025367](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L293), [TC-025371](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L296), [TC-025375](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L299), [TC-025378](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L302)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025264](#tc-025264) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-025264.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json), [TD-TC-025264.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json), [TD-TC-025264.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json) |
| [TC-025282](#tc-025282) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L214)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-025282.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step1.auth-only.json), [TD-TC-025282.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json), [TD-TC-025282.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json) |
| [TC-025069](#tc-025069) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L28)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-025069.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step1.purchase.json), [TD-TC-025069.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025264 | 3 | [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → `Totals Data Segment` | `ANM0O1XB, YVT8FWX8, W01SM1Y3` | The device version fields of the Totals Request are generated values |
| TC-025282 | 3 | [TD-TC-025282.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json#L5) → `Totals Data Segment` | `OZGRAXZB, QPUX9NNP, 5C2OWA8P` | The device version fields of the Totals Request are generated values |
| TC-025069 | 2 | [TD-TC-025069.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step2.totals.json#L5) → `Totals Data Segment` | `RPDV7XNB, VRNZUM8L, ZQZLK8G9` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-025264](#tc-025264), step 3, `TD-TC-025264.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d10"></a>

## Defect 10: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (6 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-025264](#tc-025264), [TC-025282](#tc-025282), [TC-025300](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L231), [TC-025318](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L248), [TC-025336](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L265), [TC-025353](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L282)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025264](#tc-025264) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-025264.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json), [TD-TC-025264.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json), [TD-TC-025264.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json) |
| [TC-025282](#tc-025282) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L214)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-025282.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step1.auth-only.json), [TD-TC-025282.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json), [TD-TC-025282.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025264 | 3 | [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → `Totals Data Segment` | `FL  ` | The Authorization Only step has no AO bucket in the totals |
| TC-025282 | 3 | [TD-TC-025282.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json#L5) → `Totals Data Segment` | `FL  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the FL bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-025264](#tc-025264), step 3, `TD-TC-025264.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d11"></a>

## Defect 11: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 1 shown (94 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 94 test cases of the run with this defect (click to expand)</summary>

[TC-025038](#tc-025038), [TC-025061](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L20), [TC-025062](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L21), [TC-025063](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L22), [TC-025065](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L24), [TC-025066](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L25), [TC-025067](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L26), [TC-025068](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L27), [TC-025075](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L33), [TC-025101](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L55), [TC-025102](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L56), [TC-025103](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L57), [TC-025105](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L59), [TC-025106](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L60), [TC-025107](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L61), [TC-025108](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L62), [TC-025135](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L84), [TC-025136](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L85), [TC-025137](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L86), [TC-025139](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L88), [TC-025140](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L89), [TC-025141](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L90), [TC-025142](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L91), [TC-025169](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L113), [TC-025170](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L114), [TC-025171](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L115), [TC-025173](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L117), [TC-025174](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L118), [TC-025175](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L119), [TC-025176](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L120), [TC-025201](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L141), [TC-025202](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L142), [TC-025203](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L143), [TC-025205](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L145), [TC-025206](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L146), [TC-025207](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L147), [TC-025208](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L148), [TC-025237](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L171), [TC-025238](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L172), [TC-025239](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L173), [TC-025241](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L175), [TC-025242](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L176), [TC-025243](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L177), [TC-025244](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L178), [TC-025249](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L182), [TC-025256](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L189), [TC-025258](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L191), [TC-025259](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L192), [TC-025262](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L195), [TC-025263](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L196), [TC-025274](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L206), [TC-025276](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L208), [TC-025277](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L209), [TC-025280](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L212), [TC-025281](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L213), [TC-025292](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L223), [TC-025294](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L225), [TC-025295](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L226), [TC-025298](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L229), [TC-025299](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L230), [TC-025310](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L240), [TC-025312](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L242), [TC-025313](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L243), [TC-025316](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L246), [TC-025317](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L247), [TC-025328](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L257), [TC-025330](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L259), [TC-025331](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L260), [TC-025334](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L263), [TC-025335](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L264), [TC-025345](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L274), [TC-025347](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L276), [TC-025348](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L277), [TC-025351](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L280), [TC-025352](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L281), [TC-025358](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L286), [TC-025359](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L287), [TC-025362](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L289), [TC-025363](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L290), [TC-025366](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L292), [TC-025367](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L293), [TC-025370](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L295), [TC-025371](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L296), [TC-025374](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L298), [TC-025375](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L299), [TC-025377](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L301), [TC-025378](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L302), [TC-025388](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L310), [TC-025391](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L313), [TC-025394](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L316), [TC-025397](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L319), [TC-025400](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L322), [TC-025434](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L356), [TC-025442](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L364)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025038](#tc-025038) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-025038.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step1.purchase.json), [TD-TC-025038.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025038 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d12"></a>

## Defect 12: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (34 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 34 test cases of the run with this defect (click to expand)</summary>

[TC-025057](#tc-025057), [TC-025097](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L52), [TC-025131](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L81), [TC-025165](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L110), [TC-025233](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L168), [TC-025267](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L199), [TC-025268](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L200), [TC-025285](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L216), [TC-025286](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L217), [TC-025303](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L233), [TC-025304](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L234), [TC-025321](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L250), [TC-025322](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L251), [TC-025338](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L267), [TC-025339](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L268), [TC-025356](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L284), [TC-025357](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L285), [TC-025361](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L288), [TC-025365](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L291), [TC-025369](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L294), [TC-025373](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L297), [TC-025376](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L300), [TC-025380](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L303), [TC-025389](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L311), [TC-025392](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L314), [TC-025395](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L317), [TC-025398](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L320), [TC-025401](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L323), [TC-025404](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L326), [TC-025407](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L329), [TC-025410](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L332), [TC-025413](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L335), [TC-025416](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L338), [TC-025429](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L351)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025057](#tc-025057) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | Decision table: Purchase/Capture with cvm = online_pin | [TD-TC-025057.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025057.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025057 | 1 | [TD-TC-025057.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025057.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `BE8156881E25295470C163F6DE34260A3030` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-025057.meta.json lists EncryptedPINBlockData = 'BE8156881E25295470C163F6DE34260A3030' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'BE8156881E25295470C163F6DE34260A3030'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-025057](#tc-025057), step 1, `TD-TC-025057.json` (selected fields, actual then expected):**

```jsonc
// actual - line 16
"EncryptedPINBlockData": "BE8156881E25295470C163F6DE34260A3030",
// expected
"EncryptedPINBlockData": "BE8156881E25295470C163F6DE34260A3030",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d13"></a>

## Defect 13: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 4 shown (32 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 32 test cases of the run with this defect (click to expand)</summary>

[TC-025039](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L2), [TC-025046](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L8), [TC-025055](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L16), [TC-025079](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L37), [TC-025086](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L43), [TC-025095](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L51), [TC-025113](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L66), [TC-025120](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L72), [TC-025129](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L80), [TC-025147](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L95), [TC-025154](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L101), [TC-025163](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L109), [TC-025181](#tc-025181), [TC-025188](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L130), [TC-025197](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L138), [TC-025215](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L153), [TC-025222](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L159), [TC-025231](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L167), [TC-025417](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L339), [TC-025418](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L340), [TC-025419](#tc-025419), [TC-025420](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L342), [TC-025421](#tc-025421), [TC-025422](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L344), [TC-025423](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L345), [TC-025424](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L346), [TC-025425](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L347), [TC-025426](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L348), [TC-025427](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L349), [TC-025428](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L350), [TC-025429](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L351), [TC-025430](#tc-025430)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025419](#tc-025419) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Approval Number one byte over its documented maximum length (6) → declined | Approval Number one byte over its documented maximum length (6) | [TD-TC-025419.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json) |
| [TC-025421](#tc-025421) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-025421.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json) |
| [TC-025430](#tc-025430) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.561 requires it | [TD-TC-025430.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json) |
| [TC-025181](#tc-025181) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L124)) | `pending_sme` | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-025181.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025181.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025419 | - | test case record [test_cases.jsonl line 341](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341) → `spec_basis[1]` | `spec_basis[1]` = `p.368: "Approval Number: AN max 6"` | The quote cited for p.368 is not word-for-word in ATL105 |
| TC-025421 | - | test case record [test_cases.jsonl line 343](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343) → `spec_basis[6]` | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | The quote cited for p.409 is not word-for-word in ATL105 |
| TC-025430 | - | test case record [test_cases.jsonl line 352](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352) → `spec_basis[6]` | `spec_basis[6]` = p.297: "Cash Advance Var. Max 9 Maximum dollar amount the host should return for the Limit cash advance limit. Decimal point should be included." | The quote cited for p.297 is not word-for-word in ATL105 |
| TC-025181 | - | test case record [test_cases.jsonl line 124](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L124) → `spec_basis[1]` | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.
- Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.".

### Why it matters

- The test case quotes "Approval Number: AN max 6" for p.368. Not word-for-word: all its words are on the cited page, but not in this form.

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
| Information | Join Account Number and expiry with '=' in the wire message | [TC-025125](#tc-025125), [TC-025159](#tc-025159), [TC-025051](#tc-025051), [TC-025193](#tc-025193), [TC-025264](#tc-025264), [TC-025282](#tc-025282), [TC-025077](#tc-025077), [TC-025038](#tc-025038), [TC-025052](#tc-025052) | `5532382818995829 / 1028` | [TD-TC-025125.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L14), [TD-TC-025125.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532382818995829=1028. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-025125](#tc-025125), [TC-025159](#tc-025159), [TC-025051](#tc-025051), [TC-025193](#tc-025193) | `000002` | [TD-TC-025125.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `251251`). |
| Intended violation of a negative test (correct) | Approval Number is not valid | [TC-025419](#tc-025419) | `AAAAAAA` | [TD-TC-025419.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Not sent on a purchase.`). |
| Intended violation of a negative test (correct) | Sequence Number is empty | [TC-025421](#tc-025421), [TC-025077](#tc-025077) | `(empty)` | [TD-TC-025421.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-025052](#tc-025052) | `JX41894821002` | [TD-TC-025052.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-025125"></a>

### TC-025125 (BR31_TS3_TC11) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L76) · **Every field against ATL105:** [Result_MD_Folder/TC-025125.md](Result_MD_Folder/TC-025125.md) · **Step-by-step guide:** [TC-025125-Manual-Validation.md](Manual%20Validation/TC-025125-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025125.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-025125.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `1028` | [TD-TC-025125.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2810` - the expiry as YYMM (the original's MMYY `1028` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025125.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step1.purchase.json#L9), [TD-TC-025125.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-025125.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `251251`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532382818995829 / 1028` | [TD-TC-025125.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L14), [TD-TC-025125.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532382818995829=1028. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025125.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5532382818995829",
      "CardDiscretionaryBlockData": "1028",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "251251",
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

<details open><summary>Test data - expected, step 1: TD-TC-025125.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5532382818995829",
      "CardDiscretionaryBlockData": "1028",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "251251",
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

<details><summary>Test data - actual, step 2: TD-TC-025125.step2.reversal.json (click to expand)</summary>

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
        "CardType": "001"
      },
      "AccountNumber": "5532382818995829",
      "CardDiscretionaryBlockData": "1028",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "2XZ8DJ",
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

<details open><summary>Test data - expected, step 2: TD-TC-025125.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5532382818995829",
      "CardDiscretionaryBlockData": "2810",  // INFO: the wire message sends AccountNumber '=' this value: 5532382818995829=1028; D-16: expiry as YYMM - the original's MMYY 1028 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('251251') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "2XZ8DJ",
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

<a id="tc-025159"></a>

### TC-025159 (BR31_TS4_TC12) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 105](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L105) · **Every field against ATL105:** [Result_MD_Folder/TC-025159.md](Result_MD_Folder/TC-025159.md) · **Step-by-step guide:** [TC-025159-Manual-Validation.md](Manual%20Validation/TC-025159-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025159.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-025159.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0428` | [TD-TC-025159.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2804` - the expiry as YYMM (the original's MMYY `0428` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025159.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step1.purchase.json#L9), [TD-TC-025159.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-025159.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `251591`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560980193685355 / 0428` | [TD-TC-025159.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json#L14), [TD-TC-025159.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560980193685355=0428. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025159.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560980193685355",
      "CardDiscretionaryBlockData": "0428",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "251591",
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

<details open><summary>Test data - expected, step 1: TD-TC-025159.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560980193685355",
      "CardDiscretionaryBlockData": "0428",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "251591",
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

<details><summary>Test data - actual, step 2: TD-TC-025159.step2.reversal.json (click to expand)</summary>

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
        "CardType": "001"
      },
      "AccountNumber": "5560980193685355",
      "CardDiscretionaryBlockData": "0428",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "YUMJSZ",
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

<details open><summary>Test data - expected, step 2: TD-TC-025159.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5560980193685355",
      "CardDiscretionaryBlockData": "2804",  // INFO: the wire message sends AccountNumber '=' this value: 5560980193685355=0428; D-16: expiry as YYMM - the original's MMYY 0428 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('251591') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "YUMJSZ",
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

<a id="tc-025051"></a>

### TC-025051 (BR31_TS1_TC13) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 12](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L12) · **Every field against ATL105:** [Result_MD_Folder/TC-025051.md](Result_MD_Folder/TC-025051.md) · **Step-by-step guide:** [TC-025051-Manual-Validation.md](Manual%20Validation/TC-025051-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025051.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-025051.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025051.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step1.purchase.json#L9), [TD-TC-025051.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-025051.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `250511`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533110182112500 / 3004` | [TD-TC-025051.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step2.reversal.json#L14), [TD-TC-025051.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533110182112500=3004. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025051.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5533110182112500",
      "CardDiscretionaryBlockData": "30041010678577154912",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250511",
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

<details open><summary>Test data - expected, step 1: TD-TC-025051.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5533110182112500",
      "CardDiscretionaryBlockData": "30041010678577154912",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250511",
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

<details><summary>Test data - actual, step 2: TD-TC-025051.step2.reversal.json (click to expand)</summary>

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
        "CardType": "001"
      },
      "AccountNumber": "5533110182112500",
      "CardDiscretionaryBlockData": "3004",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "29V9W9",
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

<details open><summary>Test data - expected, step 2: TD-TC-025051.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5533110182112500",
      "CardDiscretionaryBlockData": "3004",  // INFO: the wire message sends AccountNumber '=' this value: 5533110182112500=3004
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('250511') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "29V9W9",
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

<a id="tc-025193"></a>

### TC-025193 (BR31_TS5_TC12) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 134](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L134) · **Every field against ATL105:** [Result_MD_Folder/TC-025193.md](Result_MD_Folder/TC-025193.md) · **Step-by-step guide:** [TC-025193-Manual-Validation.md](Manual%20Validation/TC-025193-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025193.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-025193.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json#L58) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-025193.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0727` | [TD-TC-025193.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2707` - the expiry as YYMM (the original's MMYY `0727` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-025193.step2.reversal.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L58) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025193.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json#L9), [TD-TC-025193.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0727` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-025193.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `251931`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560936934377520 / 0727` | [TD-TC-025193.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L14), [TD-TC-025193.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560936934377520=0727. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025193.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560936934377520",
      "CardDiscretionaryBlockData": "0727",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "251931",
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

<details open><summary>Test data - expected, step 1: TD-TC-025193.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560936934377520",
      "CardDiscretionaryBlockData": "0727",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "251931",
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

<details><summary>Test data - actual, step 2: TD-TC-025193.step2.reversal.json (click to expand)</summary>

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
        "CardType": "001"
      },
      "AccountNumber": "5560936934377520",
      "CardDiscretionaryBlockData": "0727",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "PV6AQP",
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

<details open><summary>Test data - expected, step 2: TD-TC-025193.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5560936934377520",
      "CardDiscretionaryBlockData": "2707",  // INFO: the wire message sends AccountNumber '=' this value: 5560936934377520=0727; D-16: expiry as YYMM - the original's MMYY 0727 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('251931') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "PV6AQP",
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

<a id="tc-025419"></a>

### TC-025419 (BR31_TS13_TC2) - Approval Number one byte over its documented maximum length (6)

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Approval Number one byte over its documented maximum length (6) → declined. **What the test does:** step 1 sends `A001` (Account Verification), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 341](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341) · **Every field against ATL105:** [Result_MD_Folder/TC-025419.md](Result_MD_Folder/TC-025419.md) · **Step-by-step guide:** [TC-025419-Manual-Validation.md](Manual%20Validation/TC-025419-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `A001` | [TD-TC-025419.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'A' = Account Verification; Card Type '001' = see Appendix E. |
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-025419.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json#L58) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.368 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.368: "Approval Number: AN max 6"` | test case record [test_cases.jsonl line 341](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025419.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Approval Number is not valid | Intended violation of a negative test (correct) | `AAAAAAA` | [TD-TC-025419.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Not sent on a purchase.`). |

<details><summary>Test data - actual, step 1: TD-TC-025419.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "091",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "A",
        "CardType": "001"
      },
      "AccountNumber": "5562976189537772",
      "CardDiscretionaryBlockData": "30041017276467162112",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "254191",
      "ApprovalNumber": "AAAAAAA",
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
      "SegmentLength": "025",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "2000",
      "ProductAmount": "0"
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

<details open><summary>Test data - expected, step 1: TD-TC-025419.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "091",  // I-01: recalculate: 078 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'A' = Account Verification; Card Type '001' = see Appendix E.
        "TransactionType": "A",
        "CardType": "001"
      },
      "AccountNumber": "5562976189537772",
      "CardDiscretionaryBlockData": "30041017276467162112",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "254191",
      "ApprovalNumber": "AAAAAAA",  // N-01: different from step None ('A value that meets: Not sent on a purchase.') on purpose - the rule this negative test breaks; keep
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
      "SegmentLength": "025",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "2000",
      "ProductAmount": "0"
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

<a id="tc-025421"></a>

### TC-025421 (BR31_TS17_TC1) - Required field Sequence Number omitted

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined. **What the test does:** step 1 sends `A001` (Account Verification), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 343](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343) · **Every field against ATL105:** [Result_MD_Folder/TC-025421.md](Result_MD_Folder/TC-025421.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `A001` | [TD-TC-025421.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'A' = Account Verification; Card Type '001' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-025421.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L58) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-025421.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L58) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.409 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | test case record [test_cases.jsonl line 343](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343) → `spec_basis[6]` | Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025421.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0231` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Sequence Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-025421.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |

<details><summary>Test data - actual, step 1: TD-TC-025421.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "062",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "A",
        "CardType": "001"
      },
      "AccountNumber": "5560840532060308",
      "CardDiscretionaryBlockData": "0231",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "",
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
      "SegmentLength": "025",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "2000",
      "ProductAmount": "0"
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

<details open><summary>Test data - expected, step 1: TD-TC-025421.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "062",  // I-01: recalculate: 049 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'A' = Account Verification; Card Type '001' = see Appendix E.
        "TransactionType": "A",
        "CardType": "001"
      },
      "AccountNumber": "5560840532060308",
      "CardDiscretionaryBlockData": "0231",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "",  // N-01: different from step None ('Populate Sequence Number.') on purpose - the rule this negative test breaks; keep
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
      "SegmentLength": "025",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "2000",
      "ProductAmount": "0"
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

<a id="tc-025264"></a>

### TC-025264 (BR31_TS7_TC16) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3001` (POS Authorization Only), expected Response Code `2`; step 2 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 197](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197) · **Every field against ATL105:** [Result_MD_Folder/TC-025264.md](Result_MD_Folder/TC-025264.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3001` | [TD-TC-025264.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025264.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-025264.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `ANM0O1XB, YVT8FWX8, W01SM1Y3` | [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025264.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json#L9), [TD-TC-025264.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `FL  ` | [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565185376275819 / 3009` | [TD-TC-025264.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json#L14), [TD-TC-025264.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565185376275819=3009. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025264.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "5565185376275819",
      "CardDiscretionaryBlockData": "30091012376243702412",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "252641",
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

<details open><summary>Test data - expected, step 1: TD-TC-025264.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "5565185376275819",
      "CardDiscretionaryBlockData": "30091012376243702412",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "252641",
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

<details><summary>Test data - actual, step 2: TD-TC-025264.step2.completion.json (click to expand)</summary>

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
        "CardType": "001"
      },
      "AccountNumber": "5565185376275819",
      "CardDiscretionaryBlockData": "3009",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "252641",
      "ApprovalNumber": "14ZAMI",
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

<details open><summary>Test data - expected, step 2: TD-TC-025264.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5565185376275819",
      "CardDiscretionaryBlockData": "3009",  // INFO: the wire message sends AccountNumber '=' this value: 5565185376275819=3009
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "252641",
      "ApprovalNumber": "14ZAMI",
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

<details><summary>Test data - actual, step 3: TD-TC-025264.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "ANM0O1XB",
      "SoftwareVersion": "YVT8FWX8",
      "FirmwareVersion": "W01SM1Y3",
      "SequenceNumber": "252642",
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

<details open><summary>Test data - expected, step 3: TD-TC-025264.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "ANM0O1XB",
      "SoftwareVersion": "YVT8FWX8",
      "FirmwareVersion": "W01SM1Y3",
      "SequenceNumber": "252642",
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

<a id="tc-025282"></a>

### TC-025282 (BR31_TS8_TC15) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3001` (POS Authorization Only), expected Response Code `2`; step 2 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 214](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L214) · **Every field against ATL105:** [Result_MD_Folder/TC-025282.md](Result_MD_Folder/TC-025282.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3001` | [TD-TC-025282.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025282.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-025282.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-025282.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `OZGRAXZB, QPUX9NNP, 5C2OWA8P` | [TD-TC-025282.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025282.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step1.auth-only.json#L9), [TD-TC-025282.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `FL  ` | [TD-TC-025282.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564166426327751 / 2905` | [TD-TC-025282.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json#L14), [TD-TC-025282.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564166426327751=2905. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025282.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "5564166426327751",
      "CardDiscretionaryBlockData": "29052017756713981512",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "252821",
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

<details open><summary>Test data - expected, step 1: TD-TC-025282.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "5564166426327751",
      "CardDiscretionaryBlockData": "29052017756713981512",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "252821",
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

<details><summary>Test data - actual, step 2: TD-TC-025282.step2.completion.json (click to expand)</summary>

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
        "CardType": "001"
      },
      "AccountNumber": "5564166426327751",
      "CardDiscretionaryBlockData": "2905",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "252821",
      "ApprovalNumber": "L2WG3A",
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

<details open><summary>Test data - expected, step 2: TD-TC-025282.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5564166426327751",
      "CardDiscretionaryBlockData": "2905",  // INFO: the wire message sends AccountNumber '=' this value: 5564166426327751=2905
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "252821",
      "ApprovalNumber": "L2WG3A",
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

<details><summary>Test data - actual, step 3: TD-TC-025282.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "OZGRAXZB",
      "SoftwareVersion": "QPUX9NNP",
      "FirmwareVersion": "5C2OWA8P",
      "SequenceNumber": "252822",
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

<details open><summary>Test data - expected, step 3: TD-TC-025282.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "OZGRAXZB",
      "SoftwareVersion": "QPUX9NNP",
      "FirmwareVersion": "5C2OWA8P",
      "SequenceNumber": "252822",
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

<a id="tc-025077"></a>

### TC-025077 (BR31_TS1_TC36) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C001` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 35](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L35) · **Every field against ATL105:** [Result_MD_Folder/TC-025077.md](Result_MD_Folder/TC-025077.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C001` | [TD-TC-025077.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '001' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 35](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L35) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025077.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-025077.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533366877717611 / 2803` | [TD-TC-025077.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json#L14), [TD-TC-025077.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533366877717611=2803. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025077.json (click to expand)</summary>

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
      "AccountNumber": "5533366877717611",
      "CardDiscretionaryBlockData": "2803",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250771",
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

<details open><summary>Test data - expected, step 1: TD-TC-025077.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533366877717611",
      "CardDiscretionaryBlockData": "2803",  // INFO: the wire message sends AccountNumber '=' this value: 5533366877717611=2803
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250771",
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

<a id="tc-025430"></a>

### TC-025430 (BR31_TS5_TC1) - Enhanced Fleet Request (segment 145) omitted where p.561 requires it

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 352](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352) · **Every field against ATL105:** [Result_MD_Folder/TC-025430.md](Result_MD_Folder/TC-025430.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025430.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-025430.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json#L58) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-025430.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json#L58) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.561 requires it`; expected Response Code `1`; `spec_basis[0]` = p.561: "Indicates suspected fraud in an eCommerce or card not present transaction. It is sent only in a purchase reversal transaction request." | test case record [test_cases.jsonl line 352](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352) → `test_objective` | Remove the test or rewrite it around a rule ATL105 states. |
| Q-03 | The quote cited for p.297 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = p.297: "Cash Advance Var. Max 9 Maximum dollar amount the host should return for the Limit cash advance limit. Decimal point should be included." | test case record [test_cases.jsonl line 352](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352) → `spec_basis[6]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025430.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0729` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-025430.json (click to expand)</summary>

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
      "AccountNumber": "5560830503982648",
      "CardDiscretionaryBlockData": "0729",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "254301",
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

<details open><summary>Test data - expected, step 1: TD-TC-025430.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560830503982648",
      "CardDiscretionaryBlockData": "0729",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "254301",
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

<a id="tc-025038"></a>

### TC-025038 (BR31_TS1_TC2) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-025038.md](Result_MD_Folder/TC-025038.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025038.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-025038.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025038.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step1.purchase.json#L9), [TD-TC-025038.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5562736739216396 / 2704` | [TD-TC-025038.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step2.reversal.json#L14), [TD-TC-025038.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562736739216396=2704. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025038.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5562736739216396",
      "CardDiscretionaryBlockData": "27041018165624152812",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250381",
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

<details open><summary>Test data - expected, step 1: TD-TC-025038.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5562736739216396",
      "CardDiscretionaryBlockData": "27041018165624152812",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250381",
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

<details><summary>Test data - actual, step 2: TD-TC-025038.step2.reversal.json (click to expand)</summary>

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
        "CardType": "001"
      },
      "AccountNumber": "5562736739216396",
      "CardDiscretionaryBlockData": "2704",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250381",
      "ApprovalNumber": "KANM6I",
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

<details open><summary>Test data - expected, step 2: TD-TC-025038.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5562736739216396",
      "CardDiscretionaryBlockData": "2704",  // INFO: the wire message sends AccountNumber '=' this value: 5562736739216396=2704
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250381",
      "ApprovalNumber": "KANM6I",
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

<a id="tc-025069"></a>

### TC-025069 (BR31_TS1_TC29) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 28](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L28) · **Every field against ATL105:** [Result_MD_Folder/TC-025069.md](Result_MD_Folder/TC-025069.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025069.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-025069.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `RPDV7XNB, VRNZUM8L, ZQZLK8G9` | [TD-TC-025069.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025069.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-025069.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5532730972759581",
      "CardDiscretionaryBlockData": "27091018964424270612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250691",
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

<details open><summary>Test data - expected, step 1: TD-TC-025069.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5532730972759581",
      "CardDiscretionaryBlockData": "27091018964424270612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250691",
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

<details><summary>Test data - actual, step 2: TD-TC-025069.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "RPDV7XNB",
      "SoftwareVersion": "VRNZUM8L",
      "FirmwareVersion": "ZQZLK8G9",
      "SequenceNumber": "250692",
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

<details open><summary>Test data - expected, step 2: TD-TC-025069.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "RPDV7XNB",
      "SoftwareVersion": "VRNZUM8L",
      "FirmwareVersion": "ZQZLK8G9",
      "SequenceNumber": "250692",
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

<a id="tc-025181"></a>

### TC-025181 (BR31_TS5_TC2) - Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 124](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L124) · **Every field against ATL105:** [Result_MD_Folder/TC-025181.md](Result_MD_Folder/TC-025181.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025181.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025181.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-025181.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025181.json#L58) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 124](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L124) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025181.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025181.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1129` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-025181.json (click to expand)</summary>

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
      "AccountNumber": "5568665713277492",
      "CardDiscretionaryBlockData": "1129",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "251811",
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

<details open><summary>Test data - expected, step 1: TD-TC-025181.json (changed lines end with //)</summary>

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
      "AccountNumber": "5568665713277492",
      "CardDiscretionaryBlockData": "1129",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "251811",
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

<a id="tc-025052"></a>

### TC-025052 (BR31_TS1_TC14) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 13](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L13) · **Every field against ATL105:** [Result_MD_Folder/TC-025052.md](Result_MD_Folder/TC-025052.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025052.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-025052.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025052.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-025052.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-025052.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532310604004803 / 2805` | [TD-TC-025052.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json#L14), [TD-TC-025052.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532310604004803=2805. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025052.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5532310604004803",
      "CardDiscretionaryBlockData": "28051017821816429412",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250521",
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

<details open><summary>Test data - expected, step 1: TD-TC-025052.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5532310604004803",
      "CardDiscretionaryBlockData": "28051017821816429412",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250521",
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

<details><summary>Test data - actual, step 2: TD-TC-025052.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821002",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5532310604004803",
      "CardDiscretionaryBlockData": "2805",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250521",
      "ApprovalNumber": "DBWU4D",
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

<details open><summary>Test data - expected, step 2: TD-TC-025052.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // C-07: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step 1 ('JX41894821001') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step 1)
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5532310604004803",
      "CardDiscretionaryBlockData": "2805",  // INFO: the wire message sends AccountNumber '=' this value: 5532310604004803=2805
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250521",
      "ApprovalNumber": "DBWU4D",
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

<a id="tc-025057"></a>

### TC-025057 (BR31_TS1_TC18) - Decision table: Purchase/Capture with cvm = online_pin

**Test name:** BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-025057.md](Result_MD_Folder/TC-025057.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-025057.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025057.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025057.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025057.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `BE8156881E25295470C163F6DE34260A3030` | [TD-TC-025057.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025057.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-025057.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5567582477716485",
      "CardDiscretionaryBlockData": "31111017448450713912",
      "EncryptedPINBlockData": "BE8156881E25295470C163F6DE34260A3030",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250571",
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

<details open><summary>Test data - expected, step 1: TD-TC-025057.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5567582477716485",
      "CardDiscretionaryBlockData": "31111017448450713912",
      "EncryptedPINBlockData": "BE8156881E25295470C163F6DE34260A3030",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250571",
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

## How to demonstrate the defects during the BA discussion

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-025125](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L76) and read the test name and objective, then open [TD-TC-025125.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `1028`; expected: `CardDiscretionaryBlockData` = `2810` - the expiry as YYMM (the original's MMYY `1028` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-025125](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L76) and read the test name and objective, then open [TD-TC-025125.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0001`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-025264](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197) and read the test name and objective, then open [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
4. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-025077](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L35) and read the test name and objective, then open test case record [test_cases.jsonl line 35](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L35) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
5. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-025125](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L76) and read the test name and objective, then open [TD-TC-025125.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step1.purchase.json#L9), [TD-TC-025125.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
6. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-025264](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197) and read the test name and objective, then open [TD-TC-025264.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3001`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
7. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-025052](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-025052.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
8. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-025193](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L134) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0727`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
9. **Totals Request device versions are generated placeholders** - open [TC-025264](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197) and read the test name and objective, then open [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → `Totals Data Segment`: actual `ANM0O1XB, YVT8FWX8, W01SM1Y3`; expected: Use the versions of the certified device that runs the test.
10. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-025264](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197) and read the test name and objective, then open [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → `Totals Data Segment`: actual `FL  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
11. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-025038](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
12. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-025057](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-025057.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025057.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData`: actual `BE8156881E25295470C163F6DE34260A3030`; expected: Client to supply the value; recalculate the segment length when it is filled in.
13. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-025419](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341) and read the test name and objective, then open test case record [test_cases.jsonl line 341](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341) → `spec_basis[1]`: actual `spec_basis[1]` = `p.368: "Approval Number: AN max 6"`; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**13 defects in 15 of the 15 test cases; 6 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 2 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 3 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 9 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 15 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 6 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Expiry format for stored credentials (entry mode 10) not stated (4); Totals Request device versions are generated placeholders (3); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (1); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (4).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 59 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 115 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 12 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 3 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 367 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 252 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 26 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 94 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 34 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 36 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 52 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 6 | - | CODE-RULE-053, SEG-RULE-058 | - |
| Q-03 | Quote is not word-for-word | 32 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (573), 101 (572), 102 (572), 105 (36), 111 (573). Appendix I tables sent in Segment 111: 003 (6), 004 (1), 005 (573), 006 (6), 007 (8), 009 (6), 012 (6), 014 (6), 018 (6), 028 (3), 029 (3), 030 (81), 031 (573), 032 (81), 041 (6), 042 (6), 049 (81), 055 (6), 060 (6), 082 (6).

5 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [new in v2026-5]: "Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81" - about segment 102
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049

Also new or updated, but about other card brands or networks only (not checked for a COMDATA Fleet Fleet run): ELEM-B-RULE-140, CODE-RULE-063, VARINFO-RULE-195, VARINFO-RULE-197, ADDINFO-RULE-046, ADDINFO-RULE-051, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `comdata_fleet_fleet:main:20261130-172403-1545dd` - 21 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:23: NEEDS_SME 9 · REJECTED 6 · CONFIRMED 4 · COMPLIANT 2. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `2619d4f3` | **COMPLIANT** | TC-025038 | NONE | Segment 111 -> Table 078 | `(absent); ProductCode=400, ProductCode=400` | Table 078 constraints apply when Table 078 is sent | VARINFO-RULE-188 | high | Worklist main A1: Opened TD-TC-025038.step1.purchase.json, TD-TC-025038.step2.reversal.json and its sidecar; tables sent: 005, 031, 028, 005, 031, 029, not 078. The rule constrains Table 078 when it is sent and does not require inventing it for this request. | copilot |
| 2 | `7e238c68` | **NEEDS_SME** | TC-025058 | NONE | Segment 111 -> Table 082 | `7704; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A2: Opened TD-TC-025058.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 3 | `a3c84b70` | **COMPLIANT** | TC-025181 | NONE | Segment 111 -> Table 032 | `08001C` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A3: Opened TD-TC-025181.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 4 | `b6e82c33` | **NEEDS_SME** | TC-025181 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A4: Opened TD-TC-025181.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 5 | `d2e4b929` | **NEEDS_SME** | TC-025181 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A5: Opened TD-TC-025181.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 6 | `7b77eea5` | **NEEDS_SME** | TC-025125 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `1028 (step 1 keyed MMYY 1028; Table 005=011)` | BUYPASS-confirmed follow-on card data format for COMDATA Fleet Fleet (if YYMM as for credit, debit and stored value: 2810) | - | medium | Worklist main C1: Opened TD-TC-025125.step1.purchase.json and TD-TC-025125.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1028) and repeats 1028, which read in the storage format YYMM is month 28 - not a valid month. ATL105 states the YYMM f | copilot |
| 7 | `63a19245` | **REJECTED** | TC-025051 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0001 (card type 001)` | An Appendix E-2b financial card type of the fleet card family (001 is listed as '001 BUYPASS fleet Fleet'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-025051.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a COMDATA Fleet Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false posit | copilot |
| 8 | `b432e4a9` | **CONFIRMED** | TC-025264 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `FL count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 9 | `97caf226` | **NEEDS_SME** | TC-025077 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) ->` | BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for COMDATA Fleet Fleet? | - | medium | Worklist main C4: Opened TD-TC-025077.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of COMDATA Fleet Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the  | copilot |
| 10 | `ee2b3db0` | **REJECTED** | TC-025038 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0001 (card type 001)` | An Appendix E-2b financial card type of the fleet card family (001 is listed as '001 BUYPASS fleet Fleet'); not 020 Credit | - | high | Worklist main C5: Opened TD-TC-025038.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a COMDATA Fleet Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false posit | copilot |
| 11 | `a83d954e` | **REJECTED** | TC-025052 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C6: Opened TD-TC-025052.step1.purchase.json, TD-TC-025052.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 12 | `6bfa2c08` | **NEEDS_SME** | TC-025038 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-025038.step1.purchase. | copilot |
| 13 | `98c39e93` | **NEEDS_SME** | TC-025181 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `1129` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C8: Opened TD-TC-025181.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 14 | `31a96d4f` | **NEEDS_SME** | TC-025264 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `FL  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C9: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-025264.step1.aut | copilot |
| 15 | `0ddd1631` | **CONFIRMED** | TC-025267 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5169294386677020` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-025267.step1.auth-only.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not | copilot |
| 16 | `9ff7745a` | **CONFIRMED** | TC-025057 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> EncryptedPINBlockData | `BE8156881E25295470C163F6DE34260A3030` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-025057.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 17 | `f57437b0` | **NEEDS_SME** | TC-025051 | C-05 | Segment 100 -> PromptCode -> CardType | `0001 (001 BUYPASS fleet Fleet); card type 001 in 572 of 572 test data files with a financial Prompt Code` | The Appendix E-2b card type BUYPASS uses for COMDATA Fleet Fleet | - | medium | Additional review (not in the worklist): opened TD-TC-025051.step1.purchase.json and counted the card types of the network's test data. This is the COMDATA Fleet Fleet business requirement (Appendix C authorizer 33 COMDATA Fleet Fleet), but its requests use the card type that Appendix E-2b assigns t | copilot |
| 18 | `fda1712b` | **REJECTED** | TC-025193 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a COMDATA Fleet Fleet card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-025193.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 19 | `4b0b2a50` | **CONFIRMED** | TC-025421 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-025421.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number omitted') targets another rule, so t | copilot |
| 20 | `97b5d426` | **REJECTED** | TC-025181 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a COMDATA Fleet Fleet card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-025181.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 21 | `da9ae72c` | **REJECTED** | TC-025069 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'FL'` | 'FL' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-025069.step1.purchase.json, TD-TC-025069.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC buc | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [result 1]: "every product code in 078 also present in Product Code Data Segment 102"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 2]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 3]: "Table 032 sub-table 11 → Reserved"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 4]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ATL105 2026-3, PDF p.92** [result 6]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **compendium p.274** [result 7]: "001 BUYPASS fleet Fleet"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 8]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.121** [result 9]: "Please refer to the most recent version of the following documents for fleet card processing requirements"
- **compendium p.274** [result 10]: "001 BUYPASS fleet Fleet"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 13]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 14]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **compendium p.274** [result 17]: "001 BUYPASS fleet Fleet"
- **ATL105 2026-3, PDF p.142** [result 18]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **VARINFO-RULE-044** (compendium p.258; spec pI-19) [result 19]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars"
- **ATL105 2026-3, PDF p.142** [result 20]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 21]: "FL Fleet"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,290 files with their SHA-256; 1,290 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl) | `87f3c4dc40c4079e…` | yes |
| [test_data/TD-TC-025125.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step1.purchase.json) | `935388780420762e…` | yes |
| [test_data/TD-TC-025125.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json) | `9b1f99ee91c0d437…` | yes |
| [test_data/TD-TC-025159.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step1.purchase.json) | `1599276ad0bce650…` | yes |
| [test_data/TD-TC-025159.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025159.step2.reversal.json) | `344665f9603e3472…` | yes |
| [test_data/TD-TC-025051.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step1.purchase.json) | `f9b4271014aa62dd…` | yes |
| [test_data/TD-TC-025051.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025051.step2.reversal.json) | `4b594d0bb702c8bb…` | yes |
| [test_data/TD-TC-025193.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json) | `842c34ea2180fcb2…` | yes |
| [test_data/TD-TC-025193.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025193.step2.reversal.json) | `04f2d0603ab1524d…` | yes |
| [test_data/TD-TC-025419.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json) | `77de172861408830…` | yes |
| [test_data/TD-TC-025421.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json) | `6f87e08147197dde…` | yes |
| [test_data/TD-TC-025264.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json) | `f02aec6b71b5958f…` | yes |
| [test_data/TD-TC-025264.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json) | `8139d58008a941d1…` | yes |
| [test_data/TD-TC-025264.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json) | `f079c107de443681…` | yes |
| [test_data/TD-TC-025282.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step1.auth-only.json) | `b89cef9f58a0a9e8…` | yes |
| [test_data/TD-TC-025282.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step2.completion.json) | `5be699a0f6944cab…` | yes |
| [test_data/TD-TC-025282.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025282.step3.totals.json) | `d361b480f874b154…` | yes |
| [test_data/TD-TC-025077.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025077.json) | `b3d4035b21fb3a09…` | yes |
| [test_data/TD-TC-025430.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025430.json) | `0a10291db7eebb29…` | yes |
| [test_data/TD-TC-025038.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step1.purchase.json) | `06b9b4a8acc59de9…` | yes |
| [test_data/TD-TC-025038.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025038.step2.reversal.json) | `a61fe36716fbda03…` | yes |
| [test_data/TD-TC-025069.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step1.purchase.json) | `a4ab8257cc9e2acc…` | yes |
| [test_data/TD-TC-025069.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025069.step2.totals.json) | `7934a144a74884cd…` | yes |
| [test_data/TD-TC-025181.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025181.json) | `4d568ee63d7a911c…` | yes |
| [test_data/TD-TC-025052.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step1.purchase.json) | `5e61237f1295c78a…` | yes |
| [test_data/TD-TC-025052.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json) | `7c5d9ae3976338d2…` | yes |
| [test_data/TD-TC-025057.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025057.json) | `d04ff9f7d242629f…` | yes |

The other 583 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-025125.md](Result_MD_Folder/TC-025125.md) | BR31_TS3_TC11: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025159.md](Result_MD_Folder/TC-025159.md) | BR31_TS4_TC12: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025051.md](Result_MD_Folder/TC-025051.md) | BR31_TS1_TC13: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025193.md](Result_MD_Folder/TC-025193.md) | BR31_TS5_TC12: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025419.md](Result_MD_Folder/TC-025419.md) | BR31_TS13_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025421.md](Result_MD_Folder/TC-025421.md) | BR31_TS17_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025264.md](Result_MD_Folder/TC-025264.md) | BR31_TS7_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025282.md](Result_MD_Folder/TC-025282.md) | BR31_TS8_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025077.md](Result_MD_Folder/TC-025077.md) | BR31_TS1_TC36: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025430.md](Result_MD_Folder/TC-025430.md) | BR31_TS5_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025038.md](Result_MD_Folder/TC-025038.md) | BR31_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025069.md](Result_MD_Folder/TC-025069.md) | BR31_TS1_TC29: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025181.md](Result_MD_Folder/TC-025181.md) | BR31_TS5_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025052.md](Result_MD_Folder/TC-025052.md) | BR31_TS1_TC14: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025057.md](Result_MD_Folder/TC-025057.md) | BR31_TS1_TC18: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-025125-Manual-Validation.md](Manual%20Validation/TC-025125-Manual-Validation.md) | BR31_TS3_TC11: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-025159-Manual-Validation.md](Manual%20Validation/TC-025159-Manual-Validation.md) | BR31_TS4_TC12: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-025051-Manual-Validation.md](Manual%20Validation/TC-025051-Manual-Validation.md) | BR31_TS1_TC13: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-025193-Manual-Validation.md](Manual%20Validation/TC-025193-Manual-Validation.md) | BR31_TS5_TC12: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-025419-Manual-Validation.md](Manual%20Validation/TC-025419-Manual-Validation.md) | BR31_TS13_TC2: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\comdata_fleet_fleet --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\comdata_fleet_fleet" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 368 test cases of the run; this sheet covers the test cases above.

