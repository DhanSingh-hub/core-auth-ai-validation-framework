# Accel Debit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Accel_Debit_Defect_Sheet_Easy_Read.md](Accel_Debit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `accel_debit` (main run, 446 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [accel_debit](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-d15b96531f` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-019484](#tc-019484), [TC-019669](#tc-019669), [TC-019960](#tc-019960), [TC-019962](#tc-019962), [TC-019743](#tc-019743), [TC-019764](#tc-019764), [TC-019510](#tc-019510), [TC-019468](#tc-019468), [TC-019499](#tc-019499), [TC-019655](#tc-019655), [TC-019967](#tc-019967), [TC-019844](#tc-019844) |
| AI result | FAIL 11 · REVIEW 1 |
| Readiness | 7 `needs_client_input`, 4 `requires_review`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (446 test cases, 766 test data files: FAIL 445 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `accel_debit:main:20261130-171114-58f1ce`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (446 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 18 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 127 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 318 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 153 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 36 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 443 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 170 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 50 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 445 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 35 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 35 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 6 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 23 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 6 | fewer |

New in this run: **C-02**. Gone: D-13, Q-02.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,868 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 1,226 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 642 |

## Defects in this sheet

**In the run** = test cases of the whole run (446) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 127 | 5 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Totals Request does not match the transactions of the flow](#d2) | 18 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [3. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d3) | 1 | 1 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 443 | 11 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 318 | 6 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 35 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. EMV chip data is generated, not captured from a card or simulator](#d7) | 170 | 6 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [8. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d8) | 445 | 11 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [9. Expiry format for stored credentials (entry mode 10) not stated](#d9) | 35 | 3 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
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

[TC-019484](#tc-019484), [TC-019485](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L18), [TC-019486](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L19), [TC-019487](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L20), [TC-019488](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L21), [TC-019493](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L26), [TC-019494](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L27), [TC-019510](#tc-019510), [TC-019527](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L59), [TC-019528](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L60), [TC-019529](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L61), [TC-019530](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L62), [TC-019531](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L63), [TC-019537](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L69), [TC-019538](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L70), [TC-019564](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L91), [TC-019565](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L92), [TC-019566](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L93), [TC-019567](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L94), [TC-019568](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L95), [TC-019573](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L100), [TC-019574](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L101), [TC-019599](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L119), [TC-019600](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L120), [TC-019601](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L121), [TC-019602](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L122), [TC-019603](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L123), [TC-019608](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L128), [TC-019609](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L129), [TC-019634](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L147), [TC-019635](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L148), [TC-019636](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L149), [TC-019637](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L150), [TC-019638](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L151), [TC-019643](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L156), [TC-019644](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L157), [TC-019669](#tc-019669), [TC-019670](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L176), [TC-019671](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L177), [TC-019672](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L178), [TC-019673](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L179), [TC-019678](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L184), [TC-019679](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L185), [TC-019705](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L204), [TC-019706](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L205), [TC-019707](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L206), [TC-019708](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L207), [TC-019709](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L208), [TC-019714](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L213), [TC-019715](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L214), [TC-019729](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L225), [TC-019730](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L226), [TC-019731](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L227), [TC-019732](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L228), [TC-019741](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L237), [TC-019746](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L242), [TC-019748](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L243), [TC-019750](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L245), [TC-019751](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L246), [TC-019752](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L247), [TC-019753](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L248), [TC-019762](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L257), [TC-019767](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L262), [TC-019770](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L264), [TC-019771](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L265), [TC-019772](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L266), [TC-019773](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L267), [TC-019780](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L274), [TC-019784](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L278), [TC-019787](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L280), [TC-019788](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L281), [TC-019789](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L282), [TC-019790](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L283), [TC-019797](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L290), [TC-019801](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L294), [TC-019804](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L296), [TC-019805](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L297), [TC-019806](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L298), [TC-019807](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L299), [TC-019814](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L306), [TC-019818](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L310), [TC-019821](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L312), [TC-019822](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L313), [TC-019823](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L314), [TC-019824](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L315), [TC-019831](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L322), [TC-019835](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L326), [TC-019839](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L329), [TC-019840](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L330), [TC-019842](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L332), [TC-019847](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L336), [TC-019849](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L338), [TC-019850](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L339), [TC-019852](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L341), [TC-019858](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L346), [TC-019859](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L347), [TC-019861](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L349), [TC-019866](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L353), [TC-019867](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L354), [TC-019869](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L356), [TC-019874](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L360), [TC-019875](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L361), [TC-019877](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L363), [TC-019882](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L367), [TC-019883](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L368), [TC-019885](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L370), [TC-019893](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L376), [TC-019923](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L401), [TC-019926](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L404), [TC-019929](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L407), [TC-019931](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L409), [TC-019933](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L411), [TC-019935](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L413), [TC-019960](#tc-019960), [TC-019961](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L433), [TC-019962](#tc-019962), [TC-019963](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L435), [TC-019964](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L436), [TC-019965](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L437), [TC-019966](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L438), [TC-019968](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L440), [TC-019969](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L441), [TC-019970](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L442), [TC-019971](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L443), [TC-019972](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L444), [TC-019973](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L445), [TC-019974](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L446)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019484](#tc-019484) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-019484.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json), [TD-TC-019484.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json) |
| [TC-019669](#tc-019669) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L175)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-019669.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json), [TD-TC-019669.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json) |
| [TC-019960](#tc-019960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-019960.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json) |
| [TC-019962](#tc-019962) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined | Required field Account Number omitted | [TD-TC-019962.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json) |
| [TC-019510](#tc-019510) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L42)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel Debit card (transaction not supported) -> declined | [TD-TC-019510.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019484 | 1 | [TD-TC-019484.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-019484 | 2 | [TD-TC-019484.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-019669 | 1 | [TD-TC-019669.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-019669 | 1 | [TD-TC-019669.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-019669 | 2 | [TD-TC-019669.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-019669 | 2 | [TD-TC-019669.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-019960 | 1 | [TD-TC-019960.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-019960 | 1 | [TD-TC-019960.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-019960 | 1 | [TD-TC-019960.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-019962 | 1 | [TD-TC-019962.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-019962 | 1 | [TD-TC-019962.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L14), [TD-TC-019962.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L15) → `Standard Message Data Segment → AccountNumber, CardDiscretionaryBlockData` | `(empty)` | The card data is empty (Account Number and Card Discretionary Block Data) |
| TC-019962 | 1 | [TD-TC-019962.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-019962 | 1 | [TD-TC-019962.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-019510 | 1 | [TD-TC-019510.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json#L10) → `Standard Message Data Segment → PromptCode` | `C011` | Prompt Code is not valid |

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

**Test data excerpt - [TC-019484](#tc-019484), step 1, `TD-TC-019484.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-019743](#tc-019743), [TC-019744](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L240), [TC-019764](#tc-019764), [TC-019765](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L260), [TC-019782](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L276), [TC-019783](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L277), [TC-019799](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L292), [TC-019800](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L293), [TC-019816](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L308), [TC-019817](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L309), [TC-019833](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L324), [TC-019834](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L325), [TC-019843](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L333), [TC-019853](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L342), [TC-019862](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L350), [TC-019870](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L357), [TC-019878](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L364), [TC-019886](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L371)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019743](#tc-019743) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019743.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json), [TD-TC-019743.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json), [TD-TC-019743.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json) |
| [TC-019764](#tc-019764) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019764.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json), [TD-TC-019764.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json), [TD-TC-019764.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019743 | 3 | [TD-TC-019743.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-019764 | 3 | [TD-TC-019764.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-019743](#tc-019743), step 3, `TD-TC-019743.step3.totals.json` (selected fields, actual then expected):**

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

[TC-019510](#tc-019510)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019510](#tc-019510) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L42)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel Debit card (transaction not supported) -> declined | [TD-TC-019510.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019510 | - | test case record [test_cases.jsonl line 42](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L42) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel Debit card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-019510](#tc-019510), step 1, `TD-TC-019510.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 11 shown (443 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 443 test cases of the run with this defect (click to expand)</summary>

[TC-019468](#tc-019468), [TC-019469](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L2), [TC-019470](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L3), [TC-019471](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L4), [TC-019472](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L5), [TC-019473](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L6), [TC-019474](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L7), [TC-019475](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L8), [TC-019476](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L9), [TC-019477](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L10), [TC-019478](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L11), [TC-019479](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L12), [TC-019480](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L13), [TC-019481](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L14), [TC-019482](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L15), [TC-019483](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L16), [TC-019484](#tc-019484), [TC-019485](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L18), [TC-019486](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L19), [TC-019487](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L20), [TC-019488](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L21), [TC-019489](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L22), [TC-019490](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L23), [TC-019491](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L24), [TC-019492](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L25), [TC-019493](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L26), [TC-019494](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L27), [TC-019495](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L28), [TC-019496](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L29), [TC-019497](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L30), [TC-019498](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L31), [TC-019499](#tc-019499), [TC-019500](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L33), [TC-019501](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L34), [TC-019502](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L35), [TC-019503](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L36), [TC-019504](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L37), [TC-019505](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L38), [TC-019507](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L39), [TC-019508](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L40), [TC-019509](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L41), [TC-019510](#tc-019510), [TC-019511](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L43), [TC-019512](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L44), [TC-019513](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L45), [TC-019514](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L46), [TC-019515](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L47), [TC-019516](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L48), [TC-019517](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L49), [TC-019518](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L50), [TC-019519](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L51), [TC-019520](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L52), [TC-019521](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L53), [TC-019522](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L54), [TC-019523](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L55), [TC-019524](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L56), [TC-019525](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L57), [TC-019526](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L58), [TC-019527](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L59), [TC-019528](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L60), [TC-019529](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L61), [TC-019530](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L62), [TC-019531](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L63), [TC-019532](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L64), [TC-019533](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L65), [TC-019534](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L66), [TC-019535](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L67), [TC-019536](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L68), [TC-019537](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L69), [TC-019538](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L70), [TC-019539](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L71), [TC-019540](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L72), [TC-019541](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L73), [TC-019542](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L74), [TC-019543](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L75), [TC-019544](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L76), [TC-019545](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L77), [TC-019546](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L78), [TC-019547](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L79), [TC-019549](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L80), [TC-019550](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L81), [TC-019552](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L82), [TC-019553](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L83), [TC-019554](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L84), [TC-019555](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L85), [TC-019556](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L86), [TC-019558](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L87), [TC-019559](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L88), [TC-019560](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L89), [TC-019561](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L90), [TC-019564](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L91), [TC-019565](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L92), [TC-019566](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L93), [TC-019567](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L94), [TC-019568](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L95), [TC-019569](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L96), [TC-019570](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L97), [TC-019571](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L98), [TC-019572](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L99), [TC-019573](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L100), [TC-019574](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L101), [TC-019575](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L102), [TC-019576](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L103), [TC-019577](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L104), [TC-019578](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L105), [TC-019579](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L106), [TC-019581](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L107), [TC-019582](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L108), [TC-019585](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L109), [TC-019587](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L110), [TC-019588](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L111), [TC-019589](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L112), [TC-019590](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L113), [TC-019591](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L114), [TC-019593](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L115), [TC-019594](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L116), [TC-019595](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L117), [TC-019596](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L118), [TC-019599](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L119), [TC-019600](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L120), [TC-019601](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L121), [TC-019602](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L122), [TC-019603](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L123), [TC-019604](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L124), [TC-019605](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L125), [TC-019606](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L126), [TC-019607](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L127), [TC-019608](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L128), [TC-019609](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L129), [TC-019610](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L130), [TC-019611](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L131), [TC-019612](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L132), [TC-019613](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L133), [TC-019614](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L134), [TC-019616](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L135), [TC-019617](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L136), [TC-019620](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L137), [TC-019622](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L138), [TC-019623](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L139), [TC-019624](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L140), [TC-019625](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L141), [TC-019626](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L142), [TC-019628](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L143), [TC-019629](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L144), [TC-019630](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L145), [TC-019631](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L146), [TC-019634](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L147), [TC-019635](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L148), [TC-019636](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L149), [TC-019637](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L150), [TC-019638](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L151), [TC-019639](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L152), [TC-019640](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L153), [TC-019641](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L154), [TC-019642](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L155), [TC-019643](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L156), [TC-019644](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L157), [TC-019645](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L158), [TC-019646](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L159), [TC-019647](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L160), [TC-019648](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L161), [TC-019649](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L162), [TC-019651](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L163), [TC-019652](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L164), [TC-019655](#tc-019655), [TC-019657](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L166), [TC-019658](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L167), [TC-019659](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L168), [TC-019660](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L169), [TC-019661](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L170), [TC-019663](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L171), [TC-019664](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L172), [TC-019665](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L173), [TC-019666](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L174), [TC-019669](#tc-019669), [TC-019670](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L176), [TC-019671](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L177), [TC-019672](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L178), [TC-019673](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L179), [TC-019674](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L180), [TC-019675](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L181), [TC-019676](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L182), [TC-019677](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L183), [TC-019678](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L184), [TC-019679](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L185), [TC-019680](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L186), [TC-019681](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L187), [TC-019682](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L188), [TC-019683](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L189), [TC-019684](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L190), [TC-019685](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L191), [TC-019686](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L192), [TC-019690](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L193), [TC-019691](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L194), [TC-019693](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L195), [TC-019694](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L196), [TC-019695](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L197), [TC-019696](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L198), [TC-019697](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L199), [TC-019699](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L200), [TC-019700](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L201), [TC-019701](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L202), [TC-019702](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L203), [TC-019705](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L204), [TC-019706](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L205), [TC-019707](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L206), [TC-019708](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L207), [TC-019709](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L208), [TC-019710](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L209), [TC-019711](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L210), [TC-019712](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L211), [TC-019713](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L212), [TC-019714](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L213), [TC-019715](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L214), [TC-019716](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L215), [TC-019717](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L216), [TC-019718](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L217), [TC-019719](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L218), [TC-019720](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L219), [TC-019722](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L220), [TC-019723](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L221), [TC-019726](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L222), [TC-019727](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L223), [TC-019728](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L224), [TC-019729](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L225), [TC-019730](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L226), [TC-019731](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L227), [TC-019732](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L228), [TC-019733](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L229), [TC-019734](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L230), [TC-019735](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L231), [TC-019736](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L232), [TC-019737](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L233), [TC-019738](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L234), [TC-019739](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L235), [TC-019740](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L236), [TC-019741](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L237), [TC-019742](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L238), [TC-019743](#tc-019743), [TC-019744](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L240), [TC-019745](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L241), [TC-019746](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L242), [TC-019748](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L243), [TC-019749](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L244), [TC-019750](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L245), [TC-019751](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L246), [TC-019752](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L247), [TC-019753](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L248), [TC-019754](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L249), [TC-019755](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L250) and 193 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019484](#tc-019484) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-019484.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json), [TD-TC-019484.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json) |
| [TC-019669](#tc-019669) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L175)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-019669.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json), [TD-TC-019669.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json) |
| [TC-019960](#tc-019960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-019960.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json) |
| [TC-019962](#tc-019962) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined | Required field Account Number omitted | [TD-TC-019962.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json) |
| [TC-019743](#tc-019743) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019743.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json), [TD-TC-019743.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json), [TD-TC-019743.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json) |
| [TC-019764](#tc-019764) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019764.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json), [TD-TC-019764.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json), [TD-TC-019764.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json) |
| [TC-019510](#tc-019510) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L42)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel Debit card (transaction not supported) -> declined | [TD-TC-019510.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json) |
| [TC-019468](#tc-019468) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-019468.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json), [TD-TC-019468.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json) |
| [TC-019499](#tc-019499) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L32)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-019499.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json), [TD-TC-019499.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step2.totals.json) |
| [TC-019655](#tc-019655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L165)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-019655.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json) |
| [TC-019844](#tc-019844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019844.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json), [TD-TC-019844.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019484 | - | [TD-TC-019484.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L9), [TD-TC-019484.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019669 | - | [TD-TC-019669.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L9), [TD-TC-019669.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019960 | - | [TD-TC-019960.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019962 | - | [TD-TC-019962.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019743 | - | [TD-TC-019743.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L9), [TD-TC-019743.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019764 | - | [TD-TC-019764.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L9), [TD-TC-019764.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019510 | - | [TD-TC-019510.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019468 | - | [TD-TC-019468.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L9), [TD-TC-019468.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019499 | - | [TD-TC-019499.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019655 | - | [TD-TC-019655.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019844 | - | [TD-TC-019844.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-019484](#tc-019484), step 1, `TD-TC-019484.step1.purchase.json` (selected fields, actual then expected):**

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

**Priority:** High · **Kind:** Test data defect · **Test cases:** 6 shown (318 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 318 test cases of the run with this defect (click to expand)</summary>

[TC-019468](#tc-019468), [TC-019469](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L2), [TC-019470](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L3), [TC-019471](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L4), [TC-019472](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L5), [TC-019473](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L6), [TC-019474](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L7), [TC-019475](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L8), [TC-019476](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L9), [TC-019477](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L10), [TC-019478](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L11), [TC-019479](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L12), [TC-019480](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L13), [TC-019481](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L14), [TC-019482](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L15), [TC-019483](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L16), [TC-019489](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L22), [TC-019490](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L23), [TC-019491](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L24), [TC-019492](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L25), [TC-019495](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L28), [TC-019496](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L29), [TC-019497](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L30), [TC-019498](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L31), [TC-019499](#tc-019499), [TC-019500](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L33), [TC-019501](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L34), [TC-019502](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L35), [TC-019503](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L36), [TC-019504](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L37), [TC-019505](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L38), [TC-019507](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L39), [TC-019508](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L40), [TC-019509](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L41), [TC-019511](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L43), [TC-019512](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L44), [TC-019513](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L45), [TC-019514](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L46), [TC-019515](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L47), [TC-019516](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L48), [TC-019517](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L49), [TC-019518](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L50), [TC-019519](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L51), [TC-019520](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L52), [TC-019521](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L53), [TC-019522](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L54), [TC-019523](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L55), [TC-019524](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L56), [TC-019525](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L57), [TC-019526](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L58), [TC-019532](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L64), [TC-019533](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L65), [TC-019534](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L66), [TC-019535](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L67), [TC-019536](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L68), [TC-019539](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L71), [TC-019540](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L72), [TC-019541](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L73), [TC-019542](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L74), [TC-019543](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L75), [TC-019544](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L76), [TC-019545](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L77), [TC-019546](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L78), [TC-019547](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L79), [TC-019549](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L80), [TC-019550](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L81), [TC-019552](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L82), [TC-019553](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L83), [TC-019554](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L84), [TC-019555](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L85), [TC-019556](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L86), [TC-019558](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L87), [TC-019559](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L88), [TC-019560](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L89), [TC-019561](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L90), [TC-019569](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L96), [TC-019570](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L97), [TC-019571](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L98), [TC-019572](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L99), [TC-019575](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L102), [TC-019576](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L103), [TC-019577](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L104), [TC-019578](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L105), [TC-019579](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L106), [TC-019581](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L107), [TC-019582](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L108), [TC-019585](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L109), [TC-019587](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L110), [TC-019588](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L111), [TC-019589](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L112), [TC-019590](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L113), [TC-019591](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L114), [TC-019593](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L115), [TC-019594](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L116), [TC-019595](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L117), [TC-019596](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L118), [TC-019604](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L124), [TC-019605](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L125), [TC-019606](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L126), [TC-019607](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L127), [TC-019610](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L130), [TC-019611](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L131), [TC-019612](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L132), [TC-019613](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L133), [TC-019614](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L134), [TC-019616](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L135), [TC-019617](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L136), [TC-019620](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L137), [TC-019622](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L138), [TC-019623](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L139), [TC-019624](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L140), [TC-019625](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L141), [TC-019626](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L142), [TC-019628](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L143), [TC-019629](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L144), [TC-019630](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L145), [TC-019631](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L146), [TC-019639](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L152), [TC-019640](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L153), [TC-019641](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L154), [TC-019642](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L155), [TC-019645](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L158), [TC-019646](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L159), [TC-019647](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L160), [TC-019648](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L161), [TC-019649](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L162), [TC-019651](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L163), [TC-019652](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L164), [TC-019655](#tc-019655), [TC-019657](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L166), [TC-019658](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L167), [TC-019659](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L168), [TC-019660](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L169), [TC-019661](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L170), [TC-019663](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L171), [TC-019664](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L172), [TC-019665](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L173), [TC-019666](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L174), [TC-019674](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L180), [TC-019675](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L181), [TC-019676](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L182), [TC-019677](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L183), [TC-019680](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L186), [TC-019681](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L187), [TC-019682](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L188), [TC-019683](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L189), [TC-019684](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L190), [TC-019685](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L191), [TC-019686](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L192), [TC-019690](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L193), [TC-019691](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L194), [TC-019693](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L195), [TC-019694](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L196), [TC-019695](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L197), [TC-019696](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L198), [TC-019697](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L199), [TC-019699](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L200), [TC-019700](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L201), [TC-019701](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L202), [TC-019702](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L203), [TC-019710](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L209), [TC-019711](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L210), [TC-019712](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L211), [TC-019713](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L212), [TC-019716](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L215), [TC-019717](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L216), [TC-019718](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L217), [TC-019719](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L218), [TC-019720](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L219), [TC-019722](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L220), [TC-019723](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L221), [TC-019726](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L222), [TC-019727](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L223), [TC-019728](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L224), [TC-019733](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L229), [TC-019734](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L230), [TC-019735](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L231), [TC-019736](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L232), [TC-019737](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L233), [TC-019738](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L234), [TC-019739](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L235), [TC-019740](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L236), [TC-019742](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L238), [TC-019743](#tc-019743), [TC-019744](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L240), [TC-019745](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L241), [TC-019749](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L244), [TC-019754](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L249), [TC-019755](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L250), [TC-019756](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L251), [TC-019757](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L252), [TC-019758](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L253), [TC-019759](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L254), [TC-019760](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L255), [TC-019761](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L256), [TC-019763](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L258), [TC-019764](#tc-019764), [TC-019765](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L260), [TC-019766](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L261), [TC-019769](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L263), [TC-019774](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L268), [TC-019775](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L269), [TC-019776](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L270), [TC-019777](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L271), [TC-019778](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L272), [TC-019779](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L273), [TC-019781](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L275), [TC-019782](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L276), [TC-019783](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L277), [TC-019786](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L279), [TC-019791](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L284), [TC-019792](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L285), [TC-019793](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L286), [TC-019794](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L287), [TC-019795](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L288), [TC-019796](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L289), [TC-019798](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L291), [TC-019799](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L292), [TC-019800](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L293), [TC-019803](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L295), [TC-019808](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L300), [TC-019809](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L301), [TC-019810](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L302), [TC-019811](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L303), [TC-019812](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L304), [TC-019813](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L305), [TC-019815](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L307), [TC-019816](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L308), [TC-019817](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L309), [TC-019820](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L311), [TC-019825](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L316), [TC-019826](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L317), [TC-019827](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L318), [TC-019828](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L319), [TC-019829](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L320), [TC-019830](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L321), [TC-019832](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L323), [TC-019833](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L324), [TC-019834](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L325), [TC-019837](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L327), [TC-019838](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L328), [TC-019841](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L331), [TC-019843](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L333), [TC-019844](#tc-019844), [TC-019845](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L335), [TC-019848](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L337), [TC-019851](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L340), [TC-019853](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L342), [TC-019854](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L343), [TC-019855](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L344) and 68 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019743](#tc-019743) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019743.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json), [TD-TC-019743.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json), [TD-TC-019743.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json) |
| [TC-019764](#tc-019764) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019764.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json), [TD-TC-019764.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json), [TD-TC-019764.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json) |
| [TC-019468](#tc-019468) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-019468.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json), [TD-TC-019468.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json) |
| [TC-019499](#tc-019499) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L32)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-019499.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json), [TD-TC-019499.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step2.totals.json) |
| [TC-019655](#tc-019655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L165)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-019655.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json) |
| [TC-019844](#tc-019844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019844.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json), [TD-TC-019844.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019743 | 1 | [TD-TC-019743.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-019743 | 2 | [TD-TC-019743.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-019743 | 3 | [TD-TC-019743.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-019764 | 1 | [TD-TC-019764.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-019764 | 2 | [TD-TC-019764.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-019764 | 3 | [TD-TC-019764.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-019468 | 1 | [TD-TC-019468.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-019468 | 2 | [TD-TC-019468.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-019499 | 1 | [TD-TC-019499.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-019499 | 2 | [TD-TC-019499.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-019655 | 1 | [TD-TC-019655.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-019655 | 1 | [TD-TC-019655.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-019844 | 1 | [TD-TC-019844.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7011` | Prompt Code is not valid |
| TC-019844 | 2 | [TD-TC-019844.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |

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

**Test data excerpt - [TC-019743](#tc-019743), step 1, `TD-TC-019743.step1.auth-only.json` (selected fields, actual then expected):**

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

[TC-019485](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L18), [TC-019488](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L21), [TC-019528](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L60), [TC-019531](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L63), [TC-019565](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L92), [TC-019568](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L95), [TC-019600](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L120), [TC-019603](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L123), [TC-019635](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L148), [TC-019638](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L151), [TC-019670](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L176), [TC-019673](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L179), [TC-019706](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L205), [TC-019709](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L208), [TC-019730](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L226), [TC-019732](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L228), [TC-019751](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L246), [TC-019753](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L248), [TC-019771](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L265), [TC-019773](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L267), [TC-019788](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L281), [TC-019790](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L283), [TC-019805](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L297), [TC-019807](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L299), [TC-019822](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L313), [TC-019824](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L315), [TC-019840](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L330), [TC-019850](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L339), [TC-019859](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L347), [TC-019867](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L354), [TC-019875](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L361), [TC-019883](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L368), [TC-019967](#tc-019967), [TC-019968](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L440), [TC-019969](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L441)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019967](#tc-019967) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L439)) | `ready` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-019967.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019967.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019967 | 1 | [TD-TC-019967.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019967.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

[TC-019468](#tc-019468), [TC-019469](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L2), [TC-019470](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L3), [TC-019471](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L4), [TC-019472](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L5), [TC-019473](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L6), [TC-019474](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L7), [TC-019475](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L8), [TC-019476](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L9), [TC-019477](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L10), [TC-019478](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L11), [TC-019479](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L12), [TC-019480](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L13), [TC-019481](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L14), [TC-019482](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L15), [TC-019483](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L16), [TC-019484](#tc-019484), [TC-019485](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L18), [TC-019486](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L19), [TC-019487](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L20), [TC-019488](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L21), [TC-019489](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L22), [TC-019490](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L23), [TC-019491](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L24), [TC-019492](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L25), [TC-019493](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L26), [TC-019494](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L27), [TC-019495](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L28), [TC-019496](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L29), [TC-019497](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L30), [TC-019498](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L31), [TC-019499](#tc-019499), [TC-019500](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L33), [TC-019501](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L34), [TC-019502](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L35), [TC-019503](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L36), [TC-019504](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L37), [TC-019505](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L38), [TC-019507](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L39), [TC-019508](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L40), [TC-019509](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L41), [TC-019511](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L43), [TC-019512](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L44), [TC-019513](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L45), [TC-019514](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L46), [TC-019515](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L47), [TC-019516](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L48), [TC-019517](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L49), [TC-019518](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L50), [TC-019519](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L51), [TC-019520](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L52), [TC-019521](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L53), [TC-019522](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L54), [TC-019523](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L55), [TC-019524](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L56), [TC-019525](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L57), [TC-019526](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L58), [TC-019527](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L59), [TC-019528](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L60), [TC-019529](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L61), [TC-019530](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L62), [TC-019531](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L63), [TC-019532](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L64), [TC-019533](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L65), [TC-019534](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L66), [TC-019535](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L67), [TC-019536](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L68), [TC-019537](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L69), [TC-019538](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L70), [TC-019539](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L71), [TC-019540](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L72), [TC-019541](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L73), [TC-019542](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L74), [TC-019543](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L75), [TC-019544](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L76), [TC-019545](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L77), [TC-019546](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L78), [TC-019547](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L79), [TC-019549](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L80), [TC-019726](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L222), [TC-019727](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L223), [TC-019728](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L224), [TC-019729](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L225), [TC-019730](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L226), [TC-019731](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L227), [TC-019732](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L228), [TC-019733](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L229), [TC-019734](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L230), [TC-019735](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L231), [TC-019736](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L232), [TC-019737](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L233), [TC-019738](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L234), [TC-019739](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L235), [TC-019740](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L236), [TC-019741](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L237), [TC-019742](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L238), [TC-019743](#tc-019743), [TC-019744](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L240), [TC-019745](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L241), [TC-019746](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L242), [TC-019748](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L243), [TC-019749](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L244), [TC-019750](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L245), [TC-019751](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L246), [TC-019752](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L247), [TC-019753](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L248), [TC-019754](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L249), [TC-019755](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L250), [TC-019756](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L251), [TC-019757](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L252), [TC-019758](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L253), [TC-019759](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L254), [TC-019760](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L255), [TC-019761](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L256), [TC-019762](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L257), [TC-019763](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L258), [TC-019764](#tc-019764), [TC-019765](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L260), [TC-019766](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L261), [TC-019767](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L262), [TC-019837](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L327), [TC-019838](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L328), [TC-019839](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L329), [TC-019840](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L330), [TC-019841](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L331), [TC-019842](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L332), [TC-019843](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L333), [TC-019844](#tc-019844), [TC-019845](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L335), [TC-019847](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L336), [TC-019848](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L337), [TC-019849](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L338), [TC-019850](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L339), [TC-019851](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L340), [TC-019852](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L341), [TC-019853](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L342), [TC-019854](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L343), [TC-019855](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L344), [TC-019889](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L373), [TC-019890](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L374), [TC-019891](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L375), [TC-019893](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L376), [TC-019894](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L377), [TC-019895](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L378), [TC-019896](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L379), [TC-019910](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L388), [TC-019911](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L389), [TC-019916](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L394), [TC-019917](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L395), [TC-019922](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L400), [TC-019923](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L401), [TC-019924](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L402), [TC-019925](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L403), [TC-019926](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L404), [TC-019927](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L405), [TC-019936](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L414), [TC-019938](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L415), [TC-019948](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L420), [TC-019949](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L421), [TC-019954](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L426), [TC-019955](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L427), [TC-019961](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L433), [TC-019963](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L435), [TC-019965](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L437), [TC-019966](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L438), [TC-019969](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L441), [TC-019970](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L442), [TC-019971](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L443), [TC-019972](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L444), [TC-019973](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L445)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019484](#tc-019484) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-019484.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json), [TD-TC-019484.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json) |
| [TC-019743](#tc-019743) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019743.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json), [TD-TC-019743.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json), [TD-TC-019743.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json) |
| [TC-019764](#tc-019764) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019764.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json), [TD-TC-019764.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json), [TD-TC-019764.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json) |
| [TC-019468](#tc-019468) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-019468.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json), [TD-TC-019468.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json) |
| [TC-019499](#tc-019499) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L32)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-019499.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json), [TD-TC-019499.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step2.totals.json) |
| [TC-019844](#tc-019844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019844.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json), [TD-TC-019844.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019484 | - | [TD-TC-019484.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-019484 | - | [TD-TC-019484.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=B606A16E4B9EFDE4, 9F36=1F60, 9F37=BE5AC96F, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-019743 | - | [TD-TC-019743.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-019743 | - | [TD-TC-019743.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=4FD67201BD5C516D, 9F36=B4CD, 9F37=81B5F40E, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-019764 | - | [TD-TC-019764.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-019764 | - | [TD-TC-019764.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=EF0C9E1C9BDF4BFD, 9F36=4950, 9F37=0F8F10BF, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-019764 | - | [TD-TC-019764.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-019468 | - | [TD-TC-019468.step1.purchase.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-019468 | - | [TD-TC-019468.step1.purchase.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L59) → `EMV Request Data Segment → EMVChipData` | `9F26=19EB3765762D0A0B, 9F36=3D8B, 9F37=946882C7, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-019499 | - | [TD-TC-019499.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-019499 | - | [TD-TC-019499.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=06CB4682660433BE, 9F36=A9CF, 9F37=43E17262, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-019844 | - | [TD-TC-019844.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-019844 | - | [TD-TC-019844.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=5399552E44E4779C, 9F36=041E, 9F37=36D76BDA, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 11 shown (445 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 445 test cases of the run with this defect (click to expand)</summary>

[TC-019468](#tc-019468), [TC-019469](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L2), [TC-019470](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L3), [TC-019471](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L4), [TC-019472](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L5), [TC-019473](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L6), [TC-019474](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L7), [TC-019475](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L8), [TC-019476](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L9), [TC-019477](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L10), [TC-019478](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L11), [TC-019479](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L12), [TC-019480](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L13), [TC-019481](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L14), [TC-019482](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L15), [TC-019483](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L16), [TC-019484](#tc-019484), [TC-019485](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L18), [TC-019486](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L19), [TC-019487](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L20), [TC-019488](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L21), [TC-019489](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L22), [TC-019490](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L23), [TC-019491](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L24), [TC-019492](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L25), [TC-019493](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L26), [TC-019494](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L27), [TC-019495](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L28), [TC-019496](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L29), [TC-019497](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L30), [TC-019498](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L31), [TC-019499](#tc-019499), [TC-019500](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L33), [TC-019501](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L34), [TC-019502](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L35), [TC-019503](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L36), [TC-019504](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L37), [TC-019505](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L38), [TC-019507](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L39), [TC-019508](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L40), [TC-019509](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L41), [TC-019510](#tc-019510), [TC-019511](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L43), [TC-019512](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L44), [TC-019513](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L45), [TC-019514](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L46), [TC-019515](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L47), [TC-019516](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L48), [TC-019517](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L49), [TC-019518](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L50), [TC-019519](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L51), [TC-019520](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L52), [TC-019521](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L53), [TC-019522](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L54), [TC-019523](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L55), [TC-019524](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L56), [TC-019525](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L57), [TC-019526](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L58), [TC-019527](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L59), [TC-019528](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L60), [TC-019529](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L61), [TC-019530](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L62), [TC-019531](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L63), [TC-019532](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L64), [TC-019533](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L65), [TC-019534](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L66), [TC-019535](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L67), [TC-019536](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L68), [TC-019537](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L69), [TC-019538](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L70), [TC-019539](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L71), [TC-019540](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L72), [TC-019541](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L73), [TC-019542](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L74), [TC-019543](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L75), [TC-019544](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L76), [TC-019545](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L77), [TC-019546](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L78), [TC-019547](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L79), [TC-019549](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L80), [TC-019550](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L81), [TC-019552](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L82), [TC-019553](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L83), [TC-019554](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L84), [TC-019555](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L85), [TC-019556](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L86), [TC-019558](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L87), [TC-019559](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L88), [TC-019560](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L89), [TC-019561](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L90), [TC-019564](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L91), [TC-019565](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L92), [TC-019566](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L93), [TC-019567](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L94), [TC-019568](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L95), [TC-019569](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L96), [TC-019570](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L97), [TC-019571](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L98), [TC-019572](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L99), [TC-019573](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L100), [TC-019574](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L101), [TC-019575](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L102), [TC-019576](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L103), [TC-019577](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L104), [TC-019578](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L105), [TC-019579](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L106), [TC-019581](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L107), [TC-019582](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L108), [TC-019585](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L109), [TC-019587](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L110), [TC-019588](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L111), [TC-019589](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L112), [TC-019590](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L113), [TC-019591](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L114), [TC-019593](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L115), [TC-019594](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L116), [TC-019595](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L117), [TC-019596](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L118), [TC-019599](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L119), [TC-019600](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L120), [TC-019601](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L121), [TC-019602](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L122), [TC-019603](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L123), [TC-019604](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L124), [TC-019605](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L125), [TC-019606](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L126), [TC-019607](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L127), [TC-019608](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L128), [TC-019609](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L129), [TC-019610](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L130), [TC-019611](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L131), [TC-019612](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L132), [TC-019613](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L133), [TC-019614](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L134), [TC-019616](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L135), [TC-019617](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L136), [TC-019620](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L137), [TC-019622](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L138), [TC-019623](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L139), [TC-019624](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L140), [TC-019625](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L141), [TC-019626](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L142), [TC-019628](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L143), [TC-019629](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L144), [TC-019630](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L145), [TC-019631](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L146), [TC-019634](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L147), [TC-019635](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L148), [TC-019636](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L149), [TC-019637](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L150), [TC-019638](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L151), [TC-019639](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L152), [TC-019640](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L153), [TC-019641](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L154), [TC-019642](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L155), [TC-019643](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L156), [TC-019644](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L157), [TC-019645](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L158), [TC-019646](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L159), [TC-019647](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L160), [TC-019648](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L161), [TC-019649](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L162), [TC-019651](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L163), [TC-019652](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L164), [TC-019655](#tc-019655), [TC-019657](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L166), [TC-019658](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L167), [TC-019659](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L168), [TC-019660](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L169), [TC-019661](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L170), [TC-019663](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L171), [TC-019664](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L172), [TC-019665](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L173), [TC-019666](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L174), [TC-019669](#tc-019669), [TC-019670](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L176), [TC-019671](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L177), [TC-019672](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L178), [TC-019673](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L179), [TC-019674](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L180), [TC-019675](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L181), [TC-019676](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L182), [TC-019677](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L183), [TC-019678](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L184), [TC-019679](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L185), [TC-019680](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L186), [TC-019681](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L187), [TC-019682](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L188), [TC-019683](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L189), [TC-019684](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L190), [TC-019685](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L191), [TC-019686](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L192), [TC-019690](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L193), [TC-019691](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L194), [TC-019693](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L195), [TC-019694](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L196), [TC-019695](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L197), [TC-019696](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L198), [TC-019697](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L199), [TC-019699](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L200), [TC-019700](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L201), [TC-019701](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L202), [TC-019702](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L203), [TC-019705](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L204), [TC-019706](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L205), [TC-019707](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L206), [TC-019708](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L207), [TC-019709](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L208), [TC-019710](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L209), [TC-019711](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L210), [TC-019712](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L211), [TC-019713](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L212), [TC-019714](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L213), [TC-019715](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L214), [TC-019716](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L215), [TC-019717](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L216), [TC-019718](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L217), [TC-019719](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L218), [TC-019720](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L219), [TC-019722](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L220), [TC-019723](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L221), [TC-019726](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L222), [TC-019727](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L223), [TC-019728](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L224), [TC-019729](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L225), [TC-019730](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L226), [TC-019731](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L227), [TC-019732](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L228), [TC-019733](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L229), [TC-019734](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L230), [TC-019735](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L231), [TC-019736](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L232), [TC-019737](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L233), [TC-019738](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L234), [TC-019739](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L235), [TC-019740](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L236), [TC-019741](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L237), [TC-019742](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L238), [TC-019743](#tc-019743), [TC-019744](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L240), [TC-019745](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L241), [TC-019746](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L242), [TC-019748](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L243), [TC-019749](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L244), [TC-019750](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L245), [TC-019751](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L246), [TC-019752](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L247), [TC-019753](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L248), [TC-019754](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L249), [TC-019755](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L250) and 195 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019484](#tc-019484) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-019484.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json), [TD-TC-019484.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json) |
| [TC-019669](#tc-019669) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L175)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-019669.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json), [TD-TC-019669.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json) |
| [TC-019960](#tc-019960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-019960.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json) |
| [TC-019962](#tc-019962) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined | Required field Account Number omitted | [TD-TC-019962.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json) |
| [TC-019743](#tc-019743) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019743.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json), [TD-TC-019743.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json), [TD-TC-019743.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json) |
| [TC-019764](#tc-019764) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019764.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json), [TD-TC-019764.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json), [TD-TC-019764.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json) |
| [TC-019510](#tc-019510) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L42)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel Debit card (transaction not supported) -> declined | [TD-TC-019510.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json) |
| [TC-019468](#tc-019468) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-019468.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json), [TD-TC-019468.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json) |
| [TC-019499](#tc-019499) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L32)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-019499.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json), [TD-TC-019499.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step2.totals.json) |
| [TC-019655](#tc-019655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L165)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-019655.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json) |
| [TC-019844](#tc-019844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019844.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json), [TD-TC-019844.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019484 | 1 | [TD-TC-019484.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533736886657661` | Declared stand-in (awaiting_client_value): Account Number |
| TC-019484 | 1 | [TD-TC-019484.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `29052014654012213910` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-019484 | 1 | [TD-TC-019484.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `C94A8E224636747F13908976772CCE3976F5` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-019484 | 2 | [TD-TC-019484.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533736886657661` | Declared stand-in (awaiting_client_value): Account Number |
| TC-019484 | 2 | [TD-TC-019484.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2905` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-019669 | 1 | [TD-TC-019669.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560861284583305` | Declared stand-in (awaiting_client_value): Account Number |
| TC-019669 | 1 | [TD-TC-019669.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0927` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-019669 | 1 | [TD-TC-019669.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `6056CE3198B8FB9D660A0060AD8E1FA9D934` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-019669 | 2 | [TD-TC-019669.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560861284583305` | Declared stand-in (awaiting_client_value): Account Number |
| TC-019669 | 2 | [TD-TC-019669.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2709` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-019960 | 1 | [TD-TC-019960.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567639976749159` | Declared stand-in (awaiting_client_value): Account Number |
| TC-019960 | 1 | [TD-TC-019960.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1230` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-019960 | 1 | [TD-TC-019960.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `055A215A8687961B233866418F66DC193BBF` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-019962 | 1 | [TD-TC-019962.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `6F34D067CBD1E40783B208D54E0B632241DD` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-019743 | 1 | [TD-TC-019743.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565398738566342` | Declared stand-in (awaiting_client_value): Account Number |
| TC-019743 | 1 | [TD-TC-019743.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31112017047422154710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-019743 | 1 | [TD-TC-019743.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `C39E803B067CAD91535384CE45689114E4C0` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-019743 | 2 | [TD-TC-019743.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565398738566342` | Declared stand-in (awaiting_client_value): Account Number |
| TC-019743 | 2 | [TD-TC-019743.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3111` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-019764 | 1 | [TD-TC-019764.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5569698653829526` | Declared stand-in (awaiting_client_value): Account Number |
| TC-019764 | 1 | [TD-TC-019764.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `29062016296815058910` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-019764 | 1 | [TD-TC-019764.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `EA82C15C136D88C9720F552B0B81BE823E1C` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-019764 | 2 | [TD-TC-019764.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5569698653829526` | Declared stand-in (awaiting_client_value): Account Number |
| TC-019764 | 2 | [TD-TC-019764.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2906` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| + 5 more with the same kind of finding: [TC-019510](#tc-019510), [TC-019468](#tc-019468), [TC-019499](#tc-019499), [TC-019655](#tc-019655), [TC-019844](#tc-019844) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-019484.step1.purchase.meta.json lists AccountNumber = '5533736886657661' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533736886657661'.
- Declared stand-in: test_data_meta/TD-TC-019484.step1.purchase.meta.json lists CardDiscretionaryBlockData = '29052014654012213910' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29052014654012213910'.
- Declared stand-in: test_data_meta/TD-TC-019484.step1.purchase.meta.json lists EncryptedPINBlockData = 'C94A8E224636747F13908976772CCE3976F5' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'C94A8E224636747F13908976772CCE3976F5'.
- Declared stand-in: test_data_meta/TD-TC-019484.step2.reversal.meta.json lists AccountNumber = '5533736886657661' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533736886657661'.
- Declared stand-in: test_data_meta/TD-TC-019484.step2.reversal.meta.json lists CardDiscretionaryBlockData = '2905' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2905'.
- Declared stand-in: test_data_meta/TD-TC-019669.step1.purchase.meta.json lists EncryptedPINBlockData = '6056CE3198B8FB9D660A0060AD8E1FA9D934' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '6056CE3198B8FB9D660A0060AD8E1FA9D934'.
- Declared stand-in: test_data_meta/TD-TC-019960.meta.json lists AccountNumber = '5567639976749159' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567639976749159'.
- Declared stand-in: test_data_meta/TD-TC-019960.meta.json lists CardDiscretionaryBlockData = '1230' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1230'.
- Declared stand-in: test_data_meta/TD-TC-019960.meta.json lists EncryptedPINBlockData = '055A215A8687961B233866418F66DC193BBF' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '055A215A8687961B233866418F66DC193BBF'.
- Declared stand-in: test_data_meta/TD-TC-019962.meta.json lists EncryptedPINBlockData = '6F34D067CBD1E40783B208D54E0B632241DD' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '6F34D067CBD1E40783B208D54E0B632241DD'.
- Declared stand-in: test_data_meta/TD-TC-019743.step1.auth-only.meta.json lists AccountNumber = '5565398738566342' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5565398738566342'.
- Declared stand-in: test_data_meta/TD-TC-019743.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '31112017047422154710' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31112017047422154710'.
- Declared stand-in: test_data_meta/TD-TC-019743.step1.auth-only.meta.json lists EncryptedPINBlockData = 'C39E803B067CAD91535384CE45689114E4C0' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'C39E803B067CAD91535384CE45689114E4C0'.
- Declared stand-in: test_data_meta/TD-TC-019743.step2.completion.meta.json lists AccountNumber = '5565398738566342' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5565398738566342'.
- Declared stand-in: test_data_meta/TD-TC-019743.step2.completion.meta.json lists CardDiscretionaryBlockData = '3111' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3111'.
- Declared stand-in: test_data_meta/TD-TC-019764.step1.auth-only.meta.json lists EncryptedPINBlockData = 'EA82C15C136D88C9720F552B0B81BE823E1C' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'EA82C15C136D88C9720F552B0B81BE823E1C'.
- Declared stand-in: test_data_meta/TD-TC-019510.meta.json lists CardDiscretionaryBlockData = '2804' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2804'.
- Declared stand-in: test_data_meta/TD-TC-019468.step1.purchase.meta.json lists EncryptedPINBlockData = '4FC4978D65589706A529967D95A412BF5EF1' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '4FC4978D65589706A529967D95A412BF5EF1'.
- Declared stand-in: test_data_meta/TD-TC-019499.step1.purchase.meta.json lists EncryptedPINBlockData = '675BFA0D0AB57BD9882B1298FA4069526F8E' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '675BFA0D0AB57BD9882B1298FA4069526F8E'.
- Declared stand-in: test_data_meta/TD-TC-019844.step1.return.meta.json lists AccountNumber = '5569315140669023' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569315140669023'.
- Declared stand-in: test_data_meta/TD-TC-019844.step1.return.meta.json lists CardDiscretionaryBlockData = '30112011881060795810' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '30112011881060795810'.
- Declared stand-in: test_data_meta/TD-TC-019844.step1.return.meta.json lists EncryptedPINBlockData = 'A9A02E22E4FB21CDFA61B289BE5F6E5F279A' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'A9A02E22E4FB21CDFA61B289BE5F6E5F279A'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-019484](#tc-019484), step 1, `TD-TC-019484.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5533736886657661",
// expected
"AccountNumber": "5533736886657661",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "29052014654012213910",
// expected
"CardDiscretionaryBlockData": "29052014654012213910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 16
"EncryptedPINBlockData": "C94A8E224636747F13908976772CCE3976F5",
// expected
"EncryptedPINBlockData": "C94A8E224636747F13908976772CCE3976F5",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (35 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 35 test cases of the run with this defect (click to expand)</summary>

[TC-019655](#tc-019655), [TC-019657](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L166), [TC-019658](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L167), [TC-019659](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L168), [TC-019660](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L169), [TC-019661](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L170), [TC-019663](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L171), [TC-019664](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L172), [TC-019665](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L173), [TC-019666](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L174), [TC-019669](#tc-019669), [TC-019670](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L176), [TC-019671](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L177), [TC-019672](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L178), [TC-019673](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L179), [TC-019674](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L180), [TC-019675](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L181), [TC-019676](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L182), [TC-019677](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L183), [TC-019678](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L184), [TC-019679](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L185), [TC-019680](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L186), [TC-019681](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L187), [TC-019682](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L188), [TC-019683](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L189), [TC-019684](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L190), [TC-019685](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L191), [TC-019686](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L192), [TC-019690](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L193), [TC-019748](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L243), [TC-019847](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L336), [TC-019893](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L376), [TC-019960](#tc-019960), [TC-019964](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L436), [TC-019968](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L440)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019669](#tc-019669) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L175)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-019669.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json), [TD-TC-019669.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json) |
| [TC-019960](#tc-019960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-019960.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json) |
| [TC-019655](#tc-019655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L165)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-019655.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019669 | - | Card Discretionary Block Data (entry mode 10 steps) | `0927` | Expiry format for stored credentials is not stated |
| TC-019960 | - | Card Discretionary Block Data (entry mode 10 steps) | `1230` | Expiry format for stored credentials is not stated |
| TC-019655 | - | Card Discretionary Block Data (entry mode 10 steps) | `1027` | Expiry format for stored credentials is not stated |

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

[TC-019727](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L223), [TC-019731](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L227), [TC-019732](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L228), [TC-019734](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L230), [TC-019735](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L231), [TC-019736](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L232), [TC-019737](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L233), [TC-019738](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L234), [TC-019739](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L235), [TC-019740](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L236), [TC-019743](#tc-019743), [TC-019746](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L242), [TC-019752](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L247), [TC-019753](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L248), [TC-019755](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L250), [TC-019756](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L251), [TC-019757](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L252), [TC-019758](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L253), [TC-019759](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L254), [TC-019760](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L255), [TC-019761](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L256), [TC-019764](#tc-019764), [TC-019767](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L262)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019743](#tc-019743) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019743.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json), [TD-TC-019743.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json), [TD-TC-019743.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json) |
| [TC-019764](#tc-019764) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019764.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json), [TD-TC-019764.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json), [TD-TC-019764.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019743 | 2 | TD-TC-019743.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-019764 | 2 | TD-TC-019764.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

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

[TC-019498](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L31), [TC-019499](#tc-019499), [TC-019542](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L74), [TC-019543](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L75), [TC-019578](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L105), [TC-019579](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L106), [TC-019613](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L133), [TC-019614](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L134), [TC-019648](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L161), [TC-019649](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L162), [TC-019683](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L189), [TC-019684](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L190), [TC-019719](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L218), [TC-019720](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L219), [TC-019742](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L238), [TC-019743](#tc-019743), [TC-019744](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L240), [TC-019763](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L258), [TC-019764](#tc-019764), [TC-019765](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L260), [TC-019781](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L275), [TC-019782](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L276), [TC-019783](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L277), [TC-019798](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L291), [TC-019799](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L292), [TC-019800](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L293), [TC-019815](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L307), [TC-019816](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L308), [TC-019817](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L309), [TC-019832](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L323), [TC-019833](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L324), [TC-019834](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L325), [TC-019843](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L333), [TC-019844](#tc-019844), [TC-019853](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L342), [TC-019854](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L343), [TC-019862](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L350), [TC-019863](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L351), [TC-019870](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L357), [TC-019871](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L358), [TC-019878](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L364), [TC-019879](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L365), [TC-019886](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L371), [TC-019887](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L372), [TC-019890](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L374), [TC-019895](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L378), [TC-019899](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L381), [TC-019902](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L383), [TC-019905](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L385), [TC-019908](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L387)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019743](#tc-019743) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019743.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json), [TD-TC-019743.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json), [TD-TC-019743.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json) |
| [TC-019764](#tc-019764) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019764.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json), [TD-TC-019764.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json), [TD-TC-019764.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json) |
| [TC-019499](#tc-019499) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L32)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-019499.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json), [TD-TC-019499.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step2.totals.json) |
| [TC-019844](#tc-019844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019844.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json), [TD-TC-019844.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019743 | 3 | [TD-TC-019743.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5) → `Totals Data Segment` | `JUI3GI1G, 5R4KCTB3, MSTLSHAT` | The device version fields of the Totals Request are generated values |
| TC-019764 | 3 | [TD-TC-019764.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json#L5) → `Totals Data Segment` | `06QXFIOD, F74C0FZ6, IAYFX0ER` | The device version fields of the Totals Request are generated values |
| TC-019499 | 2 | [TD-TC-019499.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step2.totals.json#L5) → `Totals Data Segment` | `T8LVT8SB, AIK0E60T, 4B16CHZE` | The device version fields of the Totals Request are generated values |
| TC-019844 | 2 | [TD-TC-019844.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json#L5) → `Totals Data Segment` | `S3DA6YFF, E23I1UCR, J4JQSN40` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-019743](#tc-019743), step 3, `TD-TC-019743.step3.totals.json` (selected fields, actual then expected):**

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

[TC-019743](#tc-019743), [TC-019764](#tc-019764), [TC-019782](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L276), [TC-019799](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L292), [TC-019816](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L308), [TC-019833](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L324)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019743](#tc-019743) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019743.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json), [TD-TC-019743.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json), [TD-TC-019743.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json) |
| [TC-019764](#tc-019764) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-019764.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json), [TD-TC-019764.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json), [TD-TC-019764.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019743 | 3 | [TD-TC-019743.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |
| TC-019764 | 3 | [TD-TC-019764.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the DB bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-019743](#tc-019743), step 3, `TD-TC-019743.step3.totals.json` (selected fields, actual then expected):**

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

[TC-019468](#tc-019468), [TC-019491](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L24), [TC-019492](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L25), [TC-019493](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L26), [TC-019495](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L28), [TC-019496](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L29), [TC-019497](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L30), [TC-019498](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L31), [TC-019511](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L43), [TC-019535](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L67), [TC-019536](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L68), [TC-019537](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L69), [TC-019539](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L71), [TC-019540](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L72), [TC-019541](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L73), [TC-019542](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L74), [TC-019571](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L98), [TC-019572](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L99), [TC-019573](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L100), [TC-019575](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L102), [TC-019576](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L103), [TC-019577](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L104), [TC-019578](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L105), [TC-019606](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L126), [TC-019607](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L127), [TC-019608](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L128), [TC-019610](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L130), [TC-019611](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L131), [TC-019612](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L132), [TC-019613](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L133), [TC-019641](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L154), [TC-019642](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L155), [TC-019643](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L156), [TC-019645](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L158), [TC-019646](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L159), [TC-019647](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L160), [TC-019648](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L161), [TC-019676](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L182), [TC-019677](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L183), [TC-019678](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L184), [TC-019680](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L186), [TC-019681](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L187), [TC-019682](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L188), [TC-019683](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L189), [TC-019712](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L211), [TC-019713](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L212), [TC-019714](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L213), [TC-019716](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L215), [TC-019717](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L216), [TC-019718](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L217), [TC-019719](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L218), [TC-019726](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L222), [TC-019733](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L229), [TC-019735](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L231), [TC-019736](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L232), [TC-019741](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L237), [TC-019742](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L238), [TC-019754](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L249), [TC-019756](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L251), [TC-019757](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L252), [TC-019762](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L257), [TC-019763](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L258), [TC-019774](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L268), [TC-019776](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L270), [TC-019777](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L271), [TC-019780](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L274), [TC-019781](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L275), [TC-019791](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L284), [TC-019793](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L286), [TC-019794](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L287), [TC-019797](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L290), [TC-019798](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L291), [TC-019808](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L300), [TC-019810](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L302), [TC-019811](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L303), [TC-019814](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L306), [TC-019815](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L307), [TC-019825](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L316), [TC-019827](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L318), [TC-019828](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L319), [TC-019831](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L322), [TC-019832](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L323), [TC-019837](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L327), [TC-019838](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L328), [TC-019839](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L329), [TC-019840](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L330), [TC-019841](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L331), [TC-019842](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L332), [TC-019843](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L333), [TC-019844](#tc-019844), [TC-019845](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L335), [TC-019848](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L337), [TC-019849](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L338), [TC-019850](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L339), [TC-019851](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L340), [TC-019852](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L341), [TC-019853](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L342), [TC-019854](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L343), [TC-019855](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L344), [TC-019857](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L345), [TC-019858](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L346), [TC-019859](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L347), [TC-019860](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L348), [TC-019861](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L349), [TC-019862](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L350), [TC-019863](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L351), [TC-019865](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L352), [TC-019866](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L353), [TC-019867](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L354), [TC-019868](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L355), [TC-019869](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L356), [TC-019870](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L357), [TC-019871](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L358), [TC-019873](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L359), [TC-019874](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L360), [TC-019875](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L361), [TC-019876](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L362), [TC-019877](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L363), [TC-019878](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L364), [TC-019879](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L365), [TC-019881](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L366), [TC-019882](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L367), [TC-019883](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L368), [TC-019884](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L369), [TC-019885](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L370), [TC-019886](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L371), [TC-019887](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L372), [TC-019889](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L373), [TC-019890](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L374), [TC-019891](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L375), [TC-019894](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L377), [TC-019895](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L378), [TC-019896](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L379), [TC-019898](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L380), [TC-019899](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L381), [TC-019901](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L382), [TC-019902](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L383), [TC-019904](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L384), [TC-019905](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L385), [TC-019907](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L386), [TC-019908](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L387), [TC-019923](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L401), [TC-019926](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L404), [TC-019929](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L407), [TC-019931](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L409), [TC-019933](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L411), [TC-019935](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L413), [TC-019948](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L420), [TC-019949](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L421), [TC-019950](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L422), [TC-019951](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L423), [TC-019952](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L424), [TC-019953](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L425)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019468](#tc-019468) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-019468.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json), [TD-TC-019468.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json) |
| [TC-019844](#tc-019844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019844.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json), [TD-TC-019844.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019468 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-019844 | - | test case record [test_cases.jsonl line 334](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

[TC-019844](#tc-019844), [TC-019854](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L343), [TC-019863](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L351), [TC-019871](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L358), [TC-019879](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L365), [TC-019887](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L372)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019844](#tc-019844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334)) | `requires_review` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019844.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json), [TD-TC-019844.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019844 | 2 | [TD-TC-019844.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-019844](#tc-019844), step 2, `TD-TC-019844.step2.totals.json` (selected fields, actual then expected):**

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

[TC-019470](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L3), [TC-019477](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L10), [TC-019478](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L11), [TC-019489](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L22), [TC-019513](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L45), [TC-019520](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L52), [TC-019521](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L53), [TC-019532](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L64), [TC-019550](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L81), [TC-019558](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L87), [TC-019569](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L96), [TC-019585](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L109), [TC-019593](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L115), [TC-019604](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L124), [TC-019620](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L137), [TC-019628](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L143), [TC-019639](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L152), [TC-019655](#tc-019655), [TC-019663](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L171), [TC-019674](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L180), [TC-019691](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L194), [TC-019699](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L200), [TC-019710](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L209), [TC-019960](#tc-019960), [TC-019961](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L433), [TC-019962](#tc-019962), [TC-019963](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L435), [TC-019964](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L436), [TC-019965](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L437), [TC-019966](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L438), [TC-019968](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L440), [TC-019969](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L441), [TC-019970](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L442), [TC-019971](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L443), [TC-019972](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L444), [TC-019973](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L445), [TC-019974](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L446)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019960](#tc-019960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-019960.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json) |
| [TC-019962](#tc-019962) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined | Required field Account Number omitted | [TD-TC-019962.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json) |
| [TC-019655](#tc-019655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L165)) | `needs_client_input` | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-019655.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019960 | - | test case record [test_cases.jsonl line 432](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432) → `spec_basis[6]` | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | The quote cited for p.409 is not word-for-word in ATL105 |
| TC-019962 | - | test case record [test_cases.jsonl line 434](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |
| TC-019655 | - | test case record [test_cases.jsonl line 165](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L165) → `spec_basis[9]` | `spec_basis[9]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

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
| Information | Join Account Number and expiry with '=' in the wire message | [TC-019484](#tc-019484), [TC-019669](#tc-019669), [TC-019743](#tc-019743), [TC-019764](#tc-019764), [TC-019510](#tc-019510), [TC-019468](#tc-019468) | `5533736886657661 / 2905` | [TD-TC-019484.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L14), [TD-TC-019484.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533736886657661=2905. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-019484](#tc-019484), [TC-019669](#tc-019669) | `000002` | [TD-TC-019484.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `194841`). |
| Intended violation of a negative test (correct) | Sequence Number is empty | [TC-019960](#tc-019960), [TC-019510](#tc-019510) | `(empty)` | [TD-TC-019960.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-019967](#tc-019967) | `(absent)` | TD-TC-019967.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-019484"></a>

### TC-019484 (BR19_TS1_TC19) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-019484.md](Result_MD_Folder/TC-019484.md) · **Step-by-step guide:** [TC-019484-Manual-Validation.md](Manual%20Validation/TC-019484-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-019484.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-019484.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-019484.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=B606A16E4B9EFDE4, 9F36=1F60, 9F37=BE5AC96F, 95=8000008000` | [TD-TC-019484.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019484.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L9), [TD-TC-019484.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533736886657661` | [TD-TC-019484.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29052014654012213910` | [TD-TC-019484.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `C94A8E224636747F13908976772CCE3976F5` | [TD-TC-019484.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533736886657661` | [TD-TC-019484.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2905` | [TD-TC-019484.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-019484.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `194841`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533736886657661 / 2905` | [TD-TC-019484.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L14), [TD-TC-019484.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533736886657661=2905. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-019484.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5533736886657661",
      "CardDiscretionaryBlockData": "29052014654012213910",
      "EncryptedPINBlockData": "C94A8E224636747F13908976772CCE3976F5",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194841",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B606A16E4B9EFDE49F2701809F3303E0F0C89F34035E03029F3501229F36021F609F3704BE5AC96F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-019484.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533736886657661",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29052014654012213910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "C94A8E224636747F13908976772CCE3976F5",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194841",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B606A16E4B9EFDE49F2701809F3303E0F0C89F34035E03029F3501229F36021F609F3704BE5AC96F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-019484.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5533736886657661",
      "CardDiscretionaryBlockData": "2905",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "27IBDR",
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

<details open><summary>Test data - expected, step 2: TD-TC-019484.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533736886657661",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2905",  // INFO: the wire message sends AccountNumber '=' this value: 5533736886657661=2905; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('194841') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "27IBDR",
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

<a id="tc-019669"></a>

### TC-019669 (BR19_TS6_TC15) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 175](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L175) · **Every field against ATL105:** [Result_MD_Folder/TC-019669.md](Result_MD_Folder/TC-019669.md) · **Step-by-step guide:** [TC-019669-Manual-Validation.md](Manual%20Validation/TC-019669-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-019669.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-019669.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-019669.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-019669.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019669.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L9), [TD-TC-019669.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560861284583305` | [TD-TC-019669.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0927` | [TD-TC-019669.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `6056CE3198B8FB9D660A0060AD8E1FA9D934` | [TD-TC-019669.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560861284583305` | [TD-TC-019669.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2709` | [TD-TC-019669.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0927` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-019669.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `196691`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560861284583305 / 2709` | [TD-TC-019669.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L14), [TD-TC-019669.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560861284583305=2709. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-019669.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560861284583305",
      "CardDiscretionaryBlockData": "0927",
      "EncryptedPINBlockData": "6056CE3198B8FB9D660A0060AD8E1FA9D934",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "196691",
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

<details open><summary>Test data - expected, step 1: TD-TC-019669.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560861284583305",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0927",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "6056CE3198B8FB9D660A0060AD8E1FA9D934",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "196691",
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

<details><summary>Test data - actual, step 2: TD-TC-019669.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560861284583305",
      "CardDiscretionaryBlockData": "2709",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "AC67RV",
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

<details open><summary>Test data - expected, step 2: TD-TC-019669.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560861284583305",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2709",  // INFO: the wire message sends AccountNumber '=' this value: 5560861284583305=2709; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('196691') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "AC67RV",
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

<a id="tc-019960"></a>

### TC-019960 (BR19_TS6_TC1) - Required field Sequence Number omitted

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 432](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432) · **Every field against ATL105:** [Result_MD_Folder/TC-019960.md](Result_MD_Folder/TC-019960.md) · **Step-by-step guide:** [TC-019960-Manual-Validation.md](Manual%20Validation/TC-019960-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-019960.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-019960.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-019960.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.409 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | test case record [test_cases.jsonl line 432](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432) → `spec_basis[6]` | Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019960.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567639976749159` | [TD-TC-019960.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1230` | [TD-TC-019960.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `055A215A8687961B233866418F66DC193BBF` | [TD-TC-019960.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1230` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Sequence Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-019960.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |

<details><summary>Test data - actual, step 1: TD-TC-019960.json (click to expand)</summary>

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
      "AccountNumber": "5567639976749159",
      "CardDiscretionaryBlockData": "1230",
      "EncryptedPINBlockData": "055A215A8687961B233866418F66DC193BBF",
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

<details open><summary>Test data - expected, step 1: TD-TC-019960.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567639976749159",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1230",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "055A215A8687961B233866418F66DC193BBF",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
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

<a id="tc-019962"></a>

### TC-019962 (BR19_TS6_TC2) - Required field Account Number omitted

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 434](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434) · **Every field against ATL105:** [Result_MD_Folder/TC-019962.md](Result_MD_Folder/TC-019962.md) · **Step-by-step guide:** [TC-019962-Manual-Validation.md](Manual%20Validation/TC-019962-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-019962.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | The card data is empty (Account Number and Card Discretionary Block Data) | Test data defect | `(empty)` | [TD-TC-019962.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L14), [TD-TC-019962.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L15) → `Standard Message Data Segment → AccountNumber, CardDiscretionaryBlockData` | Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-019962.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-019962.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 434](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019962.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `6F34D067CBD1E40783B208D54E0B632241DD` | [TD-TC-019962.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-019962.json (click to expand)</summary>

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
      "EncryptedPINBlockData": "6F34D067CBD1E40783B208D54E0B632241DD",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "199621",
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

<details open><summary>Test data - expected, step 1: TD-TC-019962.json (changed lines end with //)</summary>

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
      "EncryptedPINBlockData": "6F34D067CBD1E40783B208D54E0B632241DD",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "199621",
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

<a id="tc-019743"></a>

### TC-019743 (BR19_TS8_TC19) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 239](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239) · **Every field against ATL105:** [Result_MD_Folder/TC-019743.md](Result_MD_Folder/TC-019743.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-019743.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-019743.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-019743.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-019743.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-019743.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=4FD67201BD5C516D, 9F36=B4CD, 9F37=81B5F40E, 95=8000008000` | [TD-TC-019743.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `JUI3GI1G, 5R4KCTB3, MSTLSHAT` | [TD-TC-019743.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019743.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L9), [TD-TC-019743.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565398738566342` | [TD-TC-019743.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31112017047422154710` | [TD-TC-019743.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `C39E803B067CAD91535384CE45689114E4C0` | [TD-TC-019743.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565398738566342` | [TD-TC-019743.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3111` | [TD-TC-019743.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-019743.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-019743.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565398738566342 / 3111` | [TD-TC-019743.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json#L14), [TD-TC-019743.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565398738566342=3111. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-019743.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5565398738566342",
      "CardDiscretionaryBlockData": "31112017047422154710",
      "EncryptedPINBlockData": "C39E803B067CAD91535384CE45689114E4C0",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "197431",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084FD67201BD5C516D9F2701809F3303E0F0C89F34035E03029F3501229F3602B4CD9F370481B5F40E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-019743.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5565398738566342",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31112017047422154710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "C39E803B067CAD91535384CE45689114E4C0",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "197431",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084FD67201BD5C516D9F2701809F3303E0F0C89F34035E03029F3501229F3602B4CD9F370481B5F40E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-019743.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5565398738566342",
      "CardDiscretionaryBlockData": "3111",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "197431",
      "ApprovalNumber": "CBUWWI",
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

<details open><summary>Test data - expected, step 2: TD-TC-019743.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5565398738566342",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3111",  // INFO: the wire message sends AccountNumber '=' this value: 5565398738566342=3111; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "197431",
      "ApprovalNumber": "CBUWWI",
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

<details><summary>Test data - actual, step 3: TD-TC-019743.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "JUI3GI1G",
      "SoftwareVersion": "5R4KCTB3",
      "FirmwareVersion": "MSTLSHAT",
      "SequenceNumber": "197432",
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

<details open><summary>Test data - expected, step 3: TD-TC-019743.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "JUI3GI1G",
      "SoftwareVersion": "5R4KCTB3",
      "FirmwareVersion": "MSTLSHAT",
      "SequenceNumber": "197432",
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

<a id="tc-019764"></a>

### TC-019764 (BR19_TS9_TC16) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 259](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259) · **Every field against ATL105:** [Result_MD_Folder/TC-019764.md](Result_MD_Folder/TC-019764.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-019764.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-019764.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-019764.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-019764.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-019764.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=EF0C9E1C9BDF4BFD, 9F36=4950, 9F37=0F8F10BF, 95=8000008000` | [TD-TC-019764.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-019764.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `06QXFIOD, F74C0FZ6, IAYFX0ER` | [TD-TC-019764.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019764.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L9), [TD-TC-019764.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569698653829526` | [TD-TC-019764.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29062016296815058910` | [TD-TC-019764.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `EA82C15C136D88C9720F552B0B81BE823E1C` | [TD-TC-019764.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569698653829526` | [TD-TC-019764.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2906` | [TD-TC-019764.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-019764.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-019764.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569698653829526 / 2906` | [TD-TC-019764.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json#L14), [TD-TC-019764.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569698653829526=2906. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-019764.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5569698653829526",
      "CardDiscretionaryBlockData": "29062016296815058910",
      "EncryptedPINBlockData": "EA82C15C136D88C9720F552B0B81BE823E1C",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "197641",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EF0C9E1C9BDF4BFD9F2701809F3303E0F0C89F34035E03029F3501229F360249509F37040F8F10BF9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-019764.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569698653829526",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29062016296815058910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "EA82C15C136D88C9720F552B0B81BE823E1C",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "197641",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EF0C9E1C9BDF4BFD9F2701809F3303E0F0C89F34035E03029F3501229F360249509F37040F8F10BF9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-019764.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5569698653829526",
      "CardDiscretionaryBlockData": "2906",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "197641",
      "ApprovalNumber": "4DPXNA",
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

<details open><summary>Test data - expected, step 2: TD-TC-019764.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569698653829526",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2906",  // INFO: the wire message sends AccountNumber '=' this value: 5569698653829526=2906; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "197641",
      "ApprovalNumber": "4DPXNA",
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

<details><summary>Test data - actual, step 3: TD-TC-019764.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "06QXFIOD",
      "SoftwareVersion": "F74C0FZ6",
      "FirmwareVersion": "IAYFX0ER",
      "SequenceNumber": "197642",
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

<details open><summary>Test data - expected, step 3: TD-TC-019764.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "06QXFIOD",
      "SoftwareVersion": "F74C0FZ6",
      "FirmwareVersion": "IAYFX0ER",
      "SequenceNumber": "197642",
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

<a id="tc-019510"></a>

### TC-019510 (BR19_TS1_TC44) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel Debit card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C011` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 42](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L42) · **Every field against ATL105:** [Result_MD_Folder/TC-019510.md](Result_MD_Folder/TC-019510.md) · **Step-by-step guide:** [TC-019510-Manual-Validation.md](Manual%20Validation/TC-019510-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C011` | [TD-TC-019510.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel Debit card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 42](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L42) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019510.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560847638704374` | [TD-TC-019510.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2804` | [TD-TC-019510.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-019510.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560847638704374 / 2804` | [TD-TC-019510.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json#L14), [TD-TC-019510.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560847638704374=2804. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-019510.json (click to expand)</summary>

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
      "AccountNumber": "5560847638704374",
      "CardDiscretionaryBlockData": "2804",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "195101",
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

<details open><summary>Test data - expected, step 1: TD-TC-019510.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560847638704374",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2804",  // INFO: the wire message sends AccountNumber '=' this value: 5560847638704374=2804; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "195101",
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

<a id="tc-019468"></a>

### TC-019468 (BR19_TS1_TC3) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-019468.md](Result_MD_Folder/TC-019468.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-019468.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-019468.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-019468.step1.purchase.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=19EB3765762D0A0B, 9F36=3D8B, 9F37=946882C7, 95=8000008000` | [TD-TC-019468.step1.purchase.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L59) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019468.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L9), [TD-TC-019468.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532656899829696` | [TD-TC-019468.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29032017147631320810` | [TD-TC-019468.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `4FC4978D65589706A529967D95A412BF5EF1` | [TD-TC-019468.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532656899829696` | [TD-TC-019468.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2903` | [TD-TC-019468.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532656899829696 / 2903` | [TD-TC-019468.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json#L14), [TD-TC-019468.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532656899829696=2903. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-019468.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5532656899829696",
      "CardDiscretionaryBlockData": "29032017147631320810",
      "EncryptedPINBlockData": "4FC4978D65589706A529967D95A412BF5EF1",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194681",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260819EB3765762D0A0B9F2701809F3303E0F0C89F34035E03029F3501229F36023D8B9F3704946882C79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-019468.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532656899829696",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29032017147631320810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "4FC4978D65589706A529967D95A412BF5EF1",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194681",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260819EB3765762D0A0B9F2701809F3303E0F0C89F34035E03029F3501229F36023D8B9F3704946882C79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-019468.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5532656899829696",
      "CardDiscretionaryBlockData": "2903",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194681",
      "ApprovalNumber": "87ODY2",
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

<details open><summary>Test data - expected, step 2: TD-TC-019468.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532656899829696",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2903",  // INFO: the wire message sends AccountNumber '=' this value: 5532656899829696=2903; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194681",
      "ApprovalNumber": "87ODY2",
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

<a id="tc-019499"></a>

### TC-019499 (BR19_TS1_TC34) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 32](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L32) · **Every field against ATL105:** [Result_MD_Folder/TC-019499.md](Result_MD_Folder/TC-019499.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-019499.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-019499.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-019499.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=06CB4682660433BE, 9F36=A9CF, 9F37=43E17262, 95=8000008000` | [TD-TC-019499.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `T8LVT8SB, AIK0E60T, 4B16CHZE` | [TD-TC-019499.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019499.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568291583127160` | [TD-TC-019499.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28062017337422021010` | [TD-TC-019499.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `675BFA0D0AB57BD9882B1298FA4069526F8E` | [TD-TC-019499.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-019499.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5568291583127160",
      "CardDiscretionaryBlockData": "28062017337422021010",
      "EncryptedPINBlockData": "675BFA0D0AB57BD9882B1298FA4069526F8E",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194991",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260806CB4682660433BE9F2701809F3303E0F0C89F34035E03029F3501229F3602A9CF9F370443E172629F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-019499.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5568291583127160",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28062017337422021010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "675BFA0D0AB57BD9882B1298FA4069526F8E",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194991",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260806CB4682660433BE9F2701809F3303E0F0C89F34035E03029F3501229F3602A9CF9F370443E172629F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-019499.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "T8LVT8SB",
      "SoftwareVersion": "AIK0E60T",
      "FirmwareVersion": "4B16CHZE",
      "SequenceNumber": "194992",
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

<details open><summary>Test data - expected, step 2: TD-TC-019499.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "T8LVT8SB",
      "SoftwareVersion": "AIK0E60T",
      "FirmwareVersion": "4B16CHZE",
      "SequenceNumber": "194992",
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

<a id="tc-019655"></a>

### TC-019655 (BR19_TS6_TC5) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 165](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L165) · **Every field against ATL105:** [Result_MD_Folder/TC-019655.md](Result_MD_Folder/TC-019655.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-019655.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-019655.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[9]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 165](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L165) → `spec_basis[9]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019655.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568959140745308` | [TD-TC-019655.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1027` | [TD-TC-019655.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `6F34D067CBD1E40783B208D54E0B632241DD` | [TD-TC-019655.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1027` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-019655.json (click to expand)</summary>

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
      "AccountNumber": "5568959140745308",
      "CardDiscretionaryBlockData": "1027",
      "EncryptedPINBlockData": "6F34D067CBD1E40783B208D54E0B632241DD",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "196551",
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

<details open><summary>Test data - expected, step 1: TD-TC-019655.json (changed lines end with //)</summary>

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
      "AccountNumber": "5568959140745308",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1027",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "6F34D067CBD1E40783B208D54E0B632241DD",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "196551",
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

<a id="tc-019967"></a>

### TC-019967 (BR19_TS2_TC1) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 439](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L439) · **Every field against ATL105:** [Result_MD_Folder/TC-019967.md](Result_MD_Folder/TC-019967.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-019967.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019967.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-019967.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-019967.json (click to expand)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601059C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081EF62AF1DC8BEAAD9F2701809F3303E0F0C89F34035E03029F3501229F36025B759F370410F011229F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-019967.json (changed lines end with //)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601059C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081EF62AF1DC8BEAAD9F2701809F3303E0F0C89F34035E03029F3501229F36025B759F370410F011229F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-019844"></a>

### TC-019844 (BR19_TS14_TC9) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7011` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 334](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334) · **Every field against ATL105:** [Result_MD_Folder/TC-019844.md](Result_MD_Folder/TC-019844.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7011` | [TD-TC-019844.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-019844.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 334](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-019844.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=5399552E44E4779C, 9F36=041E, 9F37=36D76BDA, 95=8000008000` | [TD-TC-019844.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `S3DA6YFF, E23I1UCR, J4JQSN40` | [TD-TC-019844.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019844.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569315140669023` | [TD-TC-019844.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30112011881060795810` | [TD-TC-019844.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `A9A02E22E4FB21CDFA61B289BE5F6E5F279A` | [TD-TC-019844.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-019844.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-019844.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5569315140669023",
      "CardDiscretionaryBlockData": "30112011881060795810",
      "EncryptedPINBlockData": "A9A02E22E4FB21CDFA61B289BE5F6E5F279A",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "198441",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601279C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085399552E44E4779C9F2701809F3303E0F0C89F34035E03029F3501229F3602041E9F370436D76BDA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-019844.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569315140669023",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30112011881060795810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "A9A02E22E4FB21CDFA61B289BE5F6E5F279A",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "198441",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601279C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085399552E44E4779C9F2701809F3303E0F0C89F34035E03029F3501229F3602041E9F370436D76BDA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-019844.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "S3DA6YFF",
      "SoftwareVersion": "E23I1UCR",
      "FirmwareVersion": "J4JQSN40",
      "SequenceNumber": "198442",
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

<details open><summary>Test data - expected, step 2: TD-TC-019844.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "S3DA6YFF",
      "SoftwareVersion": "E23I1UCR",
      "FirmwareVersion": "J4JQSN40",
      "SequenceNumber": "198442",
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

1. **Other negative tests that break a second rule besides the one under test** - open [TC-019484](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-019484.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0011`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
2. **Totals Request does not match the transactions of the flow** - open [TC-019743](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239) and read the test name and objective, then open [TD-TC-019743.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
3. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-019510](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L42) and read the test name and objective, then open test case record [test_cases.jsonl line 42](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L42) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel Debit card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-019484](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-019484.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L9), [TD-TC-019484.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-019743](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239) and read the test name and objective, then open [TD-TC-019743.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3011`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-019967](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L439) and read the test name and objective, then open [TD-TC-019967.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019967.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **EMV chip data is generated, not captured from a card or simulator** - open [TC-019484](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-019484.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-019484](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-019484.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5533736886657661`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-019669](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L175) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0927`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
10. **Other points to confirm** - open [TC-019743](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239) and read the test name and objective, then open TD-TC-019743.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
11. **Totals Request device versions are generated placeholders** - open [TC-019743](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239) and read the test name and objective, then open [TD-TC-019743.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5) → `Totals Data Segment`: actual `JUI3GI1G, 5R4KCTB3, MSTLSHAT`; expected: Use the versions of the certified device that runs the test.
12. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-019743](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239) and read the test name and objective, then open [TD-TC-019743.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5) → `Totals Data Segment`: actual `DB  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
13. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-019468](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
14. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-019844](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334) and read the test name and objective, then open [TD-TC-019844.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
15. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-019960](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432) and read the test name and objective, then open test case record [test_cases.jsonl line 432](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432) → `spec_basis[6]`: actual `spec_basis[6]` = `p.409: "Sequence Number: N max 6"`; expected: Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.".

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
| I-01 | Terminal Identifier is a generated placeholder | 443 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 318 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 35 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 170 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 153 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 445 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 50 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 35 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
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

Segments sent by the run's requests: 100 (715), 105 (50), 111 (716), 130 (171). Appendix I tables sent in Segment 111: 003 (9), 004 (1), 005 (716), 006 (7), 007 (6), 009 (7), 012 (7), 014 (7), 018 (7), 028 (4), 029 (4), 030 (217), 031 (716), 032 (49), 040 (6), 041 (7), 042 (7), 049 (48), 055 (7), 060 (7), 082 (7).

4 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049

Also new or updated, but about other card brands or networks only (not checked for a Accel Debit run): CODE-RULE-063, ELEM-B-RULE-140, VARINFO-RULE-195, VARINFO-RULE-197, ADDINFO-RULE-046, ADDINFO-RULE-051, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `accel_debit:main:20261130-171114-58f1ce` - 20 result(s) recorded by the AI / SME review between 2026-11-30T18:09 and 2026-11-30T18:23: NEEDS_SME 8 · REJECTED 7 · CONFIRMED 4 · COMPLIANT 1. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `827357a1` | **NEEDS_SME** | TC-019490 | NONE | Segment 111 -> Table 082 | `0925; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A1: Opened TD-TC-019490.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 2 | `b253c31f` | **COMPLIANT** | TC-019511 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A2: Opened TD-TC-019511.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 3 | `1e6755c6` | **NEEDS_SME** | TC-019655 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A3: Opened TD-TC-019655.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 4 | `92666759` | **NEEDS_SME** | TC-019655 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A4: Opened TD-TC-019655.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 5 | `01a7bd71` | **REJECTED** | TC-019484 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C1: Opened TD-TC-019484.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Accel Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for  | copilot |
| 6 | `1e9d0355` | **CONFIRMED** | TC-019743 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `DB count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 7 | `a937dbc8` | **REJECTED** | TC-019510 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel Debit card (transaction not supported) -> decline` | Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction | - | high | Worklist main C3: Opened TD-TC-019510.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Accel Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 8 | `d473d2e3` | **REJECTED** | TC-019468 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-019468.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Accel Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for  | copilot |
| 9 | `773c395d` | **REJECTED** | TC-019967 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C5: Opened TD-TC-019967.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 10 | `6d432467` | **NEEDS_SME** | TC-019468 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-019468.step1.purchase. | copilot |
| 11 | `2ec253ff` | **NEEDS_SME** | TC-019655 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `1027` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C7: Opened TD-TC-019655.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 12 | `f2e3e41c` | **NEEDS_SME** | TC-019743 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C8: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-019743.step1.auth-only.json, TD-TC-019743.step2.completi | copilot |
| 13 | `598aaa2e` | **NEEDS_SME** | TC-019743 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `DB  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C9: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-019743.step1.aut | copilot |
| 14 | `dd0daa73` | **NEEDS_SME** | TC-019844 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C10: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-019844.step1.return.json, TD-TC-019844.step2.totals.json. | copilot |
| 15 | `c31b3a72` | **CONFIRMED** | TC-019468 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5532656899829696` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-019468.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 16 | `58b60ff6` | **CONFIRMED** | TC-019484 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5533736886657661` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-019484.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 17 | `cc1c3bf0` | **REJECTED** | TC-019669 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Accel Debit card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-019669.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 18 | `16016e57` | **CONFIRMED** | TC-019960 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-019960.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number omitted') targets another rule, so t | copilot |
| 19 | `fdf516e3` | **REJECTED** | TC-019499 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'DB'` | 'DB' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P7 (FIELD_105_13, not in the worklist): opened TD-TC-019499.step1.purchase.json, TD-TC-019499.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC buck | copilot |
| 20 | `48f55800` | **REJECTED** | TC-019655 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Accel Debit card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-019655.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |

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

The run's `MANIFEST.json` lists 1,604 files with their SHA-256; 1,604 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl) | `2aa14c437ea970e1…` | yes |
| [test_data/TD-TC-019484.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step1.purchase.json) | `99936e078172b3df…` | yes |
| [test_data/TD-TC-019484.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019484.step2.reversal.json) | `eb78f9991db6f594…` | yes |
| [test_data/TD-TC-019669.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step1.purchase.json) | `6e5631959cfb4327…` | yes |
| [test_data/TD-TC-019669.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019669.step2.reversal.json) | `cc6b75027ab824c1…` | yes |
| [test_data/TD-TC-019960.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json) | `8cfc6dc78f107f3d…` | yes |
| [test_data/TD-TC-019962.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json) | `93d7721cfff07f46…` | yes |
| [test_data/TD-TC-019743.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json) | `7ba15f8bd25f661d…` | yes |
| [test_data/TD-TC-019743.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json) | `53e262d352e9456b…` | yes |
| [test_data/TD-TC-019743.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json) | `5f49517c20b91215…` | yes |
| [test_data/TD-TC-019764.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step1.auth-only.json) | `03470aa375cd7739…` | yes |
| [test_data/TD-TC-019764.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step2.completion.json) | `ab752322077ed57e…` | yes |
| [test_data/TD-TC-019764.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019764.step3.totals.json) | `a24617346fca276d…` | yes |
| [test_data/TD-TC-019510.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019510.json) | `689da854dc9d017c…` | yes |
| [test_data/TD-TC-019468.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step1.purchase.json) | `9ad4a4013464d4f7…` | yes |
| [test_data/TD-TC-019468.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019468.step2.reversal.json) | `619a4bb049e760e1…` | yes |
| [test_data/TD-TC-019499.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step1.purchase.json) | `6e31526d38577f19…` | yes |
| [test_data/TD-TC-019499.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019499.step2.totals.json) | `fced344694715dc5…` | yes |
| [test_data/TD-TC-019655.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019655.json) | `e5c5ffce92ce2122…` | yes |
| [test_data/TD-TC-019967.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019967.json) | `eabc25ff161b32a9…` | yes |
| [test_data/TD-TC-019844.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step1.return.json) | `673bcff7cede96ed…` | yes |
| [test_data/TD-TC-019844.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019844.step2.totals.json) | `dd2868c083aaa590…` | yes |

The other 745 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-019484.md](Result_MD_Folder/TC-019484.md) | BR19_TS1_TC19: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019669.md](Result_MD_Folder/TC-019669.md) | BR19_TS6_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019960.md](Result_MD_Folder/TC-019960.md) | BR19_TS6_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019962.md](Result_MD_Folder/TC-019962.md) | BR19_TS6_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019743.md](Result_MD_Folder/TC-019743.md) | BR19_TS8_TC19: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019764.md](Result_MD_Folder/TC-019764.md) | BR19_TS9_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019510.md](Result_MD_Folder/TC-019510.md) | BR19_TS1_TC44: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019468.md](Result_MD_Folder/TC-019468.md) | BR19_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019499.md](Result_MD_Folder/TC-019499.md) | BR19_TS1_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019655.md](Result_MD_Folder/TC-019655.md) | BR19_TS6_TC5: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019967.md](Result_MD_Folder/TC-019967.md) | BR19_TS2_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019844.md](Result_MD_Folder/TC-019844.md) | BR19_TS14_TC9: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-019484-Manual-Validation.md](Manual%20Validation/TC-019484-Manual-Validation.md) | BR19_TS1_TC19: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-019669-Manual-Validation.md](Manual%20Validation/TC-019669-Manual-Validation.md) | BR19_TS6_TC15: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-019960-Manual-Validation.md](Manual%20Validation/TC-019960-Manual-Validation.md) | BR19_TS6_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-019962-Manual-Validation.md](Manual%20Validation/TC-019962-Manual-Validation.md) | BR19_TS6_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-019510-Manual-Validation.md](Manual%20Validation/TC-019510-Manual-Validation.md) | BR19_TS1_TC44: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\accel_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\accel_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 446 test cases of the run; this sheet covers the test cases above.

