# The Home Depot Gift Card Stored Value run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md](The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `the_home_depot_gift_card_stored_value` (main run, 542 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [the_home_depot_gift_card_stored_value](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-587408a3ed` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-036074](#tc-036074), [TC-036090](#tc-036090), [TC-036007](#tc-036007), [TC-036106](#tc-036106), [TC-036631](#tc-036631), [TC-036640](#tc-036640), [TC-036019](#tc-036019), [TC-036036](#tc-036036), [TC-036252](#tc-036252), [TC-036006](#tc-036006), [TC-036105](#tc-036105), [TC-036166](#tc-036166), [TC-036641](#tc-036641), [TC-036151](#tc-036151), [TC-036165](#tc-036165), [TC-036420](#tc-036420) |
| AI result | FAIL 16 |
| Readiness | 16 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (542 test cases, 905 test data files: FAIL 541 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `the_home_depot_gift_card_stored_value:main:20261130-170138-62ecd0`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (542 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 32 | more |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 125 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 416 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | Test data defect | 0 | 1 | **new** |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 59 | **new** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 209 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 36 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 539 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 143 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 86 | more |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 540 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 35 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 58 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 8 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 22 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: **D-16**, **C-02**, **D-15**. Gone: D-13, Q-02.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,641 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 74 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 1,141 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 500 |
| D-16 | `FIELD_12` | awaiting_client_value | D-16 (kept) | 73 |
| D-15 | `X_BOUNDARY_NOT_AT_LIMIT` | awaiting_client_value | D-15 (kept) | 1 |

## Defects in this sheet

**In the run** = test cases of the whole run (542) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 59 | 3 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 125 | 8 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 32 | 4 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d4) | 1 | 1 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [5. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d5) | 539 | 15 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [6. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d6) | 416 | 8 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [7. Positive boundary test: the value is not at the documented limit or is not a valid value](#d7) | 1 | 1 | Test data defect | D-15 (new in this run (0 test cases in 27-11)) | High |
| [8. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d8) | 35 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [9. EMV chip data is generated, not captured from a card or simulator](#d9) | 143 | 10 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [10. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d10) | 540 | 15 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [11. Expiry format for stored credentials (entry mode 10) not stated](#d11) | 58 | 3 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [12. Expected Response Code not stated for a step, or several codes accepted](#d12) | 209 | 3 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [13. Totals Request device versions are generated placeholders](#d13) | 86 | 5 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [14. Other points to confirm](#d14) | 22 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [15. Totals: Authorization Only (AO) bucket after the flow](#d15) | 8 | 1 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [16. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d16) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [17. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d17) | 37 | 3 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (59 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 59 test cases of the run with this defect (click to expand)</summary>

[TC-036074](#tc-036074), [TC-036075](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L66), [TC-036076](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L67), [TC-036077](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L68), [TC-036079](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L70), [TC-036080](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L71), [TC-036081](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L72), [TC-036082](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L73), [TC-036083](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L74), [TC-036084](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L75), [TC-036085](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L76), [TC-036086](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036090](#tc-036090), [TC-036091](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L81), [TC-036092](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L82), [TC-036093](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L83), [TC-036095](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L85), [TC-036096](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L86), [TC-036097](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L87), [TC-036098](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L88), [TC-036099](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L89), [TC-036100](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L90), [TC-036101](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L91), [TC-036102](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036106](#tc-036106), [TC-036107](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036108](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L97), [TC-036109](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036111](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036112](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036113](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036114](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L103), [TC-036115](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036116](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036117](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036118](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036298](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L271), [TC-036299](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L272), [TC-036304](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L276), [TC-036306](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L278), [TC-036307](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L279), [TC-036310](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L282), [TC-036311](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L283), [TC-036331](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L299), [TC-036332](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L300), [TC-036337](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L304), [TC-036339](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L306), [TC-036340](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L307), [TC-036343](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L310), [TC-036344](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L311), [TC-036364](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L327), [TC-036365](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L328), [TC-036369](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L332), [TC-036371](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L334), [TC-036372](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L335), [TC-036375](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L338), [TC-036376](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L339), [TC-036594](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L503), [TC-036596](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L505)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036074](#tc-036074) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036074.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json), [TD-TC-036074.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json) |
| [TC-036090](#tc-036090) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036090.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json), [TD-TC-036090.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json) |
| [TC-036106](#tc-036106) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036106.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json), [TD-TC-036106.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036074 | 2 | [TD-TC-036074.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1132` | Card Discretionary Block Data is not valid |
| TC-036090 | 2 | [TD-TC-036090.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1132` | Card Discretionary Block Data is not valid |
| TC-036106 | 2 | [TD-TC-036106.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0229` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `3211` - the expiry as YYMM (the original's MMYY `1132` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Note: test_data_meta/TD-TC-036074.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1132' (November 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3211'; the file repeats '1132', which read as YYMM is month '32' - not a valid month.
- Note: test_data_meta/TD-TC-036106.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0229' (February 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2902'; the file repeats '0229', which read as YYMM is month '29' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-036074](#tc-036074), step 2, `TD-TC-036074.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "1132",
// expected
"CardDiscretionaryBlockData": "3211",  // INFO: the wire message sends AccountNumber '=' this value: 5567296537476119=1132; D-16: expiry as YYMM - the original's MMYY 1132 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (125 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 125 test cases of the run with this defect (click to expand)</summary>

[TC-036007](#tc-036007), [TC-036008](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L3), [TC-036009](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L4), [TC-036010](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L5), [TC-036014](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L9), [TC-036015](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L10), [TC-036024](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L18), [TC-036025](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L19), [TC-036026](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L20), [TC-036027](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L21), [TC-036031](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L25), [TC-036032](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L26), [TC-036042](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L35), [TC-036043](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L36), [TC-036044](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L37), [TC-036045](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L38), [TC-036049](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L42), [TC-036050](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L43), [TC-036058](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L50), [TC-036059](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L51), [TC-036060](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L52), [TC-036061](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L53), [TC-036065](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L57), [TC-036066](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L58), [TC-036074](#tc-036074), [TC-036075](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L66), [TC-036076](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L67), [TC-036077](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L68), [TC-036081](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L72), [TC-036082](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L73), [TC-036090](#tc-036090), [TC-036091](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L81), [TC-036092](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L82), [TC-036093](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L83), [TC-036097](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L87), [TC-036098](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L88), [TC-036106](#tc-036106), [TC-036107](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036108](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L97), [TC-036109](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036113](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036114](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L103), [TC-036122](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L110), [TC-036123](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L111), [TC-036124](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L112), [TC-036125](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L113), [TC-036129](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L117), [TC-036130](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L118), [TC-036149](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L136), [TC-036150](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L137), [TC-036151](#tc-036151), [TC-036152](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036163](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L150), [TC-036171](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L158), [TC-036188](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L174), [TC-036189](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L175), [TC-036190](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L176), [TC-036191](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036203](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L189), [TC-036209](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L195), [TC-036227](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L210), [TC-036228](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L211), [TC-036229](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L212), [TC-036230](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L213), [TC-036239](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L221), [TC-036244](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L226), [TC-036251](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L231), [TC-036252](#tc-036252), [TC-036265](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L243), [TC-036266](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L244), [TC-036267](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L245), [TC-036268](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L246), [TC-036277](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L254), [TC-036282](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L259), [TC-036298](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L271), [TC-036299](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L272), [TC-036300](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L273), [TC-036301](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L274), [TC-036310](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L282), [TC-036315](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L287), [TC-036331](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L299), [TC-036332](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L300), [TC-036333](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L301), [TC-036334](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L302), [TC-036343](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L310), [TC-036348](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L315), [TC-036364](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L327), [TC-036365](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L328), [TC-036366](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L329), [TC-036367](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L330), [TC-036375](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L338), [TC-036379](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L342), [TC-036397](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L355), [TC-036398](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L356), [TC-036399](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L357), [TC-036400](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L358), [TC-036409](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L366), [TC-036414](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L371), [TC-036474](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L412), [TC-036475](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L413), [TC-036494](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L426), [TC-036495](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L427), [TC-036514](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L440), [TC-036515](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L441), [TC-036534](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L454), [TC-036535](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L455), [TC-036554](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L468), [TC-036555](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L469), [TC-036586](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L495), [TC-036588](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L497), [TC-036590](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L499), [TC-036592](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L501), [TC-036594](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L503), [TC-036596](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L505), [TC-036598](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L507), [TC-036629](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L531), [TC-036630](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L532), [TC-036631](#tc-036631), [TC-036632](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L534), [TC-036633](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L535), [TC-036634](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L536), [TC-036636](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L537), [TC-036637](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L538), [TC-036639](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L540), [TC-036640](#tc-036640)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036074](#tc-036074) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036074.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json), [TD-TC-036074.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json) |
| [TC-036090](#tc-036090) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036090.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json), [TD-TC-036090.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json) |
| [TC-036007](#tc-036007) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036007.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json), [TD-TC-036007.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json) |
| [TC-036106](#tc-036106) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036106.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json), [TD-TC-036106.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json) |
| [TC-036631](#tc-036631) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-036631.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json) |
| [TC-036640](#tc-036640) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-036640.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json) |
| [TC-036252](#tc-036252) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 The Home Depot Gift Card Stored Value card (transaction not supported) -> declined | [TD-TC-036252.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json) |
| [TC-036151](#tc-036151) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-036151.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json), [TD-TC-036151.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036074 | 1 | [TD-TC-036074.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036074 | 2 | [TD-TC-036074.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036090 | 1 | [TD-TC-036090.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036090 | 2 | [TD-TC-036090.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036007 | 1 | [TD-TC-036007.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036007 | 2 | [TD-TC-036007.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036106 | 1 | [TD-TC-036106.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036106 | 1 | [TD-TC-036106.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-036106 | 2 | [TD-TC-036106.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036106 | 2 | [TD-TC-036106.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-036631 | 1 | [TD-TC-036631.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L10) → `Standard Message Data Segment → PromptCode` | `Q078` | Prompt Code is not valid |
| TC-036631 | 1 | [TD-TC-036631.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-036631 | 1 | [TD-TC-036631.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-036640 | 1 | [TD-TC-036640.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L10) → `Standard Message Data Segment → PromptCode` | `E078` | Prompt Code is not valid |
| TC-036640 | 1 | [TD-TC-036640.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `(empty)` | The card data is empty (Card Discretionary Block Data) |
| TC-036252 | 1 | [TD-TC-036252.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json#L10) → `Standard Message Data Segment → PromptCode` | `C078` | Prompt Code is not valid |
| TC-036151 | 1 | [TD-TC-036151.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-036151 | 2 | [TD-TC-036151.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type 'Q' = Recharge Card; Card Type '078' = see Appendix E.
- Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.
- Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '078' = see Appendix E.
- Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '078' = see Appendix E.
- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.

### Why this is a defect

- '0078' has Card Type '078', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- 'Q078' has Transaction Type 'Q', which does not fit a purchase step (expected 0 or 4); has Card Type '078', not 020 (Credit).
- This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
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
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." ([ATL105 text line 30379](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30379))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "E Balance Inquiry Balance Inquiry—Credit, EBT cash benefits and stored value card" ([ATL105 text line 29440](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29440))
- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." ([ATL105 text line 21708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21708))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)" ([ATL105 text line 29411](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29411))

**Test data excerpt - [TC-036074](#tc-036074), step 1, `TD-TC-036074.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-036019](#tc-036019), [TC-036020](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036036](#tc-036036), [TC-036037](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036054](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036055](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L48), [TC-036070](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036071](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L63), [TC-036086](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036087](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L78), [TC-036102](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036103](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L93), [TC-036118](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036119](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036134](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036135](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L123), [TC-036165](#tc-036165), [TC-036166](#tc-036166), [TC-036205](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036206](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036241](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036242](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L224), [TC-036279](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L256), [TC-036280](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L257), [TC-036312](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L284), [TC-036313](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L285), [TC-036345](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L312), [TC-036346](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L313), [TC-036377](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L340), [TC-036378](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L341), [TC-036411](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L368), [TC-036412](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L369)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036019](#tc-036019) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036019.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json), [TD-TC-036019.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json), [TD-TC-036019.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json) |
| [TC-036036](#tc-036036) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036036.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json), [TD-TC-036036.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json), [TD-TC-036036.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json) |
| [TC-036166](#tc-036166) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036166.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json), [TD-TC-036166.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json) |
| [TC-036165](#tc-036165) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036165.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json), [TD-TC-036165.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json), [TD-TC-036165.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036019 | 3 | [TD-TC-036019.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-036036 | 3 | [TD-TC-036036.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-036166 | 2 | [TD-TC-036166.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-036165 | 3 | [TD-TC-036165.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-036019](#tc-036019), step 3, `TD-TC-036019.step3.totals.json` (selected fields, actual then expected):**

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

[TC-036252](#tc-036252)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036252](#tc-036252) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 The Home Depot Gift Card Stored Value card (transaction not supported) -> declined | [TD-TC-036252.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036252 | - | test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 The Home Depot Gift Card Stored Value card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-036252](#tc-036252), step 1, `TD-TC-036252.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d5"></a>

## Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (539 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 539 test cases of the run with this defect (click to expand)</summary>

[TC-036006](#tc-036006), [TC-036007](#tc-036007), [TC-036008](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L3), [TC-036009](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L4), [TC-036010](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L5), [TC-036011](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L6), [TC-036012](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L7), [TC-036013](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L8), [TC-036014](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L9), [TC-036015](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L10), [TC-036016](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L11), [TC-036017](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L12), [TC-036018](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L13), [TC-036019](#tc-036019), [TC-036020](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036021](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L16), [TC-036023](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L17), [TC-036024](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L18), [TC-036025](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L19), [TC-036026](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L20), [TC-036027](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L21), [TC-036028](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L22), [TC-036029](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L23), [TC-036030](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L24), [TC-036031](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L25), [TC-036032](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L26), [TC-036033](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L27), [TC-036034](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L28), [TC-036035](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L29), [TC-036036](#tc-036036), [TC-036037](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036038](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L32), [TC-036040](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L33), [TC-036041](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L34), [TC-036042](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L35), [TC-036043](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L36), [TC-036044](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L37), [TC-036045](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L38), [TC-036046](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L39), [TC-036047](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L40), [TC-036048](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L41), [TC-036049](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L42), [TC-036050](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L43), [TC-036051](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L44), [TC-036052](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L45), [TC-036053](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L46), [TC-036054](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036055](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L48), [TC-036057](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L49), [TC-036058](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L50), [TC-036059](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L51), [TC-036060](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L52), [TC-036061](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L53), [TC-036062](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L54), [TC-036063](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L55), [TC-036064](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L56), [TC-036065](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L57), [TC-036066](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L58), [TC-036067](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L59), [TC-036068](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L60), [TC-036069](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L61), [TC-036070](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036071](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L63), [TC-036073](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L64), [TC-036074](#tc-036074), [TC-036075](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L66), [TC-036076](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L67), [TC-036077](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L68), [TC-036078](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L69), [TC-036079](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L70), [TC-036080](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L71), [TC-036081](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L72), [TC-036082](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L73), [TC-036083](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L74), [TC-036084](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L75), [TC-036085](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L76), [TC-036086](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036087](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L78), [TC-036089](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L79), [TC-036090](#tc-036090), [TC-036091](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L81), [TC-036092](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L82), [TC-036093](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L83), [TC-036094](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L84), [TC-036095](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L85), [TC-036096](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L86), [TC-036097](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L87), [TC-036098](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L88), [TC-036099](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L89), [TC-036100](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L90), [TC-036101](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L91), [TC-036102](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036103](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L93), [TC-036105](#tc-036105), [TC-036106](#tc-036106), [TC-036107](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036108](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L97), [TC-036109](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036110](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L99), [TC-036111](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036112](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036113](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036114](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L103), [TC-036115](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036116](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036117](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036118](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036119](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036121](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L109), [TC-036122](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L110), [TC-036123](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L111), [TC-036124](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L112), [TC-036125](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L113), [TC-036126](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L114), [TC-036127](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L115), [TC-036128](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L116), [TC-036129](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L117), [TC-036130](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L118), [TC-036131](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L119), [TC-036132](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L120), [TC-036133](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L121), [TC-036134](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036135](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L123), [TC-036137](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L124), [TC-036138](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L125), [TC-036139](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L126), [TC-036140](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L127), [TC-036141](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L128), [TC-036142](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L129), [TC-036143](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L130), [TC-036144](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L131), [TC-036145](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L132), [TC-036146](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L133), [TC-036147](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L134), [TC-036148](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L135), [TC-036149](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L136), [TC-036150](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L137), [TC-036151](#tc-036151), [TC-036152](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036153](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L140), [TC-036154](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L141), [TC-036155](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L142), [TC-036156](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L143), [TC-036157](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036158](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036159](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L146), [TC-036160](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L147), [TC-036161](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L148), [TC-036162](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L149), [TC-036163](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L150), [TC-036164](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036165](#tc-036165), [TC-036166](#tc-036166), [TC-036167](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L154), [TC-036168](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L155), [TC-036169](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L156), [TC-036170](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L157), [TC-036171](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L158), [TC-036172](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L159), [TC-036173](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L160), [TC-036175](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L161), [TC-036176](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L162), [TC-036177](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L163), [TC-036178](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L164), [TC-036179](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L165), [TC-036180](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L166), [TC-036181](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L167), [TC-036182](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L168), [TC-036183](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L169), [TC-036184](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L170), [TC-036185](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L171), [TC-036186](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L172), [TC-036187](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L173), [TC-036188](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L174), [TC-036189](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L175), [TC-036190](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L176), [TC-036191](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036192](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L178), [TC-036193](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L179), [TC-036194](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L180), [TC-036195](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L181), [TC-036196](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L182), [TC-036197](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036198](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036199](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L185), [TC-036200](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L186), [TC-036201](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L187), [TC-036202](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L188), [TC-036203](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L189), [TC-036204](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036205](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036206](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036207](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L193), [TC-036208](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L194), [TC-036209](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L195), [TC-036210](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L196), [TC-036211](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L197), [TC-036213](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L198), [TC-036214](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L199), [TC-036215](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L200), [TC-036216](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L201), [TC-036218](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L202), [TC-036219](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L203), [TC-036220](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L204), [TC-036221](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L205), [TC-036223](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L206), [TC-036224](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L207), [TC-036225](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L208), [TC-036226](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L209), [TC-036227](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L210), [TC-036228](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L211), [TC-036229](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L212), [TC-036230](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L213), [TC-036231](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L214), [TC-036233](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L215), [TC-036234](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L216), [TC-036235](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L217), [TC-036236](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L218), [TC-036237](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L219), [TC-036238](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L220), [TC-036239](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L221), [TC-036240](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L222), [TC-036241](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036242](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L224), [TC-036243](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L225), [TC-036244](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L226), [TC-036245](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L227), [TC-036246](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L228), [TC-036249](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L229), [TC-036250](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L230), [TC-036251](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L231), [TC-036252](#tc-036252), [TC-036253](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L233), [TC-036254](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L234), [TC-036256](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L235), [TC-036257](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L236), [TC-036258](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L237), [TC-036259](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L238), [TC-036261](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L239), [TC-036262](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L240), [TC-036263](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L241), [TC-036264](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L242), [TC-036265](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L243), [TC-036266](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L244), [TC-036267](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L245), [TC-036268](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L246), [TC-036269](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L247), [TC-036271](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L248), [TC-036272](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L249), [TC-036273](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L250) and 289 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036074](#tc-036074) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036074.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json), [TD-TC-036074.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json) |
| [TC-036090](#tc-036090) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036090.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json), [TD-TC-036090.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json) |
| [TC-036007](#tc-036007) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036007.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json), [TD-TC-036007.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json) |
| [TC-036106](#tc-036106) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036106.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json), [TD-TC-036106.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json) |
| [TC-036640](#tc-036640) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-036640.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json) |
| [TC-036019](#tc-036019) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036019.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json), [TD-TC-036019.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json), [TD-TC-036019.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json) |
| [TC-036036](#tc-036036) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036036.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json), [TD-TC-036036.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json), [TD-TC-036036.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json) |
| [TC-036252](#tc-036252) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 The Home Depot Gift Card Stored Value card (transaction not supported) -> declined | [TD-TC-036252.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json) |
| [TC-036006](#tc-036006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036006.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json) |
| [TC-036105](#tc-036105) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036105.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json) |
| [TC-036166](#tc-036166) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036166.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json), [TD-TC-036166.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json) |
| [TC-036641](#tc-036641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-036641.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json) |
| + 3 more: [TC-036151](#tc-036151), [TC-036165](#tc-036165), [TC-036420](#tc-036420) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036074 | - | [TD-TC-036074.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L9), [TD-TC-036074.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036090 | - | [TD-TC-036090.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json#L9), [TD-TC-036090.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036007 | - | [TD-TC-036007.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L9), [TD-TC-036007.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036106 | - | [TD-TC-036106.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L9), [TD-TC-036106.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036640 | - | [TD-TC-036640.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036019 | - | [TD-TC-036019.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L9), [TD-TC-036019.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036036 | - | [TD-TC-036036.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L9), [TD-TC-036036.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036252 | - | [TD-TC-036252.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036006 | - | [TD-TC-036006.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036105 | - | [TD-TC-036105.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036166 | - | [TD-TC-036166.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036641 | - | [TD-TC-036641.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036151 | - | [TD-TC-036151.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json#L9), [TD-TC-036151.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036165 | - | [TD-TC-036165.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json#L9), [TD-TC-036165.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036420 | - | [TD-TC-036420.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-036074](#tc-036074), step 1, `TD-TC-036074.step1.purchase.json` (selected fields, actual then expected):**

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

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (416 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 416 test cases of the run with this defect (click to expand)</summary>

[TC-036006](#tc-036006), [TC-036011](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L6), [TC-036012](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L7), [TC-036013](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L8), [TC-036016](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L11), [TC-036017](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L12), [TC-036018](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L13), [TC-036019](#tc-036019), [TC-036020](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036021](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L16), [TC-036023](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L17), [TC-036028](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L22), [TC-036029](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L23), [TC-036030](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L24), [TC-036033](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L27), [TC-036034](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L28), [TC-036035](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L29), [TC-036036](#tc-036036), [TC-036037](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036038](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L32), [TC-036040](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L33), [TC-036041](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L34), [TC-036046](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L39), [TC-036047](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L40), [TC-036048](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L41), [TC-036051](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L44), [TC-036052](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L45), [TC-036053](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L46), [TC-036054](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036055](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L48), [TC-036057](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L49), [TC-036062](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L54), [TC-036063](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L55), [TC-036064](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L56), [TC-036067](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L59), [TC-036068](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L60), [TC-036069](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L61), [TC-036070](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036071](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L63), [TC-036073](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L64), [TC-036078](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L69), [TC-036079](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L70), [TC-036080](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L71), [TC-036083](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L74), [TC-036084](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L75), [TC-036085](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L76), [TC-036086](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036087](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L78), [TC-036089](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L79), [TC-036094](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L84), [TC-036095](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L85), [TC-036096](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L86), [TC-036099](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L89), [TC-036100](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L90), [TC-036101](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L91), [TC-036102](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036103](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L93), [TC-036105](#tc-036105), [TC-036110](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L99), [TC-036111](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036112](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036115](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036116](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036117](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036118](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036119](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036121](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L109), [TC-036126](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L114), [TC-036127](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L115), [TC-036128](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L116), [TC-036131](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L119), [TC-036132](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L120), [TC-036133](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L121), [TC-036134](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036135](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L123), [TC-036137](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L124), [TC-036138](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L125), [TC-036139](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L126), [TC-036140](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L127), [TC-036141](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L128), [TC-036142](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L129), [TC-036143](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L130), [TC-036144](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L131), [TC-036145](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L132), [TC-036146](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L133), [TC-036147](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L134), [TC-036148](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L135), [TC-036153](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L140), [TC-036154](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L141), [TC-036155](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L142), [TC-036156](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L143), [TC-036157](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036158](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036159](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L146), [TC-036160](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L147), [TC-036161](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L148), [TC-036162](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L149), [TC-036164](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036165](#tc-036165), [TC-036166](#tc-036166), [TC-036167](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L154), [TC-036168](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L155), [TC-036169](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L156), [TC-036170](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L157), [TC-036172](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L159), [TC-036173](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L160), [TC-036175](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L161), [TC-036176](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L162), [TC-036177](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L163), [TC-036178](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L164), [TC-036179](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L165), [TC-036180](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L166), [TC-036181](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L167), [TC-036182](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L168), [TC-036183](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L169), [TC-036184](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L170), [TC-036185](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L171), [TC-036186](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L172), [TC-036187](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L173), [TC-036192](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L178), [TC-036193](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L179), [TC-036194](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L180), [TC-036195](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L181), [TC-036196](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L182), [TC-036197](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036198](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036199](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L185), [TC-036200](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L186), [TC-036201](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L187), [TC-036202](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L188), [TC-036204](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036205](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036206](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036207](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L193), [TC-036208](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L194), [TC-036210](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L196), [TC-036211](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L197), [TC-036213](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L198), [TC-036214](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L199), [TC-036215](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L200), [TC-036216](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L201), [TC-036218](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L202), [TC-036219](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L203), [TC-036220](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L204), [TC-036221](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L205), [TC-036223](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L206), [TC-036224](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L207), [TC-036225](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L208), [TC-036226](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L209), [TC-036231](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L214), [TC-036233](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L215), [TC-036234](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L216), [TC-036235](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L217), [TC-036236](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L218), [TC-036237](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L219), [TC-036238](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L220), [TC-036240](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L222), [TC-036241](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036242](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L224), [TC-036243](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L225), [TC-036245](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L227), [TC-036246](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L228), [TC-036249](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L229), [TC-036250](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L230), [TC-036253](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L233), [TC-036254](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L234), [TC-036256](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L235), [TC-036257](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L236), [TC-036258](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L237), [TC-036259](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L238), [TC-036261](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L239), [TC-036262](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L240), [TC-036263](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L241), [TC-036264](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L242), [TC-036269](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L247), [TC-036271](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L248), [TC-036272](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L249), [TC-036273](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L250), [TC-036274](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L251), [TC-036275](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L252), [TC-036276](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L253), [TC-036278](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L255), [TC-036279](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L256), [TC-036280](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L257), [TC-036281](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L258), [TC-036283](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L260), [TC-036284](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L261), [TC-036287](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L262), [TC-036289](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L263), [TC-036290](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L264), [TC-036291](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L265), [TC-036292](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L266), [TC-036294](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L267), [TC-036295](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L268), [TC-036296](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L269), [TC-036297](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L270), [TC-036302](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L275), [TC-036304](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L276), [TC-036305](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L277), [TC-036306](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L278), [TC-036307](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L279), [TC-036308](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L280), [TC-036309](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L281), [TC-036311](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L283), [TC-036312](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L284), [TC-036313](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L285), [TC-036314](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L286), [TC-036316](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L288), [TC-036317](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L289), [TC-036320](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L290), [TC-036322](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L291), [TC-036323](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L292), [TC-036324](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L293), [TC-036325](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L294), [TC-036327](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L295), [TC-036328](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L296), [TC-036329](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L297), [TC-036330](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L298), [TC-036335](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L303), [TC-036337](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L304), [TC-036338](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L305), [TC-036339](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L306), [TC-036340](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L307), [TC-036341](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L308), [TC-036342](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L309), [TC-036344](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L311), [TC-036345](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L312), [TC-036346](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L313), [TC-036347](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L314), [TC-036349](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L316), [TC-036350](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L317), [TC-036353](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L318), [TC-036355](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L319), [TC-036356](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L320), [TC-036357](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L321), [TC-036358](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L322), [TC-036360](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L323), [TC-036361](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L324), [TC-036362](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L325), [TC-036363](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L326), [TC-036368](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L331), [TC-036369](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L332), [TC-036370](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L333), [TC-036371](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L334), [TC-036372](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L335), [TC-036373](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L336), [TC-036374](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L337), [TC-036376](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L339), [TC-036377](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L340), [TC-036378](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L341) and 166 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036019](#tc-036019) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036019.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json), [TD-TC-036019.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json), [TD-TC-036019.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json) |
| [TC-036036](#tc-036036) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036036.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json), [TD-TC-036036.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json), [TD-TC-036036.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json) |
| [TC-036006](#tc-036006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036006.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json) |
| [TC-036105](#tc-036105) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036105.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json) |
| [TC-036166](#tc-036166) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036166.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json), [TD-TC-036166.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json) |
| [TC-036641](#tc-036641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-036641.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json) |
| [TC-036165](#tc-036165) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036165.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json), [TD-TC-036165.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json), [TD-TC-036165.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json) |
| [TC-036420](#tc-036420) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-036420.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json), [TD-TC-036420.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036019 | 1 | [TD-TC-036019.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036019 | 2 | [TD-TC-036019.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036036 | 1 | [TD-TC-036036.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036036 | 2 | [TD-TC-036036.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036006 | 1 | [TD-TC-036006.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036105 | 1 | [TD-TC-036105.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036105 | 1 | [TD-TC-036105.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-036166 | 1 | [TD-TC-036166.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-036166 | 2 | [TD-TC-036166.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `AO  ` | Card Label (Totals) is not valid |
| TC-036641 | 1 | [TD-TC-036641.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036165 | 1 | [TD-TC-036165.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-036165 | 2 | [TD-TC-036165.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036420 | 1 | [TD-TC-036420.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7078` | Prompt Code is not valid |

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

**Test data excerpt - [TC-036019](#tc-036019), step 1, `TD-TC-036019.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-036641](#tc-036641)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036641](#tc-036641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-036641.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036641 | 1 | [TD-TC-036641.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533733344274106` | Account Number is not at its documented maximum length |

### Expected behavior

- A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.

### Why this is a defect

- Note: test_data_meta/TD-TC-036641.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5533733344274106' has 16, so the boundary is not tested.

### Acceptance criteria

- Send a valid value of exactly the documented maximum length; if no such value can be approved (a MasterCard card number is 16 digits, not 24), drop the positive boundary test.

**Specification reference (ATL105, word for word):**

- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))

**Test data excerpt - [TC-036641](#tc-036641), step 1, `TD-TC-036641.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5533733344274106",
// expected
"AccountNumber": "5533733344274106",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
```

<a id="d8"></a>

## Defect 8: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (35 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 35 test cases of the run with this defect (click to expand)</summary>

[TC-036008](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L3), [TC-036010](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L5), [TC-036025](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L19), [TC-036027](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L21), [TC-036043](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L36), [TC-036045](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L38), [TC-036059](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L51), [TC-036061](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L53), [TC-036075](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L66), [TC-036077](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L68), [TC-036091](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L81), [TC-036093](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L83), [TC-036107](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036109](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036123](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L111), [TC-036125](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L113), [TC-036150](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L137), [TC-036152](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036189](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L175), [TC-036191](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036228](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L211), [TC-036230](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L213), [TC-036266](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L244), [TC-036268](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L246), [TC-036299](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L272), [TC-036301](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L274), [TC-036332](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L300), [TC-036334](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L302), [TC-036365](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L328), [TC-036367](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L330), [TC-036398](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L356), [TC-036400](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L358), [TC-036631](#tc-036631), [TC-036632](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L534), [TC-036638](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L539)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036631](#tc-036631) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-036631.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036631 | 1 | [TD-TC-036631.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-036631](#tc-036631), step 1, `TD-TC-036631.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "055",
// expected
"SegmentLength": "055",  // C-07: recalculate: 055 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "",
// expected
"TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step None ('Populate Terminal Identifier.') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step None)
```

<a id="d9"></a>

## Defect 9: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 10 shown (143 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 143 test cases of the run with this defect (click to expand)</summary>

[TC-036006](#tc-036006), [TC-036007](#tc-036007), [TC-036008](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L3), [TC-036009](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L4), [TC-036010](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L5), [TC-036011](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L6), [TC-036012](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L7), [TC-036013](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L8), [TC-036014](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L9), [TC-036015](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L10), [TC-036016](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L11), [TC-036017](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L12), [TC-036018](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L13), [TC-036019](#tc-036019), [TC-036020](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036021](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L16), [TC-036023](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L17), [TC-036024](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L18), [TC-036025](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L19), [TC-036026](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L20), [TC-036027](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L21), [TC-036028](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L22), [TC-036029](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L23), [TC-036030](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L24), [TC-036031](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L25), [TC-036032](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L26), [TC-036033](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L27), [TC-036034](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L28), [TC-036035](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L29), [TC-036036](#tc-036036), [TC-036037](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036038](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L32), [TC-036137](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L124), [TC-036138](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L125), [TC-036139](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L126), [TC-036140](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L127), [TC-036141](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L128), [TC-036142](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L129), [TC-036143](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L130), [TC-036144](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L131), [TC-036145](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L132), [TC-036146](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L133), [TC-036147](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L134), [TC-036148](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L135), [TC-036149](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L136), [TC-036150](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L137), [TC-036151](#tc-036151), [TC-036152](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036153](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L140), [TC-036154](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L141), [TC-036155](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L142), [TC-036156](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L143), [TC-036157](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036158](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036159](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L146), [TC-036160](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L147), [TC-036161](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L148), [TC-036162](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L149), [TC-036163](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L150), [TC-036164](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036165](#tc-036165), [TC-036166](#tc-036166), [TC-036167](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L154), [TC-036168](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L155), [TC-036169](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L156), [TC-036170](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L157), [TC-036171](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L158), [TC-036172](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L159), [TC-036173](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L160), [TC-036175](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L161), [TC-036176](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L162), [TC-036177](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L163), [TC-036178](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L164), [TC-036179](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L165), [TC-036180](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L166), [TC-036181](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L167), [TC-036182](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L168), [TC-036183](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L169), [TC-036184](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L170), [TC-036185](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L171), [TC-036186](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L172), [TC-036187](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L173), [TC-036188](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L174), [TC-036189](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L175), [TC-036190](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L176), [TC-036191](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036192](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L178), [TC-036193](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L179), [TC-036194](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L180), [TC-036195](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L181), [TC-036196](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L182), [TC-036197](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036198](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036199](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L185), [TC-036200](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L186), [TC-036201](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L187), [TC-036202](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L188), [TC-036203](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L189), [TC-036204](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036205](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036206](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036207](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L193), [TC-036208](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L194), [TC-036209](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L195), [TC-036210](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L196), [TC-036211](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L197), [TC-036213](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L198), [TC-036419](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L374), [TC-036420](#tc-036420), [TC-036421](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L376), [TC-036423](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L377), [TC-036424](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L378), [TC-036425](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L379), [TC-036445](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L392), [TC-036446](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L393), [TC-036447](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L394), [TC-036449](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L395), [TC-036450](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L396), [TC-036451](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L397), [TC-036571](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L480), [TC-036572](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L481), [TC-036578](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L487), [TC-036579](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L488), [TC-036585](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L494), [TC-036586](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L495), [TC-036587](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L496), [TC-036588](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L497), [TC-036599](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L508), [TC-036600](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L509), [TC-036602](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L510), [TC-036603](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L511), [TC-036615](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L517), [TC-036616](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L518), [TC-036622](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L524), [TC-036623](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L525), [TC-036630](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L532), [TC-036632](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L534), [TC-036633](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L535), [TC-036634](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L536), [TC-036636](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L537), [TC-036637](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L538), [TC-036640](#tc-036640), [TC-036641](#tc-036641)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036007](#tc-036007) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036007.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json), [TD-TC-036007.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json) |
| [TC-036640](#tc-036640) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-036640.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json) |
| [TC-036019](#tc-036019) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036019.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json), [TD-TC-036019.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json), [TD-TC-036019.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json) |
| [TC-036036](#tc-036036) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036036.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json), [TD-TC-036036.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json), [TD-TC-036036.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json) |
| [TC-036006](#tc-036006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036006.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json) |
| [TC-036166](#tc-036166) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036166.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json), [TD-TC-036166.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json) |
| [TC-036641](#tc-036641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-036641.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json) |
| [TC-036151](#tc-036151) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-036151.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json), [TD-TC-036151.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json) |
| [TC-036165](#tc-036165) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036165.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json), [TD-TC-036165.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json), [TD-TC-036165.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json) |
| [TC-036420](#tc-036420) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-036420.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json), [TD-TC-036420.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036007 | - | [TD-TC-036007.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036007 | - | [TD-TC-036007.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=84FFAEC92C4B7F7F, 9F36=C69A, 9F37=2C9F4580, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036640 | - | [TD-TC-036640.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036640 | - | [TD-TC-036640.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=807AC93A64A896A5, 9F36=2D11, 9F37=4E17B244, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036640 | - | [TD-TC-036640.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-036019 | - | [TD-TC-036019.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036019 | - | [TD-TC-036019.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=D272CF486F703E83, 9F36=57BA, 9F37=9B37050C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036036 | - | [TD-TC-036036.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036036 | - | [TD-TC-036036.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=8F29B8BFE8E92763, 9F36=AF44, 9F37=6674B71B, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036036 | - | [TD-TC-036036.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-036006 | - | [TD-TC-036006.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036006 | - | [TD-TC-036006.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=F9D19EDA83C6451E, 9F36=CE3B, 9F37=9193BCA4, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036166 | - | [TD-TC-036166.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036166 | - | [TD-TC-036166.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=2B00D286D04C8ECC, 9F36=8F72, 9F37=C88DF0CE, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036641 | - | [TD-TC-036641.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036641 | - | [TD-TC-036641.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=770702ED459CCFA6, 9F36=7A67, 9F37=A71995D1, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036641 | - | [TD-TC-036641.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-036151 | - | [TD-TC-036151.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036151 | - | [TD-TC-036151.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=88771A1601C2E2BC, 9F36=A3A2, 9F37=A029D192, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036165 | - | [TD-TC-036165.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036165 | - | [TD-TC-036165.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=BF90BE203600FE87, 9F36=B411, 9F37=CF35CB57, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036420 | - | [TD-TC-036420.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036420 | - | [TD-TC-036420.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=8C0488FDB09A61BB, 9F36=AD42, 9F37=D792CE5C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (540 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 540 test cases of the run with this defect (click to expand)</summary>

[TC-036006](#tc-036006), [TC-036007](#tc-036007), [TC-036008](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L3), [TC-036009](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L4), [TC-036010](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L5), [TC-036011](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L6), [TC-036012](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L7), [TC-036013](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L8), [TC-036014](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L9), [TC-036015](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L10), [TC-036016](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L11), [TC-036017](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L12), [TC-036018](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L13), [TC-036019](#tc-036019), [TC-036020](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036021](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L16), [TC-036023](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L17), [TC-036024](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L18), [TC-036025](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L19), [TC-036026](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L20), [TC-036027](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L21), [TC-036028](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L22), [TC-036029](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L23), [TC-036030](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L24), [TC-036031](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L25), [TC-036032](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L26), [TC-036033](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L27), [TC-036034](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L28), [TC-036035](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L29), [TC-036036](#tc-036036), [TC-036037](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036038](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L32), [TC-036040](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L33), [TC-036041](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L34), [TC-036042](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L35), [TC-036043](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L36), [TC-036044](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L37), [TC-036045](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L38), [TC-036046](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L39), [TC-036047](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L40), [TC-036048](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L41), [TC-036049](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L42), [TC-036050](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L43), [TC-036051](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L44), [TC-036052](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L45), [TC-036053](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L46), [TC-036054](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036055](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L48), [TC-036057](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L49), [TC-036058](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L50), [TC-036059](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L51), [TC-036060](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L52), [TC-036061](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L53), [TC-036062](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L54), [TC-036063](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L55), [TC-036064](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L56), [TC-036065](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L57), [TC-036066](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L58), [TC-036067](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L59), [TC-036068](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L60), [TC-036069](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L61), [TC-036070](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036071](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L63), [TC-036073](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L64), [TC-036074](#tc-036074), [TC-036075](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L66), [TC-036076](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L67), [TC-036077](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L68), [TC-036078](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L69), [TC-036079](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L70), [TC-036080](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L71), [TC-036081](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L72), [TC-036082](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L73), [TC-036083](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L74), [TC-036084](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L75), [TC-036085](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L76), [TC-036086](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036087](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L78), [TC-036089](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L79), [TC-036090](#tc-036090), [TC-036091](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L81), [TC-036092](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L82), [TC-036093](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L83), [TC-036094](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L84), [TC-036095](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L85), [TC-036096](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L86), [TC-036097](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L87), [TC-036098](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L88), [TC-036099](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L89), [TC-036100](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L90), [TC-036101](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L91), [TC-036102](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036103](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L93), [TC-036105](#tc-036105), [TC-036106](#tc-036106), [TC-036107](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036108](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L97), [TC-036109](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036110](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L99), [TC-036111](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036112](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036113](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036114](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L103), [TC-036115](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036116](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036117](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036118](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036119](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036121](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L109), [TC-036122](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L110), [TC-036123](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L111), [TC-036124](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L112), [TC-036125](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L113), [TC-036126](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L114), [TC-036127](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L115), [TC-036128](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L116), [TC-036129](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L117), [TC-036130](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L118), [TC-036131](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L119), [TC-036132](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L120), [TC-036133](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L121), [TC-036134](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036135](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L123), [TC-036137](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L124), [TC-036138](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L125), [TC-036139](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L126), [TC-036140](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L127), [TC-036141](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L128), [TC-036142](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L129), [TC-036143](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L130), [TC-036144](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L131), [TC-036145](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L132), [TC-036146](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L133), [TC-036147](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L134), [TC-036148](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L135), [TC-036149](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L136), [TC-036150](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L137), [TC-036151](#tc-036151), [TC-036152](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036153](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L140), [TC-036154](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L141), [TC-036155](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L142), [TC-036156](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L143), [TC-036157](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036158](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036159](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L146), [TC-036160](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L147), [TC-036161](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L148), [TC-036162](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L149), [TC-036163](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L150), [TC-036164](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036165](#tc-036165), [TC-036166](#tc-036166), [TC-036167](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L154), [TC-036168](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L155), [TC-036169](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L156), [TC-036170](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L157), [TC-036171](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L158), [TC-036172](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L159), [TC-036173](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L160), [TC-036175](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L161), [TC-036176](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L162), [TC-036177](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L163), [TC-036178](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L164), [TC-036179](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L165), [TC-036180](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L166), [TC-036181](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L167), [TC-036182](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L168), [TC-036183](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L169), [TC-036184](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L170), [TC-036185](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L171), [TC-036186](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L172), [TC-036187](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L173), [TC-036188](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L174), [TC-036189](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L175), [TC-036190](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L176), [TC-036191](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036192](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L178), [TC-036193](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L179), [TC-036194](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L180), [TC-036195](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L181), [TC-036196](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L182), [TC-036197](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036198](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036199](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L185), [TC-036200](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L186), [TC-036201](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L187), [TC-036202](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L188), [TC-036203](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L189), [TC-036204](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036205](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036206](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036207](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L193), [TC-036208](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L194), [TC-036209](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L195), [TC-036210](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L196), [TC-036211](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L197), [TC-036213](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L198), [TC-036214](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L199), [TC-036215](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L200), [TC-036216](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L201), [TC-036218](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L202), [TC-036219](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L203), [TC-036220](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L204), [TC-036221](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L205), [TC-036223](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L206), [TC-036224](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L207), [TC-036225](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L208), [TC-036226](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L209), [TC-036227](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L210), [TC-036228](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L211), [TC-036229](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L212), [TC-036230](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L213), [TC-036231](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L214), [TC-036233](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L215), [TC-036234](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L216), [TC-036235](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L217), [TC-036236](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L218), [TC-036237](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L219), [TC-036238](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L220), [TC-036239](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L221), [TC-036240](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L222), [TC-036241](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036242](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L224), [TC-036243](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L225), [TC-036244](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L226), [TC-036245](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L227), [TC-036246](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L228), [TC-036249](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L229), [TC-036250](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L230), [TC-036251](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L231), [TC-036252](#tc-036252), [TC-036253](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L233), [TC-036254](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L234), [TC-036256](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L235), [TC-036257](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L236), [TC-036258](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L237), [TC-036259](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L238), [TC-036261](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L239), [TC-036262](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L240), [TC-036263](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L241), [TC-036264](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L242), [TC-036265](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L243), [TC-036266](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L244), [TC-036267](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L245), [TC-036268](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L246), [TC-036269](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L247), [TC-036271](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L248), [TC-036272](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L249), [TC-036273](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L250) and 290 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036074](#tc-036074) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036074.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json), [TD-TC-036074.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json) |
| [TC-036090](#tc-036090) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036090.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json), [TD-TC-036090.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json) |
| [TC-036007](#tc-036007) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036007.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json), [TD-TC-036007.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json) |
| [TC-036106](#tc-036106) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036106.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json), [TD-TC-036106.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json) |
| [TC-036631](#tc-036631) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-036631.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json) |
| [TC-036019](#tc-036019) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036019.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json), [TD-TC-036019.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json), [TD-TC-036019.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json) |
| [TC-036036](#tc-036036) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036036.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json), [TD-TC-036036.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json), [TD-TC-036036.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json) |
| [TC-036252](#tc-036252) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 The Home Depot Gift Card Stored Value card (transaction not supported) -> declined | [TD-TC-036252.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json) |
| [TC-036006](#tc-036006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036006.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json) |
| [TC-036105](#tc-036105) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036105.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json) |
| [TC-036166](#tc-036166) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036166.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json), [TD-TC-036166.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json) |
| [TC-036641](#tc-036641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-036641.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json) |
| + 3 more: [TC-036151](#tc-036151), [TC-036165](#tc-036165), [TC-036420](#tc-036420) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036074 | 1 | [TD-TC-036074.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567296537476119` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036074 | 1 | [TD-TC-036074.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1132` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036074 | 2 | [TD-TC-036074.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567296537476119` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036074 | 2 | [TD-TC-036074.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1132` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036090 | 1 | [TD-TC-036090.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568133521063117` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036090 | 1 | [TD-TC-036090.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1132` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036090 | 2 | [TD-TC-036090.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568133521063117` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036090 | 2 | [TD-TC-036090.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1132` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036007 | 1 | [TD-TC-036007.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560982439902743` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036007 | 1 | [TD-TC-036007.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32082017673027119010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036007 | 2 | [TD-TC-036007.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560982439902743` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036007 | 2 | [TD-TC-036007.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3208` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036106 | 1 | [TD-TC-036106.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560953226854348` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036106 | 1 | [TD-TC-036106.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0229` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036106 | 2 | [TD-TC-036106.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560953226854348` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036106 | 2 | [TD-TC-036106.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0229` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036631 | 1 | [TD-TC-036631.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L14) → `Standard Message Data Segment → AccountNumber` | `5569486735154208` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036631 | 1 | [TD-TC-036631.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0527` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036019 | 1 | [TD-TC-036019.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560907595045789` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036019 | 1 | [TD-TC-036019.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `28112019729422245610` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036019 | 2 | [TD-TC-036019.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560907595045789` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036019 | 2 | [TD-TC-036019.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2811` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036036 | 1 | [TD-TC-036036.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560833304849982` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036036 | 1 | [TD-TC-036036.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27012016065242747410` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| + 9 more with the same kind of finding: [TC-036036](#tc-036036), [TC-036252](#tc-036252), [TC-036006](#tc-036006), [TC-036105](#tc-036105), [TC-036166](#tc-036166), [TC-036641](#tc-036641), [TC-036151](#tc-036151), [TC-036165](#tc-036165), [TC-036420](#tc-036420) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-036074.step1.purchase.meta.json lists AccountNumber = '5567296537476119' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567296537476119'.
- Declared stand-in: test_data_meta/TD-TC-036074.step1.purchase.meta.json lists CardDiscretionaryBlockData = '1132' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1132'.
- Declared stand-in: test_data_meta/TD-TC-036074.step2.reversal.meta.json lists AccountNumber = '5567296537476119' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567296537476119'.
- Declared stand-in: test_data_meta/TD-TC-036074.step2.reversal.meta.json lists CardDiscretionaryBlockData = '1132' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1132'.
- Declared stand-in: test_data_meta/TD-TC-036631.meta.json lists AccountNumber = '5569486735154208' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569486735154208'.
- Declared stand-in: test_data_meta/TD-TC-036631.meta.json lists CardDiscretionaryBlockData = '0527' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0527'.
- Declared stand-in: test_data_meta/TD-TC-036252.meta.json lists CardDiscretionaryBlockData = '2901' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2901'.
- Declared stand-in: test_data_meta/TD-TC-036166.step1.auth-only.meta.json lists AccountNumber = '5561655505845470' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5561655505845470'.
- Declared stand-in: test_data_meta/TD-TC-036166.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '28062015802806548610' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '28062015802806548610'.
- Declared stand-in: test_data_meta/TD-TC-036151.step2.completion.meta.json lists AccountNumber = '5569581456540799' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569581456540799'.
- Declared stand-in: test_data_meta/TD-TC-036151.step2.completion.meta.json lists CardDiscretionaryBlockData = '3103' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3103'.
- Declared stand-in: test_data_meta/TD-TC-036420.step1.return.meta.json lists AccountNumber = '5533116163179160' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533116163179160'.
- Declared stand-in: test_data_meta/TD-TC-036420.step1.return.meta.json lists CardDiscretionaryBlockData = '27062019175837239910' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '27062019175837239910'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-036074](#tc-036074), step 1, `TD-TC-036074.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5567296537476119",
// expected
"AccountNumber": "5567296537476119",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "1132",
// expected
"CardDiscretionaryBlockData": "1132",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d11"></a>

## Defect 11: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (58 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 58 test cases of the run with this defect (click to expand)</summary>

[TC-036105](#tc-036105), [TC-036106](#tc-036106), [TC-036107](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036108](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L97), [TC-036109](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036110](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L99), [TC-036111](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036112](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036113](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036114](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L103), [TC-036115](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036116](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036117](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036118](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036119](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036353](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L318), [TC-036355](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L319), [TC-036356](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L320), [TC-036357](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L321), [TC-036358](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L322), [TC-036360](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L323), [TC-036361](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L324), [TC-036362](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L325), [TC-036363](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L326), [TC-036364](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L327), [TC-036365](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L328), [TC-036366](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L329), [TC-036367](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L330), [TC-036368](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L331), [TC-036369](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L332), [TC-036370](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L333), [TC-036371](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L334), [TC-036372](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L335), [TC-036373](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L336), [TC-036374](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L337), [TC-036375](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L338), [TC-036376](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L339), [TC-036377](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L340), [TC-036378](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L341), [TC-036379](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L342), [TC-036380](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L343), [TC-036381](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L344), [TC-036385](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L345), [TC-036439](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L388), [TC-036440](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L389), [TC-036465](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L406), [TC-036466](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L407), [TC-036485](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L420), [TC-036486](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L421), [TC-036505](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L434), [TC-036506](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L435), [TC-036525](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L448), [TC-036526](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L449), [TC-036545](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L462), [TC-036546](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L463), [TC-036565](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L476), [TC-036566](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L477), [TC-036631](#tc-036631)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036106](#tc-036106) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036106.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json), [TD-TC-036106.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json) |
| [TC-036631](#tc-036631) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-036631.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json) |
| [TC-036105](#tc-036105) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036105.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036106 | - | Card Discretionary Block Data (entry mode 10 steps) | `0229` | Expiry format for stored credentials is not stated |
| TC-036631 | - | Card Discretionary Block Data (entry mode 10 steps) | `0527` | Expiry format for stored credentials is not stated |
| TC-036105 | - | Card Discretionary Block Data (entry mode 10 steps) | `0827` | Expiry format for stored credentials is not stated |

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

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 3 shown (209 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 209 test cases of the run with this defect (click to expand)</summary>

[TC-036012](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L7), [TC-036013](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L8), [TC-036014](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L9), [TC-036016](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L11), [TC-036017](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L12), [TC-036018](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L13), [TC-036019](#tc-036019), [TC-036029](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L23), [TC-036030](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L24), [TC-036031](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L25), [TC-036033](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L27), [TC-036034](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L28), [TC-036035](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L29), [TC-036036](#tc-036036), [TC-036040](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L33), [TC-036047](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L40), [TC-036048](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L41), [TC-036049](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L42), [TC-036051](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L44), [TC-036052](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L45), [TC-036053](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L46), [TC-036054](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036063](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L55), [TC-036064](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L56), [TC-036065](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L57), [TC-036067](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L59), [TC-036068](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L60), [TC-036069](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L61), [TC-036070](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036079](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L70), [TC-036080](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L71), [TC-036081](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L72), [TC-036083](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L74), [TC-036084](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L75), [TC-036085](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L76), [TC-036086](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036095](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L85), [TC-036096](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L86), [TC-036097](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L87), [TC-036099](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L89), [TC-036100](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L90), [TC-036101](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L91), [TC-036102](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036111](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036112](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036113](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036115](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036116](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036117](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036118](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036127](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L115), [TC-036128](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L116), [TC-036129](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L117), [TC-036131](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L119), [TC-036132](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L120), [TC-036133](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L121), [TC-036134](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036155](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L142), [TC-036157](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036158](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036163](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L150), [TC-036164](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036195](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L181), [TC-036197](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036198](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036203](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L189), [TC-036204](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036214](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L199), [TC-036233](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L215), [TC-036235](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L217), [TC-036236](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L218), [TC-036239](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L221), [TC-036240](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L222), [TC-036253](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L233), [TC-036271](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L248), [TC-036273](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L250), [TC-036274](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L251), [TC-036277](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L254), [TC-036278](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L255), [TC-036304](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L276), [TC-036306](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L278), [TC-036307](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L279), [TC-036310](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L282), [TC-036311](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L283), [TC-036337](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L304), [TC-036339](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L306), [TC-036340](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L307), [TC-036343](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L310), [TC-036344](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L311), [TC-036369](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L332), [TC-036371](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L334), [TC-036372](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L335), [TC-036375](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L338), [TC-036376](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L339), [TC-036403](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L360), [TC-036405](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L362), [TC-036406](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L363), [TC-036409](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L366), [TC-036410](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L367), [TC-036419](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L374), [TC-036420](#tc-036420), [TC-036421](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L376), [TC-036423](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L377), [TC-036424](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L378), [TC-036425](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L379), [TC-036427](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L380), [TC-036428](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L381), [TC-036430](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L382), [TC-036431](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L383), [TC-036433](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L384), [TC-036434](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L385), [TC-036436](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L386), [TC-036437](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L387), [TC-036439](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L388), [TC-036440](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L389), [TC-036442](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L390), [TC-036443](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L391), [TC-036445](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L392), [TC-036446](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L393), [TC-036447](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L394), [TC-036449](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L395), [TC-036450](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L396), [TC-036451](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L397), [TC-036453](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L398), [TC-036454](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L399), [TC-036456](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L400), [TC-036457](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L401), [TC-036459](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L402), [TC-036460](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L403), [TC-036462](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L404), [TC-036463](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L405), [TC-036465](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L406), [TC-036466](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L407), [TC-036468](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L408), [TC-036469](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L409), [TC-036471](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L410), [TC-036472](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L411), [TC-036476](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L414), [TC-036477](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L415), [TC-036479](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L416), [TC-036480](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L417), [TC-036482](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L418), [TC-036483](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L419), [TC-036485](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L420), [TC-036486](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L421), [TC-036488](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L422), [TC-036489](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L423), [TC-036491](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L424), [TC-036492](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L425), [TC-036496](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L428), [TC-036497](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L429), [TC-036499](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L430), [TC-036500](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L431), [TC-036502](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L432), [TC-036503](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L433), [TC-036505](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L434), [TC-036506](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L435), [TC-036508](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L436), [TC-036509](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L437), [TC-036511](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L438), [TC-036512](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L439), [TC-036516](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L442), [TC-036517](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L443), [TC-036519](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L444), [TC-036520](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L445), [TC-036522](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L446), [TC-036523](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L447), [TC-036525](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L448), [TC-036526](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L449), [TC-036528](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L450), [TC-036529](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L451), [TC-036531](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L452), [TC-036532](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L453), [TC-036536](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L456), [TC-036537](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L457), [TC-036539](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L458), [TC-036540](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L459), [TC-036542](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L460), [TC-036543](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L461), [TC-036545](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L462), [TC-036546](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L463), [TC-036548](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L464), [TC-036549](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L465), [TC-036551](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L466), [TC-036552](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L467), [TC-036556](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L470), [TC-036557](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L471), [TC-036559](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L472), [TC-036560](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L473), [TC-036562](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L474), [TC-036563](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L475), [TC-036565](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L476), [TC-036566](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L477), [TC-036568](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L478), [TC-036569](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L479), [TC-036586](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L495), [TC-036588](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L497), [TC-036590](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L499), [TC-036592](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L501), [TC-036594](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L503), [TC-036596](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L505), [TC-036598](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L507), [TC-036615](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L517), [TC-036616](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L518), [TC-036617](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L519), [TC-036618](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L520), [TC-036619](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L521), [TC-036620](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L522), [TC-036621](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L523)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036019](#tc-036019) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036019.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json), [TD-TC-036019.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json), [TD-TC-036019.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json) |
| [TC-036036](#tc-036036) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036036.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json), [TD-TC-036036.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json), [TD-TC-036036.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json) |
| [TC-036420](#tc-036420) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-036420.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json), [TD-TC-036420.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036019 | - | test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response` | `step 2 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-036036 | - | test case record [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L30) → `step 2 expected_response` | `step 2 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-036420 | - | test case record [test_cases.jsonl line 375](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L375) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 5 shown (86 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 86 test cases of the run with this defect (click to expand)</summary>

[TC-036019](#tc-036019), [TC-036020](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036036](#tc-036036), [TC-036037](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036054](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036055](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L48), [TC-036070](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036071](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L63), [TC-036086](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036087](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L78), [TC-036102](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036103](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L93), [TC-036118](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036119](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036134](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036135](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L123), [TC-036164](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036165](#tc-036165), [TC-036166](#tc-036166), [TC-036204](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036205](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036206](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036240](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L222), [TC-036241](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036242](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L224), [TC-036278](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L255), [TC-036279](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L256), [TC-036280](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L257), [TC-036311](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L283), [TC-036312](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L284), [TC-036313](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L285), [TC-036344](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L311), [TC-036345](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L312), [TC-036346](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L313), [TC-036376](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L339), [TC-036377](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L340), [TC-036378](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L341), [TC-036410](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L367), [TC-036411](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L368), [TC-036412](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L369), [TC-036420](#tc-036420), [TC-036424](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L378), [TC-036428](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L381), [TC-036431](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L383), [TC-036434](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L385), [TC-036437](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L387), [TC-036440](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L389), [TC-036443](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L391), [TC-036446](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L393), [TC-036450](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L396), [TC-036454](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L399), [TC-036457](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L401), [TC-036460](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L403), [TC-036463](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L405), [TC-036466](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L407), [TC-036469](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L409), [TC-036472](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L411), [TC-036477](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L415), [TC-036480](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L417), [TC-036483](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L419), [TC-036486](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L421), [TC-036489](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L423), [TC-036492](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L425), [TC-036497](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L429), [TC-036500](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L431), [TC-036503](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L433), [TC-036506](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L435), [TC-036509](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L437), [TC-036512](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L439), [TC-036517](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L443), [TC-036520](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L445), [TC-036523](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L447), [TC-036526](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L449), [TC-036529](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L451), [TC-036532](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L453), [TC-036537](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L457), [TC-036540](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L459), [TC-036543](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L461), [TC-036546](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L463), [TC-036549](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L465), [TC-036552](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L467), [TC-036557](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L471), [TC-036560](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L473), [TC-036563](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L475), [TC-036566](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L477), [TC-036569](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L479)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036019](#tc-036019) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036019.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json), [TD-TC-036019.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json), [TD-TC-036019.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json) |
| [TC-036036](#tc-036036) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036036.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json), [TD-TC-036036.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json), [TD-TC-036036.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json) |
| [TC-036166](#tc-036166) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036166.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json), [TD-TC-036166.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json) |
| [TC-036165](#tc-036165) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036165.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json), [TD-TC-036165.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json), [TD-TC-036165.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json) |
| [TC-036420](#tc-036420) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-036420.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json), [TD-TC-036420.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036019 | 3 | [TD-TC-036019.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json#L5) → `Totals Data Segment` | `DMZ7J7Z1, LJVQXQM6, D2B0WN9C` | The device version fields of the Totals Request are generated values |
| TC-036036 | 3 | [TD-TC-036036.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json#L5) → `Totals Data Segment` | `Z4FE6JDV, MZ2R330C, PKBC8BYT` | The device version fields of the Totals Request are generated values |
| TC-036166 | 2 | [TD-TC-036166.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json#L5) → `Totals Data Segment` | `IVVZ21OW, 4ZRODAQJ, Y1CP6O9M` | The device version fields of the Totals Request are generated values |
| TC-036165 | 3 | [TD-TC-036165.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json#L5) → `Totals Data Segment` | `7S2YUPZX, ZQZYCZ2Z, 49KQMLGQ` | The device version fields of the Totals Request are generated values |
| TC-036420 | 2 | [TD-TC-036420.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json#L5) → `Totals Data Segment` | `XHDQ94QE, 10ML0WNS, N9ID0HQ8` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-036019](#tc-036019), step 3, `TD-TC-036019.step3.totals.json` (selected fields, actual then expected):**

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

[TC-036151](#tc-036151), [TC-036152](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036156](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L143), [TC-036157](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036158](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036159](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L146), [TC-036160](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L147), [TC-036161](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L148), [TC-036162](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L149), [TC-036165](#tc-036165), [TC-036171](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L158), [TC-036190](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L176), [TC-036191](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036196](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L182), [TC-036197](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036198](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036199](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L185), [TC-036200](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L186), [TC-036201](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L187), [TC-036202](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L188), [TC-036205](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036209](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L195)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036151](#tc-036151) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-036151.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json), [TD-TC-036151.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json) |
| [TC-036165](#tc-036165) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036165.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json), [TD-TC-036165.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json), [TD-TC-036165.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036151 | 2 | TD-TC-036151.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-036165 | 2 | TD-TC-036165.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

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

[TC-036165](#tc-036165), [TC-036205](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036241](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036279](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L256), [TC-036312](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L284), [TC-036345](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L312), [TC-036377](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L340), [TC-036411](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L368)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036165](#tc-036165) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036165.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json), [TD-TC-036165.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json), [TD-TC-036165.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036165 | 3 | [TD-TC-036165.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the CC bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-036165](#tc-036165), step 3, `TD-TC-036165.step3.totals.json` (selected fields, actual then expected):**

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

[TC-036420](#tc-036420), [TC-036424](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L378), [TC-036428](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L381), [TC-036431](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L383), [TC-036434](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L385), [TC-036437](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L387), [TC-036440](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L389), [TC-036443](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L391)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036420](#tc-036420) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-036420.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json), [TD-TC-036420.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036420 | 2 | [TD-TC-036420.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-036420](#tc-036420), step 2, `TD-TC-036420.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d17"></a>

## Defect 17: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 3 shown (37 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 37 test cases of the run with this defect (click to expand)</summary>

[TC-036138](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L125), [TC-036144](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L131), [TC-036145](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L132), [TC-036153](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L140), [TC-036177](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L163), [TC-036183](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L169), [TC-036184](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L170), [TC-036192](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L178), [TC-036216](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L201), [TC-036223](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L206), [TC-036231](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L214), [TC-036254](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L234), [TC-036261](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L239), [TC-036269](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L247), [TC-036287](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L262), [TC-036294](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L267), [TC-036302](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L275), [TC-036320](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L290), [TC-036327](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L295), [TC-036335](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L303), [TC-036353](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L318), [TC-036360](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L323), [TC-036368](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L331), [TC-036386](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L346), [TC-036393](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L351), [TC-036401](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L359), [TC-036629](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L531), [TC-036630](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L532), [TC-036631](#tc-036631), [TC-036632](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L534), [TC-036633](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L535), [TC-036634](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L536), [TC-036636](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L537), [TC-036637](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L538), [TC-036639](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L540), [TC-036640](#tc-036640), [TC-036641](#tc-036641)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036631](#tc-036631) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-036631.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json) |
| [TC-036640](#tc-036640) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-036640.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json) |
| [TC-036641](#tc-036641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-036641.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036631 | - | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[0]` | `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" | The quote cited for p.637 is not word-for-word in ATL105 |
| TC-036631 | - | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[1]` | `spec_basis[1]` = `p.417: "Terminal Identifier: AN max 22"` | The quote cited for p.417 is not word-for-word in ATL105 |
| TC-036640 | - | test case record [test_cases.jsonl line 541](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L541) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |
| TC-036641 | - | test case record [test_cases.jsonl line 542](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L542) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.
- Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.".

### Why it matters

- The test case quotes "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" for p.637. Not word-for-word: all its words are on the cited page, but not in this form.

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
| Information | Join Account Number and expiry with '=' in the wire message | [TC-036074](#tc-036074), [TC-036090](#tc-036090), [TC-036007](#tc-036007), [TC-036106](#tc-036106), [TC-036019](#tc-036019), [TC-036036](#tc-036036), [TC-036252](#tc-036252), [TC-036151](#tc-036151), [TC-036165](#tc-036165) | `5567296537476119 / 1132` | [TD-TC-036074.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L14), [TD-TC-036074.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567296537476119=1132. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-036074](#tc-036074), [TC-036090](#tc-036090), [TC-036007](#tc-036007), [TC-036106](#tc-036106), [TC-036151](#tc-036151) | `000002` | [TD-TC-036074.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `360741`). |
| Intended violation of a negative test (correct) | Terminal Identifier is empty | [TC-036631](#tc-036631), [TC-036252](#tc-036252) | `(empty)` | [TD-TC-036631.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Terminal Identifier.`). |
| Intended violation of a negative test (correct) | Account Number is not valid | [TC-036640](#tc-036640) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-036640.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-036074"></a>

### TC-036074 (BR60_TS5_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L65) · **Every field against ATL105:** [Result_MD_Folder/TC-036074.md](Result_MD_Folder/TC-036074.md) · **Step-by-step guide:** [TC-036074-Manual-Validation.md](Manual%20Validation/TC-036074-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036074.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036074.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `1132` | [TD-TC-036074.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3211` - the expiry as YYMM (the original's MMYY `1132` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036074.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L9), [TD-TC-036074.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567296537476119` | [TD-TC-036074.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1132` | [TD-TC-036074.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567296537476119` | [TD-TC-036074.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1132` | [TD-TC-036074.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-036074.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `360741`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567296537476119 / 1132` | [TD-TC-036074.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L14), [TD-TC-036074.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567296537476119=1132. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036074.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5567296537476119",
      "CardDiscretionaryBlockData": "1132",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360741",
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

<details open><summary>Test data - expected, step 1: TD-TC-036074.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567296537476119",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1132",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360741",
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

<details><summary>Test data - actual, step 2: TD-TC-036074.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5567296537476119",
      "CardDiscretionaryBlockData": "1132",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "E3FST9",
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

<details open><summary>Test data - expected, step 2: TD-TC-036074.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567296537476119",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3211",  // INFO: the wire message sends AccountNumber '=' this value: 5567296537476119=1132; D-16: expiry as YYMM - the original's MMYY 1132 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('360741') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "E3FST9",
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

<a id="tc-036090"></a>

### TC-036090 (BR60_TS6_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 80](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L80) · **Every field against ATL105:** [Result_MD_Folder/TC-036090.md](Result_MD_Folder/TC-036090.md) · **Step-by-step guide:** [TC-036090-Manual-Validation.md](Manual%20Validation/TC-036090-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036090.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036090.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `1132` | [TD-TC-036090.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3211` - the expiry as YYMM (the original's MMYY `1132` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036090.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json#L9), [TD-TC-036090.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568133521063117` | [TD-TC-036090.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1132` | [TD-TC-036090.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568133521063117` | [TD-TC-036090.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1132` | [TD-TC-036090.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-036090.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `360901`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568133521063117 / 1132` | [TD-TC-036090.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L14), [TD-TC-036090.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568133521063117=1132. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036090.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5568133521063117",
      "CardDiscretionaryBlockData": "1132",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360901",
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

<details open><summary>Test data - expected, step 1: TD-TC-036090.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5568133521063117",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1132",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360901",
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

<details><summary>Test data - actual, step 2: TD-TC-036090.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5568133521063117",
      "CardDiscretionaryBlockData": "1132",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "DJP5CO",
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

<details open><summary>Test data - expected, step 2: TD-TC-036090.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5568133521063117",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3211",  // INFO: the wire message sends AccountNumber '=' this value: 5568133521063117=1132; D-16: expiry as YYMM - the original's MMYY 1132 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('360901') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "DJP5CO",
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

<a id="tc-036007"></a>

### TC-036007 (BR60_TS1_TC3) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L2) · **Every field against ATL105:** [Result_MD_Folder/TC-036007.md](Result_MD_Folder/TC-036007.md) · **Step-by-step guide:** [TC-036007-Manual-Validation.md](Manual%20Validation/TC-036007-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036007.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036007.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036007.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=84FFAEC92C4B7F7F, 9F36=C69A, 9F37=2C9F4580, 95=8000008000` | [TD-TC-036007.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036007.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L9), [TD-TC-036007.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560982439902743` | [TD-TC-036007.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32082017673027119010` | [TD-TC-036007.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560982439902743` | [TD-TC-036007.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3208` | [TD-TC-036007.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-036007.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `360071`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560982439902743 / 3208` | [TD-TC-036007.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L14), [TD-TC-036007.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560982439902743=3208. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036007.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560982439902743",
      "CardDiscretionaryBlockData": "32082017673027119010",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360071",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260884FFAEC92C4B7F7F9F2701809F3303E0F0C89F34035E03029F3501229F3602C69A9F37042C9F45809F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036007.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560982439902743",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32082017673027119010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360071",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260884FFAEC92C4B7F7F9F2701809F3303E0F0C89F34035E03029F3501229F3602C69A9F37042C9F45809F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036007.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560982439902743",
      "CardDiscretionaryBlockData": "3208",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "SFSZ5U",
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

<details open><summary>Test data - expected, step 2: TD-TC-036007.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560982439902743",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3208",  // INFO: the wire message sends AccountNumber '=' this value: 5560982439902743=3208; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('360071') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "SFSZ5U",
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

<a id="tc-036106"></a>

### TC-036106 (BR60_TS7_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L95) · **Every field against ATL105:** [Result_MD_Folder/TC-036106.md](Result_MD_Folder/TC-036106.md) · **Step-by-step guide:** [TC-036106-Manual-Validation.md](Manual%20Validation/TC-036106-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036106.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-036106.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036106.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0229` | [TD-TC-036106.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2902` - the expiry as YYMM (the original's MMYY `0229` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-036106.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036106.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L9), [TD-TC-036106.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560953226854348` | [TD-TC-036106.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0229` | [TD-TC-036106.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560953226854348` | [TD-TC-036106.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0229` | [TD-TC-036106.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0229` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-036106.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `361061`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560953226854348 / 0229` | [TD-TC-036106.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L14), [TD-TC-036106.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560953226854348=0229. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036106.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560953226854348",
      "CardDiscretionaryBlockData": "0229",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361061",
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

<details open><summary>Test data - expected, step 1: TD-TC-036106.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560953226854348",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0229",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361061",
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

<details><summary>Test data - actual, step 2: TD-TC-036106.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560953226854348",
      "CardDiscretionaryBlockData": "0229",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "006MVY",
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

<details open><summary>Test data - expected, step 2: TD-TC-036106.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560953226854348",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2902",  // INFO: the wire message sends AccountNumber '=' this value: 5560953226854348=0229; D-16: expiry as YYMM - the original's MMYY 0229 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('361061') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "006MVY",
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

<a id="tc-036631"></a>

### TC-036631 (BR60_TS61_TC1) - Required field Terminal Identifier omitted

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined. **What the test does:** step 1 sends `Q078` (Recharge Card), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533) · **Every field against ATL105:** [Result_MD_Folder/TC-036631.md](Result_MD_Folder/TC-036631.md) · **Step-by-step guide:** [TC-036631-Manual-Validation.md](Manual%20Validation/TC-036631-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `Q078` | [TD-TC-036631.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'Q' = Recharge Card; Card Type '078' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-036631.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-036631.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.637 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.417 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.417: "Terminal Identifier: AN max 22"` | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[1]` | Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.". |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569486735154208` | [TD-TC-036631.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0527` | [TD-TC-036631.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0527` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-036631.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Terminal Identifier is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-036631.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Terminal Identifier.`). |

<details><summary>Test data - actual, step 1: TD-TC-036631.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "055",
      "InformationByte": "0",
      "TerminalIdentifier": "",
      "PromptCode": {
        "TransactionType": "Q",
        "CardType": "078"
      },
      "AccountNumber": "5569486735154208",
      "CardDiscretionaryBlockData": "0527",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366311",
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

<details open><summary>Test data - expected, step 1: TD-TC-036631.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "055",  // C-07: recalculate: 055 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step None ('Populate Terminal Identifier.') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step None)
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'Q' = Recharge Card; Card Type '078' = see Appendix E.
        "TransactionType": "Q",
        "CardType": "078"
      },
      "AccountNumber": "5569486735154208",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0527",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366311",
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

<a id="tc-036640"></a>

### TC-036640 (BR60_TS26_TC1) - Account Number one byte over its documented maximum length (24)

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined. **What the test does:** step 1 sends `E078` (Balance Inquiry), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 541](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L541) · **Every field against ATL105:** [Result_MD_Folder/TC-036640.md](Result_MD_Folder/TC-036640.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `E078` | [TD-TC-036640.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '078' = see Appendix E. |
| D-09 | The card data is empty (Card Discretionary Block Data) | Test data defect | `(empty)` | [TD-TC-036640.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 541](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L541) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036640.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=807AC93A64A896A5, 9F36=2D11, 9F37=4E17B244, 95=8000008000` | [TD-TC-036640.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-036640.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036640.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Account Number is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-036640.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |

<details><summary>Test data - actual, step 1: TD-TC-036640.json (click to expand)</summary>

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
      "SequenceNumber": "366401",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608807AC93A64A896A59F2701809F3303E0F0C89F34035E03029F3501229F36022D119F37044E17B2449F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036640.json (changed lines end with //)</summary>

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
      "SequenceNumber": "366401",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608807AC93A64A896A59F2701809F3303E0F0C89F34035E03029F3501229F36022D119F37044E17B2449F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-036019"></a>

### TC-036019 (BR60_TS1_TC15) - Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14) · **Every field against ATL105:** [Result_MD_Folder/TC-036019.md](Result_MD_Folder/TC-036019.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036019.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036019.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-036019.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 2 expected_response` = `null` | test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036019.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=D272CF486F703E83, 9F36=57BA, 9F37=9B37050C, 95=8000008000` | [TD-TC-036019.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `DMZ7J7Z1, LJVQXQM6, D2B0WN9C` | [TD-TC-036019.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036019.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L9), [TD-TC-036019.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560907595045789` | [TD-TC-036019.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28112019729422245610` | [TD-TC-036019.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560907595045789` | [TD-TC-036019.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2811` | [TD-TC-036019.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560907595045789 / 2811` | [TD-TC-036019.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json#L14), [TD-TC-036019.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560907595045789=2811. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036019.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560907595045789",
      "CardDiscretionaryBlockData": "28112019729422245610",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360191",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D272CF486F703E839F2701809F3303E0F0C89F34035E03029F3501229F360257BA9F37049B37050C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036019.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560907595045789",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28112019729422245610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360191",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D272CF486F703E839F2701809F3303E0F0C89F34035E03029F3501229F360257BA9F37049B37050C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036019.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560907595045789",
      "CardDiscretionaryBlockData": "2811",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360191",
      "ApprovalNumber": "B6QOXA",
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

<details open><summary>Test data - expected, step 2: TD-TC-036019.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560907595045789",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2811",  // INFO: the wire message sends AccountNumber '=' this value: 5560907595045789=2811; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360191",
      "ApprovalNumber": "B6QOXA",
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

<details><summary>Test data - actual, step 3: TD-TC-036019.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "DMZ7J7Z1",
      "SoftwareVersion": "LJVQXQM6",
      "FirmwareVersion": "D2B0WN9C",
      "SequenceNumber": "360192",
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

<details open><summary>Test data - expected, step 3: TD-TC-036019.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "DMZ7J7Z1",
      "SoftwareVersion": "LJVQXQM6",
      "FirmwareVersion": "D2B0WN9C",
      "SequenceNumber": "360192",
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

<a id="tc-036036"></a>

### TC-036036 (BR60_TS2_TC16) - Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L30) · **Every field against ATL105:** [Result_MD_Folder/TC-036036.md](Result_MD_Folder/TC-036036.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036036.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036036.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-036036.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 2 expected_response` = `null` | test case record [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L30) → `step 2 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036036.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=8F29B8BFE8E92763, 9F36=AF44, 9F37=6674B71B, 95=8000008000` | [TD-TC-036036.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-036036.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `Z4FE6JDV, MZ2R330C, PKBC8BYT` | [TD-TC-036036.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036036.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L9), [TD-TC-036036.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560833304849982` | [TD-TC-036036.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27012016065242747410` | [TD-TC-036036.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560833304849982` | [TD-TC-036036.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2701` | [TD-TC-036036.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560833304849982 / 2701` | [TD-TC-036036.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json#L14), [TD-TC-036036.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560833304849982=2701. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036036.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560833304849982",
      "CardDiscretionaryBlockData": "27012016065242747410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360361",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088F29B8BFE8E927639F2701809F3303E0F0C89F34035E03029F3501229F3602AF449F37046674B71B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036036.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560833304849982",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27012016065242747410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360361",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088F29B8BFE8E927639F2701809F3303E0F0C89F34035E03029F3501229F3602AF449F37046674B71B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036036.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560833304849982",
      "CardDiscretionaryBlockData": "2701",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360361",
      "ApprovalNumber": "F92C9O",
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

<details open><summary>Test data - expected, step 2: TD-TC-036036.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560833304849982",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2701",  // INFO: the wire message sends AccountNumber '=' this value: 5560833304849982=2701; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360361",
      "ApprovalNumber": "F92C9O",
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

<details><summary>Test data - actual, step 3: TD-TC-036036.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "Z4FE6JDV",
      "SoftwareVersion": "MZ2R330C",
      "FirmwareVersion": "PKBC8BYT",
      "SequenceNumber": "360362",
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

<details open><summary>Test data - expected, step 3: TD-TC-036036.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "Z4FE6JDV",
      "SoftwareVersion": "MZ2R330C",
      "FirmwareVersion": "PKBC8BYT",
      "SequenceNumber": "360362",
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

<a id="tc-036252"></a>

### TC-036252 (BR60_TS11_TC34) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 The Home Depot Gift Card Stored Value card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C078` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L232) · **Every field against ATL105:** [Result_MD_Folder/TC-036252.md](Result_MD_Folder/TC-036252.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C078` | [TD-TC-036252.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '078' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 The Home Depot Gift Card Stored Value card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036252.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569167650112450` | [TD-TC-036252.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2901` | [TD-TC-036252.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-036252.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569167650112450 / 2901` | [TD-TC-036252.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json#L14), [TD-TC-036252.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569167650112450=2901. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036252.json (click to expand)</summary>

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
      "AccountNumber": "5569167650112450",
      "CardDiscretionaryBlockData": "2901",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "362521",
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

<details open><summary>Test data - expected, step 1: TD-TC-036252.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569167650112450",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2901",  // INFO: the wire message sends AccountNumber '=' this value: 5569167650112450=2901; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "362521",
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

<a id="tc-036006"></a>

### TC-036006 (BR60_TS1_TC2) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-036006.md](Result_MD_Folder/TC-036006.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036006.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036006.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=F9D19EDA83C6451E, 9F36=CE3B, 9F37=9193BCA4, 95=8000008000` | [TD-TC-036006.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036006.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560981367328814` | [TD-TC-036006.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27122014256289121410` | [TD-TC-036006.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-036006.json (click to expand)</summary>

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
      "AccountNumber": "5560981367328814",
      "CardDiscretionaryBlockData": "27122014256289121410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360061",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F9D19EDA83C6451E9F2701809F3303E0F0C89F34035E03029F3501229F3602CE3B9F37049193BCA49F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036006.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560981367328814",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27122014256289121410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "360061",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F9D19EDA83C6451E9F2701809F3303E0F0C89F34035E03029F3501229F3602CE3B9F37049193BCA49F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-036105"></a>

### TC-036105 (BR60_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 94](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L94) · **Every field against ATL105:** [Result_MD_Folder/TC-036105.md](Result_MD_Folder/TC-036105.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036105.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-036105.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036105.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567908405379346` | [TD-TC-036105.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0827` | [TD-TC-036105.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0827` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-036105.json (click to expand)</summary>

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
      "AccountNumber": "5567908405379346",
      "CardDiscretionaryBlockData": "0827",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361051",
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

<details open><summary>Test data - expected, step 1: TD-TC-036105.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567908405379346",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0827",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361051",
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

<a id="tc-036166"></a>

### TC-036166 (BR60_TS9_TC31) - Running total / state: Authorization Only approved -> Totals Request

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 153](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L153) · **Every field against ATL105:** [Result_MD_Folder/TC-036166.md](Result_MD_Folder/TC-036166.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-036166.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `AO  ` | [TD-TC-036166.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00000000` | [TD-TC-036166.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json#L5) → `Totals Data Segment` | Leave out the AO bucket and send Grand Total 00000000 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036166.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=2B00D286D04C8ECC, 9F36=8F72, 9F37=C88DF0CE, 95=8000008000` | [TD-TC-036166.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `IVVZ21OW, 4ZRODAQJ, Y1CP6O9M` | [TD-TC-036166.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036166.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561655505845470` | [TD-TC-036166.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28062015802806548610` | [TD-TC-036166.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-036166.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5561655505845470",
      "CardDiscretionaryBlockData": "28062015802806548610",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361661",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082B00D286D04C8ECC9F2701809F3303E0F0C89F34035E03029F3501229F36028F729F3704C88DF0CE9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036166.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5561655505845470",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28062015802806548610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361661",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082B00D286D04C8ECC9F2701809F3303E0F0C89F34035E03029F3501229F36028F729F3704C88DF0CE9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036166.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "IVVZ21OW",
      "SoftwareVersion": "4ZRODAQJ",
      "FirmwareVersion": "Y1CP6O9M",
      "SequenceNumber": "361662",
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

<details open><summary>Test data - expected, step 2: TD-TC-036166.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "IVVZ21OW",
      "SoftwareVersion": "4ZRODAQJ",
      "FirmwareVersion": "Y1CP6O9M",
      "SequenceNumber": "361662",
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

<a id="tc-036641"></a>

### TC-036641 (BR60_TS2_TC1) - Account Number exactly at its documented maximum length (24 bytes) is accepted

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 542](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L542) · **Every field against ATL105:** [Result_MD_Folder/TC-036641.md](Result_MD_Folder/TC-036641.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036641.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-15 | Account Number is not at its documented maximum length | Test data defect | `5533733344274106` | [TD-TC-036641.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L14) → `Standard Message Data Segment → AccountNumber` | A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 542](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L542) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036641.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=770702ED459CCFA6, 9F36=7A67, 9F37=A71995D1, 95=8000008000` | [TD-TC-036641.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-036641.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036641.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533733344274106` | [TD-TC-036641.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31022013240361878510` | [TD-TC-036641.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-036641.json (click to expand)</summary>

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
      "AccountNumber": "5533733344274106",
      "CardDiscretionaryBlockData": "31022013240361878510",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366411",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608770702ED459CCFA69F2701809F3303E0F0C89F34035E03029F3501229F36027A679F3704A71995D19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036641.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533733344274106",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
      "CardDiscretionaryBlockData": "31022013240361878510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366411",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608770702ED459CCFA69F2701809F3303E0F0C89F34035E03029F3501229F36027A679F3704A71995D19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-036151"></a>

### TC-036151 (BR60_TS9_TC16) - Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `0078` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 138](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L138) · **Every field against ATL105:** [Result_MD_Folder/TC-036151.md](Result_MD_Folder/TC-036151.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-036151.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036151.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036151.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=88771A1601C2E2BC, 9F36=A3A2, 9F37=A029D192, 95=8000008000` | [TD-TC-036151.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036151.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json#L9), [TD-TC-036151.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569581456540799` | [TD-TC-036151.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31032013616284283510` | [TD-TC-036151.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569581456540799` | [TD-TC-036151.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3103` | [TD-TC-036151.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-036151.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-036151.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `361511`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569581456540799 / 3103` | [TD-TC-036151.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json#L14), [TD-TC-036151.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569581456540799=3103. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036151.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5569581456540799",
      "CardDiscretionaryBlockData": "31032013616284283510",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361511",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601249C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260888771A1601C2E2BC9F2701809F3303E0F0C89F34035E03029F3501229F3602A3A29F3704A029D1929F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036151.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569581456540799",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31032013616284283510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361511",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601249C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260888771A1601C2E2BC9F2701809F3303E0F0C89F34035E03029F3501229F3602A3A29F3704A029D1929F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036151.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5569581456540799",
      "CardDiscretionaryBlockData": "3103",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "2PYOV1",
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

<details open><summary>Test data - expected, step 2: TD-TC-036151.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569581456540799",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3103",  // INFO: the wire message sends AccountNumber '=' this value: 5569581456540799=3103; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('361511') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "2PYOV1",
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

<a id="tc-036165"></a>

### TC-036165 (BR60_TS9_TC30) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 152](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L152) · **Every field against ATL105:** [Result_MD_Folder/TC-036165.md](Result_MD_Folder/TC-036165.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-036165.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036165.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-036165.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036165.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=BF90BE203600FE87, 9F36=B411, 9F37=CF35CB57, 95=8000008000` | [TD-TC-036165.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `7S2YUPZX, ZQZYCZ2Z, 49KQMLGQ` | [TD-TC-036165.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036165.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json#L9), [TD-TC-036165.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533483336566230` | [TD-TC-036165.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29102019093323823810` | [TD-TC-036165.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533483336566230` | [TD-TC-036165.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2910` | [TD-TC-036165.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-036165.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-036165.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533483336566230 / 2910` | [TD-TC-036165.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json#L14), [TD-TC-036165.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533483336566230=2910. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036165.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5533483336566230",
      "CardDiscretionaryBlockData": "29102019093323823810",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361651",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BF90BE203600FE879F2701809F3303E0F0C89F34035E03029F3501229F3602B4119F3704CF35CB579F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036165.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533483336566230",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29102019093323823810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361651",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BF90BE203600FE879F2701809F3303E0F0C89F34035E03029F3501229F3602B4119F3704CF35CB579F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036165.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5533483336566230",
      "CardDiscretionaryBlockData": "2910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361651",
      "ApprovalNumber": "NOQR7P",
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

<details open><summary>Test data - expected, step 2: TD-TC-036165.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533483336566230",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2910",  // INFO: the wire message sends AccountNumber '=' this value: 5533483336566230=2910; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "361651",
      "ApprovalNumber": "NOQR7P",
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

<details><summary>Test data - actual, step 3: TD-TC-036165.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "7S2YUPZX",
      "SoftwareVersion": "ZQZYCZ2Z",
      "FirmwareVersion": "49KQMLGQ",
      "SequenceNumber": "361652",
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

<details open><summary>Test data - expected, step 3: TD-TC-036165.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "7S2YUPZX",
      "SoftwareVersion": "ZQZYCZ2Z",
      "FirmwareVersion": "49KQMLGQ",
      "SequenceNumber": "361652",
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

<a id="tc-036420"></a>

### TC-036420 (BR60_TS17_TC3) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7078` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 375](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L375) · **Every field against ATL105:** [Result_MD_Folder/TC-036420.md](Result_MD_Folder/TC-036420.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7078` | [TD-TC-036420.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '078' = see Appendix E. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 375](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L375) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036420.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=8C0488FDB09A61BB, 9F36=AD42, 9F37=D792CE5C, 95=8000008000` | [TD-TC-036420.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `XHDQ94QE, 10ML0WNS, N9ID0HQ8` | [TD-TC-036420.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036420.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533116163179160` | [TD-TC-036420.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27062019175837239910` | [TD-TC-036420.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-036420.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-036420.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5533116163179160",
      "CardDiscretionaryBlockData": "27062019175837239910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "364201",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088C0488FDB09A61BB9F2701809F3303E0F0C89F34035E03029F3501229F3602AD429F3704D792CE5C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036420.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533116163179160",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27062019175837239910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "364201",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088C0488FDB09A61BB9F2701809F3303E0F0C89F34035E03029F3501229F3602AD429F3704D792CE5C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036420.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "XHDQ94QE",
      "SoftwareVersion": "10ML0WNS",
      "FirmwareVersion": "N9ID0HQ8",
      "SequenceNumber": "364202",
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

<details open><summary>Test data - expected, step 2: TD-TC-036420.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "XHDQ94QE",
      "SoftwareVersion": "10ML0WNS",
      "FirmwareVersion": "N9ID0HQ8",
      "SequenceNumber": "364202",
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

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-036074](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-036074.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `1132`; expected: `CardDiscretionaryBlockData` = `3211` - the expiry as YYMM (the original's MMYY `1132` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-036074](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-036074.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0078`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-036019](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-036019.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Leave out the CC bucket and send Grand Total 00000000
4. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-036252](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L232) and read the test name and objective, then open test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 The Home Depot Gift Card Stored Value card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
5. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-036074](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-036074.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L9), [TD-TC-036074.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
6. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-036019](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-036019.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0078`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
7. **Positive boundary test: the value is not at the documented limit or is not a valid value** - open [TC-036641](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L542) and read the test name and objective, then open [TD-TC-036641.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5533733344274106`; expected: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
8. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-036631](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533) and read the test name and objective, then open [TD-TC-036631.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
9. **EMV chip data is generated, not captured from a card or simulator** - open [TC-036007](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L2) and read the test name and objective, then open [TD-TC-036007.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
10. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-036074](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-036074.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5567296537476119`; expected: Client to supply the value; recalculate the segment length when it is filled in.
11. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-036106](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L95) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0229`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-036019](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response`: actual `step 2 expected_response` = `null`; expected: State the expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals Request device versions are generated placeholders** - open [TC-036019](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-036019.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json#L5) → `Totals Data Segment`: actual `DMZ7J7Z1, LJVQXQM6, D2B0WN9C`; expected: Use the versions of the certified device that runs the test.
14. **Other points to confirm** - open [TC-036151](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L138) and read the test name and objective, then open TD-TC-036151.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
15. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-036165](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L152) and read the test name and objective, then open [TD-TC-036165.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json#L5) → `Totals Data Segment`: actual `CC  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
16. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-036420](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L375) and read the test name and objective, then open [TD-TC-036420.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
17. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-036631](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533) and read the test name and objective, then open test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[0]`: actual `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original"; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**17 defects in 16 of the 16 test cases; 7 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 1 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 3 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 8 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 4 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 15 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 8 test case(s) (also in 27-11 (11 test cases)).
- Positive boundary test: the value is not at the documented limit or is not a valid value - 1 test case(s) (new in this run (0 test cases in 27-11)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (10); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (15); Expiry format for stored credentials (entry mode 10) not stated (3); Expected Response Code not stated for a step, or several codes accepted (3); Totals Request device versions are generated placeholders (5); Other points to confirm (2); Totals: Authorization Only (AO) bucket after the flow (1); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (3).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 59 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 125 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 32 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 1 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 539 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 416 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | 1 | - | - | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 35 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 143 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 540 | - | SEG-RULE-073, SEG-RULE-002 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 209 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 86 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 58 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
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

Segments sent by the run's requests: 100 (818), 105 (86), 111 (819), 130 (144). Appendix I tables sent in Segment 111: 003 (10), 004 (1), 005 (819), 006 (8), 007 (7), 012 (8), 014 (8), 018 (8), 028 (3), 029 (3), 030 (235), 031 (819), 032 (90), 040 (6), 041 (8), 042 (8), 049 (89), 055 (8), 060 (8), 082 (8).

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
Run key `the_home_depot_gift_card_stored_value:main:20261130-170138-62ecd0` - 35 result(s) recorded by the AI / SME review between 2026-11-30T18:11 and 2026-11-30T18:39: NEEDS_SME 14 · CONFIRMED 8 · REJECTED 7 · COMPLIANT 5 · NEW_DEFECT 1. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `9f02dc21` | **COMPLIANT** | TC-036006 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-036006.json and its sidecar. The test case is a Purchase/Capture approved (BR60_TS1_TC2), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `887d895b` | **COMPLIANT** | TC-036006 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-036006.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `3a977902` | **COMPLIANT** | TC-036011 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 3582` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-036011.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR60_TS1_TC7) request sends Table 082 with length 004 (3582, an awaited client value). The mandate is for Discover only; the The Home Depot Gift Card Stored Value request c | copilot |
| 4 | `4c1bbe62` | **NEEDS_SME** | TC-036011 | NONE | Segment 111 -> Table 082 | `3582; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-036011.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `ffbb02a4` | **COMPLIANT** | TC-036011 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 3582` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-036011.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the The Home Depot Gift Card Stored Value request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `0a675239` | **COMPLIANT** | TC-036105 | NONE | Segment 111 -> Table 032 | `08001C` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-036105.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `bb17202c` | **NEEDS_SME** | TC-036105 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A7: Opened TD-TC-036105.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `3c678d3c` | **NEEDS_SME** | TC-036105 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A8: Opened TD-TC-036105.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `b398dff0` | **NEEDS_SME** | TC-036105 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A9: Opened TD-TC-036105.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `3a45b318` | **NEEDS_SME** | TC-036105 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A10: Opened TD-TC-036105.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `764a6563` | **NEEDS_SME** | TC-036105 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A11: Opened TD-TC-036105.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 12 | `4ca4638e` | **NEEDS_SME** | TC-036105 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A12: Opened TD-TC-036105.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 13 | `0f584fd9` | **NEEDS_SME** | TC-036105 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A13: Opened TD-TC-036105.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 14 | `40a1172e` | **CONFIRMED** | TC-036074 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `1132 (step 1 keyed MMYY 1132; Table 005=011)` | 3211 (expiry as YYMM in the follow-on) | - | medium | Worklist main C1: Opened TD-TC-036074.step1.purchase.json and TD-TC-036074.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1132) and repeats 1132, which read in the storage format YYMM is month 32 - not a valid month. The stored value card tr | copilot |
| 15 | `11cd39e7` | **REJECTED** | TC-036007 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0078 (card type 078)` | An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-036007.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a The Home Depot Gift Card Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' fin | copilot |
| 16 | `f4190bfd` | **CONFIRMED** | TC-036019 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `CC count 00001, amount 00000000, grand total 00000000` | bucket not sent, grand total 00000000 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, gra | copilot |
| 17 | `cad31c3a` | **REJECTED** | TC-036252 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 The Home Depot Gift Card Stored Value card (transaction` | Keep the negative test: Mail/Phone Reversal is not a supported stored value card (SVC) transaction | - | high | Worklist main C4: Opened TD-TC-036252.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of The Home Depot Gift Card Stored Value: the stored value card (SVC) list of supported transactions does not include Mail/Phone Reversal, so the negative p | copilot |
| 18 | `784b2a7c` | **REJECTED** | TC-036006 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0078 (card type 078)` | An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit | - | high | Worklist main C5: Opened TD-TC-036006.json. The validator expects card type 020 (Credit) on every request, but this is a The Home Depot Gift Card Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a frame | copilot |
| 19 | `7e0b9b65` | **CONFIRMED** | TC-036641 | D-15 (X_BOUNDARY_NOT_AT_LIMIT) | Segment 100 -> AccountNumber | `5533733344274106 (16 characters)` | A valid value of exactly 24 characters | - | high | Worklist main C6: Opened TD-TC-036641.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. | copilot |
| 20 | `67e97807` | **REJECTED** | TC-036631 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C7: Opened TD-TC-036631.json. The negative objective (Required field Terminal Identifier omitted) does not set a different terminal; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 21 | `753f4341` | **NEEDS_SME** | TC-036019 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `? (FLAG)` | An operation-specific Response Code oracle | - | medium | Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-036019.step1.purchase.json, TD-T | copilot |
| 22 | `0b2bfeb2` | **NEEDS_SME** | TC-036105 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0827` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C9: Opened TD-TC-036105.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 23 | `3a4a7937` | **NEEDS_SME** | TC-036151 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C10: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-036151.step1.auth-only.json, TD-TC-036151.step2.complet | copilot |
| 24 | `870a74b6` | **NEEDS_SME** | TC-036165 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `CC  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C11: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-036165.step1.au | copilot |
| 25 | `f69569ff` | **NEEDS_SME** | TC-036420 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C12: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-036420.step1.return.json, TD-TC-036420.step2.totals.json. | copilot |
| 26 | `294e3fed` | **CONFIRMED** | TC-036006 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560981367328814` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-036006.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 27 | `1a0fa4da` | **CONFIRMED** | TC-036007 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560982439902743` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-036007.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 28 | `9fc641b4` | **CONFIRMED** | TC-036074 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `1132 (step 1 keyed MMYY 1132; Table 005=011)` | 3211 (expiry as YYMM in the follow-on) | - | medium | Worklist main E3: Opened TD-TC-036074.step1.purchase.json and TD-TC-036074.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1132) and repeats 1132, which read in the storage format YYMM is month 32 - not a valid month. The stored value card tr | copilot |
| 29 | `42225598` | **CONFIRMED** | TC-036641 | D-15 (X_BOUNDARY_NOT_AT_LIMIT) | Segment 100 -> AccountNumber | `5533733344274106 (16 characters)` | A valid value of exactly 24 characters | - | high | Worklist main E4: Opened TD-TC-036641.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. | copilot |
| 30 | `cafd97c6` | **NEEDS_SME** | TC-036007 | C-05 | Segment 100 -> PromptCode -> CardType | `0078 (078 Phone Stored value); card type 078 in 818 of 818 test data files with a financial Prompt Code` | The Appendix E-2b card type BUYPASS uses for The Home Depot Gift Card Stored Value | - | medium | Additional review (not in the worklist): opened TD-TC-036007.step1.purchase.json and counted the card types of the network's test data. This is the The Home Depot Gift Card Stored Value business requirement (Appendix C authorizer 54 The Home Depot® Gift Card Stored value/Gift), but its requests use  | copilot |
| 31 | `b7176aec` | **REJECTED** | TC-036106 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a The Home Depot Gift Card Stored Value card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-036106.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 32 | `e42c5efa` | **CONFIRMED** | TC-036631 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-036631.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Terminal Identifier omitted') targets another rule,  | copilot |
| 33 | `5cc17542` | **REJECTED** | TC-036105 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a The Home Depot Gift Card Stored Value card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-036105.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 34 | `cd6cedb2` | **REJECTED** | TC-036166 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'AO'` | 'AO' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-036166.step1.auth-only.json, TD-TC-036166.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The valid | copilot |
| 35 | `1f820966` | **NEW_DEFECT** | TC-036019 | NEW | Step 3 Segment 105 -> CardLabel | `'CC  '` | 'SV2 ' for the The Home Depot Gift Card Stored Value transactions of this flow | - | high | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-036019.step1.purchase.json, TD-TC-036019.step2.reversal.json, TD-TC-036019.step3.totals.json. The fina | copilot |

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
- **ATL105 2026-3, PDF p.129** [result 14]: "followed by the 4-digit expiration date (Storage format:  YYMM)"
- **compendium p.275** [result 15]: "078 Phone Stored value"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 16]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.126** [result 17]: "The following point-of-sale transactions are supported for SVC processing:"
- **compendium p.275** [result 18]: "078 Phone Stored value"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 22]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 24]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 25]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.129** [result 28]: "followed by the 4-digit expiration date (Storage format:  YYMM)"
- **compendium p.275** [result 30]: "078 Phone Stored value"
- **ATL105 2026-3, PDF p.142** [result 31]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **VARINFO-RULE-044** (compendium p.258; spec pI-19) [result 32]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars"
- **ATL105 2026-3, PDF p.142** [result 33]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 34]: "AO Authorization only"
- **ATL105 2026-3, PDF p.69** [result 35]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,882 files with their SHA-256; 1,882 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl) | `8acda56645445943…` | yes |
| [test_data/TD-TC-036074.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step1.purchase.json) | `74f49d9da36ca44e…` | yes |
| [test_data/TD-TC-036074.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json) | `28f849579f4f5d2d…` | yes |
| [test_data/TD-TC-036090.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step1.purchase.json) | `0788984b64dada61…` | yes |
| [test_data/TD-TC-036090.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036090.step2.reversal.json) | `dd875735975c5706…` | yes |
| [test_data/TD-TC-036007.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step1.purchase.json) | `09cafdf384b72aab…` | yes |
| [test_data/TD-TC-036007.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036007.step2.reversal.json) | `62815a7592e5e205…` | yes |
| [test_data/TD-TC-036106.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json) | `11dc926a2d5c9e22…` | yes |
| [test_data/TD-TC-036106.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step2.reversal.json) | `9c323bf2c96cae5d…` | yes |
| [test_data/TD-TC-036631.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json) | `fc5f844a6129e0e3…` | yes |
| [test_data/TD-TC-036640.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json) | `9c3fae1a732fe78b…` | yes |
| [test_data/TD-TC-036019.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step1.purchase.json) | `c078686b95380c44…` | yes |
| [test_data/TD-TC-036019.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step2.reversal.json) | `cce17d4739ded4d5…` | yes |
| [test_data/TD-TC-036019.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json) | `3c268f575883272b…` | yes |
| [test_data/TD-TC-036036.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step1.purchase.json) | `26a117a53f20e27b…` | yes |
| [test_data/TD-TC-036036.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step2.reversal.json) | `60112284f4abb82b…` | yes |
| [test_data/TD-TC-036036.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036036.step3.totals.json) | `86b1a248897a21c5…` | yes |
| [test_data/TD-TC-036252.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036252.json) | `3c57afcfa3fabd85…` | yes |
| [test_data/TD-TC-036006.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036006.json) | `c4975f2ca79020e7…` | yes |
| [test_data/TD-TC-036105.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json) | `eb3cfcd4cd6a6c53…` | yes |
| [test_data/TD-TC-036166.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step1.auth-only.json) | `98f74e1f44f6672e…` | yes |
| [test_data/TD-TC-036166.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json) | `74b8dcf965688713…` | yes |
| [test_data/TD-TC-036641.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json) | `439d5e1d52ef30bf…` | yes |
| [test_data/TD-TC-036151.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step1.auth-only.json) | `a1526547695fd4be…` | yes |
| [test_data/TD-TC-036151.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036151.step2.completion.json) | `2a6b17c43e41c813…` | yes |
| [test_data/TD-TC-036165.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step1.auth-only.json) | `e47ddd7fb1507873…` | yes |
| [test_data/TD-TC-036165.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step2.completion.json) | `50b8f49b389efede…` | yes |
| [test_data/TD-TC-036165.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036165.step3.totals.json) | `49ccaf10fa0ba451…` | yes |
| [test_data/TD-TC-036420.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step1.return.json) | `a98285af6d327892…` | yes |
| [test_data/TD-TC-036420.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/the_home_depot_gift_card_stored_value/test_data/TD-TC-036420.step2.totals.json) | `9663811d38db0ad8…` | yes |

The other 876 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-036074.md](Result_MD_Folder/TC-036074.md) | BR60_TS5_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036090.md](Result_MD_Folder/TC-036090.md) | BR60_TS6_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036007.md](Result_MD_Folder/TC-036007.md) | BR60_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036106.md](Result_MD_Folder/TC-036106.md) | BR60_TS7_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036631.md](Result_MD_Folder/TC-036631.md) | BR60_TS61_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036640.md](Result_MD_Folder/TC-036640.md) | BR60_TS26_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036019.md](Result_MD_Folder/TC-036019.md) | BR60_TS1_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036036.md](Result_MD_Folder/TC-036036.md) | BR60_TS2_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036252.md](Result_MD_Folder/TC-036252.md) | BR60_TS11_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036006.md](Result_MD_Folder/TC-036006.md) | BR60_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036105.md](Result_MD_Folder/TC-036105.md) | BR60_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036166.md](Result_MD_Folder/TC-036166.md) | BR60_TS9_TC31: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036641.md](Result_MD_Folder/TC-036641.md) | BR60_TS2_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036151.md](Result_MD_Folder/TC-036151.md) | BR60_TS9_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036165.md](Result_MD_Folder/TC-036165.md) | BR60_TS9_TC30: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036420.md](Result_MD_Folder/TC-036420.md) | BR60_TS17_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-036074-Manual-Validation.md](Manual%20Validation/TC-036074-Manual-Validation.md) | BR60_TS5_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-036090-Manual-Validation.md](Manual%20Validation/TC-036090-Manual-Validation.md) | BR60_TS6_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-036007-Manual-Validation.md](Manual%20Validation/TC-036007-Manual-Validation.md) | BR60_TS1_TC3: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-036106-Manual-Validation.md](Manual%20Validation/TC-036106-Manual-Validation.md) | BR60_TS7_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-036631-Manual-Validation.md](Manual%20Validation/TC-036631-Manual-Validation.md) | BR60_TS61_TC1: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\the_home_depot_gift_card_stored_value --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\the_home_depot_gift_card_stored_value" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 542 test cases of the run; this sheet covers the test cases above.

