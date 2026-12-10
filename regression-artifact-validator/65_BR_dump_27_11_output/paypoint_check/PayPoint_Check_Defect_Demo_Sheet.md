# PayPoint Check run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [PayPoint_Check_Defect_Sheet_Easy_Read.md](PayPoint_Check_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `paypoint_check` (main run, 177 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [paypoint_check](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-cd7593a75c` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-033188](#tc-033188), [TC-033190](#tc-033190), [TC-033320](#tc-033320), [TC-033119](#tc-033119), [TC-033133](#tc-033133), [TC-033189](#tc-033189), [TC-033256](#tc-033256), [TC-033332](#tc-033332) |
| AI result | FAIL 7 · REVIEW 1 |
| Readiness | 8 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (177 test cases, 185 test data files: FAIL 173 · BLOCKED 3 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `paypoint_check:main:20261130-173856-9c451f`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | no D-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | 2 test case(s) still have C-02 | **Still open** |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 27-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 27-11 (839 TCs) | this run (177 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 0 | **fixed** |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 9 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 164 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 2 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 5 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 35 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 176 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 57 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 8 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 176 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 1 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 15 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 0 | **fixed** |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 0 | **fixed** |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 0 | **fixed** |

New in this run: **C-02**. Gone: D-01, D-13, Q-02, S-02, S-05, S-06.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 359 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 335 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 24 |

## Defects in this sheet

**In the run** = test cases of the whole run (177) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 9 | 3 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d2) | 2 | 2 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [3. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d3) | 176 | 7 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [4. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d4) | 164 | 4 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [5. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d5) | 1 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [6. EMV chip data is generated, not captured from a card or simulator](#d6) | 57 | 2 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [7. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d7) | 176 | 7 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [8. Totals Request device versions are generated placeholders](#d8) | 8 | 1 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [9. Expected Response Code not stated for a step, or several codes accepted](#d9) | 5 | 1 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [10. Expiry format for stored credentials (entry mode 10) not stated](#d10) | 15 | 1 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [11. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d11) | 36 | 2 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (9 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 9 test cases of the run with this defect (click to expand)</summary>

[TC-033188](#tc-033188), [TC-033190](#tc-033190), [TC-033193](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L68), [TC-033320](#tc-033320), [TC-033322](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L169), [TC-033323](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L170), [TC-033324](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L171), [TC-033331](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L175), [TC-033333](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L177)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033188](#tc-033188) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L63)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) | Single rule broken: Void of a Merchandise Return sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined | [TD-TC-033188.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json) |
| [TC-033190](#tc-033190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined | [TD-TC-033190.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json) |
| [TC-033320](#tc-033320) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined | Check Data Segment (segment 110) omitted where p.244 requires it | [TD-TC-033320.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033188 | 1 | [TD-TC-033188.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L10) → `Standard Message Data Segment → PromptCode` | `U041` | Prompt Code is not valid |
| TC-033190 | 1 | [TD-TC-033190.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L10) → `Standard Message Data Segment → PromptCode` | `C041` | Prompt Code is not valid |
| TC-033320 | 1 | [TD-TC-033320.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json#L10) → `Standard Message Data Segment → PromptCode` | `0041` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '041' = see Appendix E.
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.

### Why this is a defect

- 'U041' has Card Type '041', not 020 (Credit).

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "U Void of a Merchandise Return Void of a merchandise return" ([ATL105 text line 29452](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29452))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))

**Test data excerpt - [TC-033188](#tc-033188), step 1, `TD-TC-033188.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '041' = see Appendix E.
```

<a id="d2"></a>

## Defect 2: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 2 shown (2 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11))

<details><summary>All 2 test cases of the run with this defect (click to expand)</summary>

[TC-033190](#tc-033190), [TC-033320](#tc-033320)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033190](#tc-033190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined | [TD-TC-033190.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json) |
| [TC-033320](#tc-033320) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined | Check Data Segment (segment 110) omitted where p.244 requires it | [TD-TC-033320.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033190 | - | test case record [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L65) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |
| TC-033320 | - | test case record [test_cases.jsonl line 168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168) → `test_objective` | `test_objective` = `Check Data Segment (segment 110) omitted where p.244 requires it`; expected Response Code `1`; `spec_basis[0]` = p.244: "Required for Number manually keyed check data." | The rule this negative test claims to break is not in ATL105 |

### Expected behavior

- Remove or rewrite the test around a rule ATL105 states.
- Remove the test or rewrite it around a rule ATL105 states.

### Why this is a defect

- ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.
- PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.

**BA explanation:** "A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else."

### Acceptance criteria

- Cite the ATL105 rule the test breaks, word for word on the cited page - or remove the test.
- A 'field sent where the spec forbids it' test names the rule that forbids the field; a 'segment omitted' test uses a scenario where ATL105 requires the segment.
- A regression check fails negative tests whose premise is contradicted by Section 11.1 / 12.x.

**Specification reference (ATL105, word for word):**

- Section 10.1.2 Supported Transaction Types, PDF p.83 (printed 10-4): "The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal" ([ATL105 text line 4095](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4095))
- Section 11.1 Financial Transactions (Data Section No. 3), PDF p.168 (printed 11-5): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." ([ATL105 text line 7950](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7950))

**Test data excerpt - [TC-033190](#tc-033190), step 1, `TD-TC-033190.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d3"></a>

## Defect 3: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 7 shown (176 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 176 test cases of the run with this defect (click to expand)</summary>

[TC-033119](#tc-033119), [TC-033120](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L2), [TC-033121](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L3), [TC-033122](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L4), [TC-033123](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L5), [TC-033124](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L6), [TC-033125](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L7), [TC-033126](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L8), [TC-033127](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L9), [TC-033128](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L10), [TC-033129](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L11), [TC-033130](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L12), [TC-033131](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L13), [TC-033132](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L14), [TC-033133](#tc-033133), [TC-033134](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L16), [TC-033135](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L17), [TC-033136](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L18), [TC-033137](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L19), [TC-033138](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L20), [TC-033139](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L21), [TC-033141](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L22), [TC-033142](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L23), [TC-033143](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L24), [TC-033144](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L25), [TC-033145](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L26), [TC-033146](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L27), [TC-033147](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L28), [TC-033148](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L29), [TC-033149](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L30), [TC-033150](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L31), [TC-033151](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L32), [TC-033152](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L33), [TC-033153](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L34), [TC-033154](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L35), [TC-033155](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L36), [TC-033156](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L37), [TC-033157](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L38), [TC-033158](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L39), [TC-033159](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L40), [TC-033160](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L41), [TC-033161](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L42), [TC-033163](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L43), [TC-033164](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L44), [TC-033166](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L45), [TC-033167](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L46), [TC-033168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L47), [TC-033169](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L48), [TC-033171](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L49), [TC-033172](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L50), [TC-033173](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L51), [TC-033174](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L52), [TC-033175](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L53), [TC-033177](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L54), [TC-033178](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L55), [TC-033179](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L56), [TC-033180](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L57), [TC-033181](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L58), [TC-033184](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L59), [TC-033185](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L60), [TC-033186](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L61), [TC-033187](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L62), [TC-033188](#tc-033188), [TC-033189](#tc-033189), [TC-033190](#tc-033190), [TC-033191](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L66), [TC-033192](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L67), [TC-033193](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L68), [TC-033194](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L69), [TC-033195](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L70), [TC-033197](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L71), [TC-033198](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L72), [TC-033199](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L73), [TC-033200](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L74), [TC-033202](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L75), [TC-033203](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L76), [TC-033204](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L77), [TC-033205](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L78), [TC-033206](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L79), [TC-033208](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L80), [TC-033209](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L81), [TC-033210](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L82), [TC-033211](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L83), [TC-033212](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L84), [TC-033215](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L85), [TC-033217](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L86), [TC-033218](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L87), [TC-033219](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L88), [TC-033220](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L89), [TC-033222](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L90), [TC-033223](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L91), [TC-033224](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L92), [TC-033225](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L93), [TC-033227](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L94), [TC-033229](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L95), [TC-033230](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L96), [TC-033231](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L97), [TC-033232](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L98), [TC-033233](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L99), [TC-033236](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L100), [TC-033238](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L101), [TC-033239](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L102), [TC-033240](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L103), [TC-033241](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L104), [TC-033243](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L105), [TC-033244](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L106), [TC-033245](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L107), [TC-033246](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L108), [TC-033247](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L109), [TC-033249](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L110), [TC-033250](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L111), [TC-033251](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L112), [TC-033252](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L113), [TC-033253](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L114), [TC-033256](#tc-033256), [TC-033258](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L116), [TC-033259](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L117), [TC-033260](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L118), [TC-033261](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L119), [TC-033263](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L120), [TC-033264](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L121), [TC-033265](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L122), [TC-033266](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L123), [TC-033267](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L124), [TC-033268](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L125), [TC-033269](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L126), [TC-033270](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L127), [TC-033271](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L128), [TC-033275](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L129), [TC-033276](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L130), [TC-033278](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L131), [TC-033279](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L132), [TC-033280](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L133), [TC-033281](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L134), [TC-033283](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L135), [TC-033284](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L136), [TC-033285](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L137), [TC-033286](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L138), [TC-033287](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L139), [TC-033289](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L140), [TC-033290](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L141), [TC-033291](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L142), [TC-033292](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L143), [TC-033293](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L144), [TC-033296](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L145), [TC-033297](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L146), [TC-033298](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L147), [TC-033299](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L148), [TC-033300](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L149), [TC-033301](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L150), [TC-033302](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L151), [TC-033303](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L152), [TC-033304](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L153), [TC-033305](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L154), [TC-033306](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L155), [TC-033307](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L156), [TC-033308](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L157), [TC-033309](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L158), [TC-033310](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L159), [TC-033311](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L160), [TC-033312](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L161), [TC-033313](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L162), [TC-033314](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L163), [TC-033315](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L164), [TC-033316](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L165), [TC-033317](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L166), [TC-033318](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L167), [TC-033320](#tc-033320), [TC-033322](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L169), [TC-033323](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L170), [TC-033324](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L171), [TC-033327](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L172), [TC-033328](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L173), [TC-033329](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L174), [TC-033331](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L175), [TC-033333](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L177)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033188](#tc-033188) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L63)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) | Single rule broken: Void of a Merchandise Return sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined | [TD-TC-033188.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json) |
| [TC-033190](#tc-033190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined | [TD-TC-033190.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json) |
| [TC-033320](#tc-033320) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined | Check Data Segment (segment 110) omitted where p.244 requires it | [TD-TC-033320.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json) |
| [TC-033119](#tc-033119) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-033119.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json) |
| [TC-033133](#tc-033133) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L15)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-033133.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json), [TD-TC-033133.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json) |
| [TC-033189](#tc-033189) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L64)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved | Happy path: Purchase Reversal as described on p.86 (support to confirm) | [TD-TC-033189.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json) |
| [TC-033256](#tc-033256) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L115)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-033256.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033188 | - | [TD-TC-033188.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033190 | - | [TD-TC-033190.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033320 | - | [TD-TC-033320.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033119 | - | [TD-TC-033119.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033133 | - | [TD-TC-033133.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033189 | - | [TD-TC-033189.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033256 | - | [TD-TC-033256.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-033188](#tc-033188), step 1, `TD-TC-033188.json` (selected fields, actual then expected):**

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

<a id="d4"></a>

## Defect 4: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 4 shown (164 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 164 test cases of the run with this defect (click to expand)</summary>

[TC-033119](#tc-033119), [TC-033120](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L2), [TC-033121](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L3), [TC-033122](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L4), [TC-033123](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L5), [TC-033124](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L6), [TC-033125](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L7), [TC-033126](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L8), [TC-033127](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L9), [TC-033128](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L10), [TC-033129](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L11), [TC-033130](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L12), [TC-033131](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L13), [TC-033132](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L14), [TC-033133](#tc-033133), [TC-033134](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L16), [TC-033135](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L17), [TC-033136](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L18), [TC-033137](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L19), [TC-033138](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L20), [TC-033139](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L21), [TC-033141](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L22), [TC-033142](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L23), [TC-033143](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L24), [TC-033144](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L25), [TC-033145](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L26), [TC-033146](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L27), [TC-033147](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L28), [TC-033148](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L29), [TC-033149](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L30), [TC-033150](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L31), [TC-033151](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L32), [TC-033152](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L33), [TC-033153](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L34), [TC-033154](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L35), [TC-033155](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L36), [TC-033156](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L37), [TC-033157](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L38), [TC-033158](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L39), [TC-033159](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L40), [TC-033160](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L41), [TC-033161](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L42), [TC-033163](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L43), [TC-033164](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L44), [TC-033166](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L45), [TC-033167](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L46), [TC-033168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L47), [TC-033169](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L48), [TC-033171](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L49), [TC-033172](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L50), [TC-033173](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L51), [TC-033174](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L52), [TC-033175](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L53), [TC-033177](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L54), [TC-033178](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L55), [TC-033179](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L56), [TC-033180](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L57), [TC-033181](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L58), [TC-033184](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L59), [TC-033185](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L60), [TC-033186](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L61), [TC-033187](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L62), [TC-033189](#tc-033189), [TC-033191](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L66), [TC-033192](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L67), [TC-033194](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L69), [TC-033195](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L70), [TC-033197](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L71), [TC-033198](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L72), [TC-033199](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L73), [TC-033200](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L74), [TC-033202](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L75), [TC-033203](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L76), [TC-033204](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L77), [TC-033205](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L78), [TC-033206](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L79), [TC-033208](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L80), [TC-033209](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L81), [TC-033210](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L82), [TC-033211](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L83), [TC-033212](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L84), [TC-033215](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L85), [TC-033217](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L86), [TC-033218](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L87), [TC-033219](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L88), [TC-033220](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L89), [TC-033222](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L90), [TC-033223](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L91), [TC-033224](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L92), [TC-033225](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L93), [TC-033227](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L94), [TC-033229](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L95), [TC-033230](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L96), [TC-033231](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L97), [TC-033232](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L98), [TC-033233](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L99), [TC-033236](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L100), [TC-033238](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L101), [TC-033239](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L102), [TC-033240](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L103), [TC-033241](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L104), [TC-033243](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L105), [TC-033244](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L106), [TC-033245](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L107), [TC-033246](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L108), [TC-033247](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L109), [TC-033249](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L110), [TC-033250](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L111), [TC-033251](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L112), [TC-033252](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L113), [TC-033253](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L114), [TC-033256](#tc-033256), [TC-033258](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L116), [TC-033259](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L117), [TC-033260](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L118), [TC-033261](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L119), [TC-033263](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L120), [TC-033264](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L121), [TC-033265](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L122), [TC-033266](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L123), [TC-033267](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L124), [TC-033268](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L125), [TC-033269](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L126), [TC-033270](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L127), [TC-033271](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L128), [TC-033275](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L129), [TC-033276](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L130), [TC-033278](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L131), [TC-033279](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L132), [TC-033280](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L133), [TC-033281](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L134), [TC-033283](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L135), [TC-033284](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L136), [TC-033285](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L137), [TC-033286](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L138), [TC-033287](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L139), [TC-033289](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L140), [TC-033290](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L141), [TC-033291](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L142), [TC-033292](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L143), [TC-033293](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L144), [TC-033296](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L145), [TC-033297](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L146), [TC-033298](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L147), [TC-033299](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L148), [TC-033300](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L149), [TC-033301](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L150), [TC-033302](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L151), [TC-033303](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L152), [TC-033304](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L153), [TC-033305](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L154), [TC-033306](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L155), [TC-033307](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L156), [TC-033308](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L157), [TC-033309](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L158), [TC-033310](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L159), [TC-033311](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L160), [TC-033312](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L161), [TC-033313](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L162), [TC-033314](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L163), [TC-033315](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L164), [TC-033316](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L165), [TC-033317](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L166), [TC-033318](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L167)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033119](#tc-033119) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-033119.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json) |
| [TC-033133](#tc-033133) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L15)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-033133.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json), [TD-TC-033133.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json) |
| [TC-033189](#tc-033189) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L64)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved | Happy path: Purchase Reversal as described on p.86 (support to confirm) | [TD-TC-033189.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json) |
| [TC-033256](#tc-033256) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L115)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-033256.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033119 | 1 | [TD-TC-033119.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L10) → `Standard Message Data Segment → PromptCode` | `0041` | Prompt Code is not valid |
| TC-033133 | 1 | [TD-TC-033133.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0041` | Prompt Code is not valid |
| TC-033133 | 2 | [TD-TC-033133.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `CK  ` | Card Label (Totals) is not valid |
| TC-033189 | 1 | [TD-TC-033189.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L10) → `Standard Message Data Segment → PromptCode` | `8041` | Prompt Code is not valid |
| TC-033189 | 1 | [TD-TC-033189.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `(empty)` | Approval Number is empty |
| TC-033256 | 1 | [TD-TC-033256.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json#L10) → `Standard Message Data Segment → PromptCode` | `0041` | Prompt Code is not valid |
| TC-033256 | 1 | [TD-TC-033256.json line 41](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json#L41) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '041' = see Appendix E.
- Populate Approval Number.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Why this is a defect

- '0041' has Card Type '041', not 020 (Credit).
- 'CK  ' is not the CC bucket of a MasterCard Credit card.
- The field is empty, but the Approval Number is required on a reversal.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Required on reversals for matching information to the original purchase." ([ATL105 text line 21569](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21569))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Fixed length of six alphanumeric characters; space-filled" ([ATL105 text line 21567](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21567))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))

**Test data excerpt - [TC-033119](#tc-033119), step 1, `TD-TC-033119.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
```

<a id="d5"></a>

## Defect 5: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (1 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-033332](#tc-033332)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033332](#tc-033332) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L176)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-033332.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033332.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033332 | 1 | [TD-TC-033332.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033332.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

<a id="d6"></a>

## Defect 6: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 2 shown (57 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 57 test cases of the run with this defect (click to expand)</summary>

[TC-033119](#tc-033119), [TC-033120](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L2), [TC-033121](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L3), [TC-033122](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L4), [TC-033123](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L5), [TC-033124](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L6), [TC-033125](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L7), [TC-033126](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L8), [TC-033127](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L9), [TC-033128](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L10), [TC-033129](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L11), [TC-033130](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L12), [TC-033131](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L13), [TC-033132](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L14), [TC-033133](#tc-033133), [TC-033134](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L16), [TC-033135](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L17), [TC-033136](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L18), [TC-033137](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L19), [TC-033138](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L20), [TC-033139](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L21), [TC-033141](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L22), [TC-033142](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L23), [TC-033143](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L24), [TC-033144](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L25), [TC-033145](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L26), [TC-033146](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L27), [TC-033147](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L28), [TC-033148](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L29), [TC-033149](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L30), [TC-033150](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L31), [TC-033151](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L32), [TC-033152](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L33), [TC-033153](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L34), [TC-033154](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L35), [TC-033155](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L36), [TC-033156](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L37), [TC-033157](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L38), [TC-033158](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L39), [TC-033159](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L40), [TC-033160](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L41), [TC-033161](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L42), [TC-033163](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L43), [TC-033296](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L145), [TC-033297](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L146), [TC-033303](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L152), [TC-033304](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L153), [TC-033305](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L154), [TC-033306](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L155), [TC-033312](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L161), [TC-033313](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L162), [TC-033322](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L169), [TC-033323](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L170), [TC-033324](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L171), [TC-033328](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L173), [TC-033329](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L174), [TC-033331](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L175)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033119](#tc-033119) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-033119.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json) |
| [TC-033133](#tc-033133) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L15)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-033133.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json), [TD-TC-033133.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033119 | - | [TD-TC-033119.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-033119 | - | [TD-TC-033119.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=2D6814AB47864380, 9F36=6DCC, 9F37=E426EC64, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-033133 | - | [TD-TC-033133.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-033133 | - | [TD-TC-033133.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=703A56892CFE6B5F, 9F36=9AE8, 9F37=2A3005A4, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

### Expected behavior

- Confirm the checksum of the host's current CA Public Key file before execution.
- Produce the chip data with a card simulator / HSM before execution.

### Why it matters

- The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.
- ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.

**BA explanation:** "Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."

### Acceptance criteria

- Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.

**Specification reference (ATL105, word for word):**

- Element 187 CA Public Key File Checksum (Chapter 13), PDF p.477 (printed 13-137): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." ([ATL105 text line 26381](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L26381))
- Element 190 EMV Chip Data (Chapter 13), PDF p.478 (printed 13-138): "All data elements must contain the exact values that were present on the card to terminal interface." ([ATL105 text line 26438](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L26438))

<a id="d7"></a>

## Defect 7: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 7 shown (176 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 176 test cases of the run with this defect (click to expand)</summary>

[TC-033119](#tc-033119), [TC-033120](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L2), [TC-033121](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L3), [TC-033122](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L4), [TC-033123](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L5), [TC-033124](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L6), [TC-033125](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L7), [TC-033126](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L8), [TC-033127](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L9), [TC-033128](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L10), [TC-033129](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L11), [TC-033130](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L12), [TC-033131](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L13), [TC-033132](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L14), [TC-033133](#tc-033133), [TC-033134](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L16), [TC-033135](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L17), [TC-033136](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L18), [TC-033137](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L19), [TC-033138](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L20), [TC-033139](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L21), [TC-033141](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L22), [TC-033142](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L23), [TC-033143](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L24), [TC-033144](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L25), [TC-033145](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L26), [TC-033146](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L27), [TC-033147](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L28), [TC-033148](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L29), [TC-033149](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L30), [TC-033150](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L31), [TC-033151](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L32), [TC-033152](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L33), [TC-033153](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L34), [TC-033154](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L35), [TC-033155](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L36), [TC-033156](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L37), [TC-033157](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L38), [TC-033158](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L39), [TC-033159](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L40), [TC-033160](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L41), [TC-033161](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L42), [TC-033163](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L43), [TC-033164](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L44), [TC-033166](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L45), [TC-033167](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L46), [TC-033168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L47), [TC-033169](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L48), [TC-033171](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L49), [TC-033172](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L50), [TC-033173](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L51), [TC-033174](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L52), [TC-033175](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L53), [TC-033177](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L54), [TC-033178](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L55), [TC-033179](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L56), [TC-033180](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L57), [TC-033181](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L58), [TC-033184](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L59), [TC-033185](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L60), [TC-033186](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L61), [TC-033187](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L62), [TC-033188](#tc-033188), [TC-033189](#tc-033189), [TC-033190](#tc-033190), [TC-033191](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L66), [TC-033192](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L67), [TC-033193](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L68), [TC-033194](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L69), [TC-033195](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L70), [TC-033197](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L71), [TC-033198](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L72), [TC-033199](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L73), [TC-033200](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L74), [TC-033202](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L75), [TC-033203](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L76), [TC-033204](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L77), [TC-033205](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L78), [TC-033206](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L79), [TC-033208](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L80), [TC-033209](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L81), [TC-033210](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L82), [TC-033211](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L83), [TC-033212](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L84), [TC-033215](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L85), [TC-033217](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L86), [TC-033218](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L87), [TC-033219](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L88), [TC-033220](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L89), [TC-033222](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L90), [TC-033223](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L91), [TC-033224](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L92), [TC-033225](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L93), [TC-033227](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L94), [TC-033229](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L95), [TC-033230](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L96), [TC-033231](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L97), [TC-033232](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L98), [TC-033233](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L99), [TC-033236](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L100), [TC-033238](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L101), [TC-033239](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L102), [TC-033240](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L103), [TC-033241](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L104), [TC-033243](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L105), [TC-033244](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L106), [TC-033245](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L107), [TC-033246](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L108), [TC-033247](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L109), [TC-033249](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L110), [TC-033250](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L111), [TC-033251](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L112), [TC-033252](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L113), [TC-033253](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L114), [TC-033256](#tc-033256), [TC-033258](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L116), [TC-033259](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L117), [TC-033260](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L118), [TC-033261](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L119), [TC-033263](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L120), [TC-033264](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L121), [TC-033265](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L122), [TC-033266](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L123), [TC-033267](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L124), [TC-033268](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L125), [TC-033269](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L126), [TC-033270](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L127), [TC-033271](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L128), [TC-033275](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L129), [TC-033276](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L130), [TC-033278](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L131), [TC-033279](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L132), [TC-033280](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L133), [TC-033281](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L134), [TC-033283](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L135), [TC-033284](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L136), [TC-033285](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L137), [TC-033286](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L138), [TC-033287](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L139), [TC-033289](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L140), [TC-033290](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L141), [TC-033291](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L142), [TC-033292](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L143), [TC-033293](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L144), [TC-033296](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L145), [TC-033297](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L146), [TC-033298](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L147), [TC-033299](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L148), [TC-033300](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L149), [TC-033301](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L150), [TC-033302](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L151), [TC-033303](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L152), [TC-033304](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L153), [TC-033305](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L154), [TC-033306](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L155), [TC-033307](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L156), [TC-033308](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L157), [TC-033309](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L158), [TC-033310](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L159), [TC-033311](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L160), [TC-033312](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L161), [TC-033313](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L162), [TC-033314](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L163), [TC-033315](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L164), [TC-033316](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L165), [TC-033317](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L166), [TC-033318](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L167), [TC-033320](#tc-033320), [TC-033322](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L169), [TC-033323](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L170), [TC-033324](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L171), [TC-033327](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L172), [TC-033328](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L173), [TC-033329](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L174), [TC-033331](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L175), [TC-033333](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L177)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033188](#tc-033188) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L63)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) | Single rule broken: Void of a Merchandise Return sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined | [TD-TC-033188.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json) |
| [TC-033190](#tc-033190) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined | [TD-TC-033190.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json) |
| [TC-033320](#tc-033320) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined | Check Data Segment (segment 110) omitted where p.244 requires it | [TD-TC-033320.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json) |
| [TC-033119](#tc-033119) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-033119.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json) |
| [TC-033133](#tc-033133) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L15)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-033133.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json), [TD-TC-033133.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json) |
| [TC-033189](#tc-033189) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L64)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved | Happy path: Purchase Reversal as described on p.86 (support to confirm) | [TD-TC-033189.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json) |
| [TC-033256](#tc-033256) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L115)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-033256.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033188 | 1 | [TD-TC-033188.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567058089523122` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033188 | 1 | [TD-TC-033188.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3005` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033190 | 1 | [TD-TC-033190.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533193520249556` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033190 | 1 | [TD-TC-033190.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3004` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033320 | 1 | [TD-TC-033320.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533149009190067` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033320 | 1 | [TD-TC-033320.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1027` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033119 | 1 | [TD-TC-033119.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532826341905184` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033119 | 1 | [TD-TC-033119.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27122012185988261310` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033133 | 1 | [TD-TC-033133.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560972349621012` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033133 | 1 | [TD-TC-033133.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `28082016596951133510` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033189 | 1 | [TD-TC-033189.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532427589799171` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033189 | 1 | [TD-TC-033189.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3003` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033256 | 1 | [TD-TC-033256.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533192783468432` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033256 | 1 | [TD-TC-033256.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0728` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-033188.meta.json lists AccountNumber = '5567058089523122' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567058089523122'.
- Declared stand-in: test_data_meta/TD-TC-033188.meta.json lists CardDiscretionaryBlockData = '3005' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3005'.
- Declared stand-in: test_data_meta/TD-TC-033320.meta.json lists CardDiscretionaryBlockData = '1027' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1027'.
- Declared stand-in: test_data_meta/TD-TC-033133.step1.purchase.meta.json lists AccountNumber = '5560972349621012' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560972349621012'.
- Declared stand-in: test_data_meta/TD-TC-033133.step1.purchase.meta.json lists CardDiscretionaryBlockData = '28082016596951133510' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '28082016596951133510'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-033188](#tc-033188), step 1, `TD-TC-033188.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5567058089523122",
// expected
"AccountNumber": "5567058089523122",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "3005",
// expected
"CardDiscretionaryBlockData": "3005",  // INFO: the wire message sends AccountNumber '=' this value: 5567058089523122=3005; I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d8"></a>

## Defect 8: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (8 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-033133](#tc-033133), [TC-033157](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L38), [TC-033178](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L55), [TC-033209](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L81), [TC-033230](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L96), [TC-033250](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L111), [TC-033269](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L126), [TC-033290](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L141)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033133](#tc-033133) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L15)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-033133.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json), [TD-TC-033133.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033133 | 2 | [TD-TC-033133.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json#L5) → `Totals Data Segment` | `SLBKGPQW, JGQOPNEZ, 56CZAXU2` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-033133](#tc-033133), step 2, `TD-TC-033133.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
```

<a id="d9"></a>

## Defect 9: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 1 shown (5 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 5 test cases of the run with this defect (click to expand)</summary>

[TC-033187](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L62), [TC-033189](#tc-033189), [TC-033191](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L66), [TC-033192](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L67), [TC-033194](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L69)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033189](#tc-033189) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L64)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved | Happy path: Purchase Reversal as described on p.86 (support to confirm) | [TD-TC-033189.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033189 | - | test case record [test_cases.jsonl line 64](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L64) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d10"></a>

## Defect 10: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (15 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 15 test cases of the run with this defect (click to expand)</summary>

[TC-033256](#tc-033256), [TC-033258](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L116), [TC-033259](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L117), [TC-033260](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L118), [TC-033261](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L119), [TC-033263](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L120), [TC-033264](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L121), [TC-033265](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L122), [TC-033266](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L123), [TC-033267](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L124), [TC-033268](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L125), [TC-033269](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L126), [TC-033270](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L127), [TC-033271](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L128), [TC-033275](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L129)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033256](#tc-033256) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L115)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-033256.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033256 | - | Card Discretionary Block Data (entry mode 10 steps) | `0728` | Expiry format for stored credentials is not stated |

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

## Defect 11: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 2 shown (36 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 36 test cases of the run with this defect (click to expand)</summary>

[TC-033120](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L2), [TC-033126](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L8), [TC-033127](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L9), [TC-033131](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L13), [TC-033143](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L24), [TC-033149](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L30), [TC-033150](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L31), [TC-033154](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L35), [TC-033164](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L44), [TC-033171](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L49), [TC-033175](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L53), [TC-033195](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L70), [TC-033202](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L75), [TC-033206](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L79), [TC-033215](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L85), [TC-033222](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L90), [TC-033227](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L94), [TC-033229](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L95), [TC-033236](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L100), [TC-033243](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L105), [TC-033247](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L109), [TC-033256](#tc-033256), [TC-033263](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L120), [TC-033267](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L124), [TC-033276](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L130), [TC-033283](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L135), [TC-033287](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L139), [TC-033320](#tc-033320), [TC-033322](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L169), [TC-033323](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L170), [TC-033324](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L171), [TC-033327](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L172), [TC-033328](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L173), [TC-033329](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L174), [TC-033331](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L175), [TC-033333](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L177)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033320](#tc-033320) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined | Check Data Segment (segment 110) omitted where p.244 requires it | [TD-TC-033320.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json) |
| [TC-033256](#tc-033256) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L115)) | `pending_sme` | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-033256.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033320 | - | test case record [test_cases.jsonl line 168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168) → `spec_basis[0]`, `spec_basis[1]` | `spec_basis[0]` = `p.244: "Required for Number manually keyed check data."`; `spec_basis[1]` = `p.244: "Required for Number manually keyed check data."` | The quote cited for p.244 is not word-for-word in ATL105 |
| TC-033256 | - | test case record [test_cases.jsonl line 115](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L115) → `spec_basis[7]` | `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "Required for Number manually keyed check data." for p.244. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-033188](#tc-033188), [TC-033190](#tc-033190), [TC-033189](#tc-033189) | `5567058089523122 / 3005` | [TD-TC-033188.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L14), [TD-TC-033188.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567058089523122=3005. No change in the test data. |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-033188](#tc-033188), [TC-033190](#tc-033190) | `(empty)` | [TD-TC-033188.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-033332](#tc-033332) | `(absent)` | TD-TC-033332.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-033188"></a>

### TC-033188 (BR53_TS3_TC20) - Single rule broken: Void of a Merchandise Return sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `U041` (Void of a Merchandise Return), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 63](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L63) · **Every field against ATL105:** [Result_MD_Folder/TC-033188.md](Result_MD_Folder/TC-033188.md) · **Step-by-step guide:** [TC-033188-Manual-Validation.md](Manual%20Validation/TC-033188-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `U041` | [TD-TC-033188.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '041' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033188.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567058089523122` | [TD-TC-033188.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3005` | [TD-TC-033188.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-033188.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567058089523122 / 3005` | [TD-TC-033188.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L14), [TD-TC-033188.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567058089523122=3005. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-033188.json (click to expand)</summary>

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
        "TransactionType": "U",
        "CardType": "041"
      },
      "AccountNumber": "5567058089523122",
      "CardDiscretionaryBlockData": "3005",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "331881",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "RURXM6CFHGSMGKV35GOMKEC2FYK3R774OJV0PQHZVVZBNGAFJU",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

<details open><summary>Test data - expected, step 1: TD-TC-033188.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '041' = see Appendix E.
        "TransactionType": "U",
        "CardType": "041"
      },
      "AccountNumber": "5567058089523122",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3005",  // INFO: the wire message sends AccountNumber '=' this value: 5567058089523122=3005; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "331881",
      "ApprovalNumber": "",  // N-01: different from step None ('Populate Approval Number.') on purpose - the rule this negative test breaks; keep
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "RURXM6CFHGSMGKV35GOMKEC2FYK3R774OJV0PQHZVVZBNGAFJU",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

<a id="tc-033190"></a>

### TC-033190 (BR53_TS3_TC22) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C041` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L65) · **Every field against ATL105:** [Result_MD_Folder/TC-033190.md](Result_MD_Folder/TC-033190.md) · **Step-by-step guide:** [TC-033190-Manual-Validation.md](Manual%20Validation/TC-033190-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C041` | [TD-TC-033190.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L65) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033190.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533193520249556` | [TD-TC-033190.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3004` | [TD-TC-033190.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-033190.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533193520249556 / 3004` | [TD-TC-033190.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L14), [TD-TC-033190.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533193520249556=3004. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-033190.json (click to expand)</summary>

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
        "TransactionType": "C",
        "CardType": "041"
      },
      "AccountNumber": "5533193520249556",
      "CardDiscretionaryBlockData": "3004",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "331901",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "RURXM6CFHGSMGKV35GOMKEC2FYK3R774OJV0PQHZVVZBNGAFJU",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

<details open><summary>Test data - expected, step 1: TD-TC-033190.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.
        "TransactionType": "C",
        "CardType": "041"
      },
      "AccountNumber": "5533193520249556",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3004",  // INFO: the wire message sends AccountNumber '=' this value: 5533193520249556=3004; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "331901",
      "ApprovalNumber": "",  // N-01: different from step None ('Populate Approval Number.') on purpose - the rule this negative test breaks; keep
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "RURXM6CFHGSMGKV35GOMKEC2FYK3R774OJV0PQHZVVZBNGAFJU",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

<a id="tc-033320"></a>

### TC-033320 (BR53_TS5_TC1) - Check Data Segment (segment 110) omitted where p.244 requires it

**Test name:** BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168) · **Every field against ATL105:** [Result_MD_Folder/TC-033320.md](Result_MD_Folder/TC-033320.md) · **Step-by-step guide:** [TC-033320-Manual-Validation.md](Manual%20Validation/TC-033320-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0041` | [TD-TC-033320.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Check Data Segment (segment 110) omitted where p.244 requires it`; expected Response Code `1`; `spec_basis[0]` = p.244: "Required for Number manually keyed check data." | test case record [test_cases.jsonl line 168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168) → `test_objective` | Remove the test or rewrite it around a rule ATL105 states. |
| Q-03 | The quote cited for p.244 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.244: "Required for Number manually keyed check data."`; `spec_basis[1]` = `p.244: "Required for Number manually keyed check data."` | test case record [test_cases.jsonl line 168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168) → `spec_basis[0]`, `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033320.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533149009190067` | [TD-TC-033320.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1027` | [TD-TC-033320.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-033320.json (click to expand)</summary>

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
        "CardType": "041"
      },
      "AccountNumber": "5533149009190067",
      "CardDiscretionaryBlockData": "1027",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "333201",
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

<details open><summary>Test data - expected, step 1: TD-TC-033320.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5533149009190067",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1027",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "333201",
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

<a id="tc-033119"></a>

### TC-033119 (BR53_TS1_TC4) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-033119.md](Result_MD_Folder/TC-033119.md) · **Step-by-step guide:** [TC-033119-Manual-Validation.md](Manual%20Validation/TC-033119-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0041` | [TD-TC-033119.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-033119.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=2D6814AB47864380, 9F36=6DCC, 9F37=E426EC64, 95=8000008000` | [TD-TC-033119.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033119.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532826341905184` | [TD-TC-033119.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27122012185988261310` | [TD-TC-033119.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-033119.json (click to expand)</summary>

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
        "CardType": "041"
      },
      "AccountNumber": "5532826341905184",
      "CardDiscretionaryBlockData": "27122012185988261310",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "331191",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601269C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082D6814AB478643809F2701809F3303E0F0C89F34035E03029F3501229F36026DCC9F3704E426EC649F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-033119.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5532826341905184",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27122012185988261310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "331191",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601269C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082D6814AB478643809F2701809F3303E0F0C89F34035E03029F3501229F36026DCC9F3704E426EC649F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-033133"></a>

### TC-033133 (BR53_TS1_TC18) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L15) · **Every field against ATL105:** [Result_MD_Folder/TC-033133.md](Result_MD_Folder/TC-033133.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0041` | [TD-TC-033133.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `CK  ` | [TD-TC-033133.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-033133.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=703A56892CFE6B5F, 9F36=9AE8, 9F37=2A3005A4, 95=8000008000` | [TD-TC-033133.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `SLBKGPQW, JGQOPNEZ, 56CZAXU2` | [TD-TC-033133.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033133.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560972349621012` | [TD-TC-033133.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28082016596951133510` | [TD-TC-033133.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-033133.step1.purchase.json (click to expand)</summary>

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
        "CardType": "041"
      },
      "AccountNumber": "5560972349621012",
      "CardDiscretionaryBlockData": "28082016596951133510",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "331331",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608703A56892CFE6B5F9F2701809F3303E0F0C89F34035E03029F3501229F36029AE89F37042A3005A49F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-033133.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5560972349621012",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28082016596951133510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "331331",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608703A56892CFE6B5F9F2701809F3303E0F0C89F34035E03029F3501229F36029AE89F37042A3005A49F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-033133.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "SLBKGPQW",
      "SoftwareVersion": "JGQOPNEZ",
      "FirmwareVersion": "56CZAXU2",
      "SequenceNumber": "331332",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "CK  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-033133.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "SLBKGPQW",
      "SoftwareVersion": "JGQOPNEZ",
      "FirmwareVersion": "56CZAXU2",
      "SequenceNumber": "331332",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "CK  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-033189"></a>

### TC-033189 (BR53_TS3_TC21) - Happy path: Purchase Reversal as described on p.86 (support to confirm)

**Test name:** BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved. **What the test does:** step 1 sends `8041` (Purchase reversal), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 64](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L64) · **Every field against ATL105:** [Result_MD_Folder/TC-033189.md](Result_MD_Folder/TC-033189.md) · **Step-by-step guide:** [TC-033189-Manual-Validation.md](Manual%20Validation/TC-033189-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `8041` | [TD-TC-033189.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '041' = see Appendix E. |
| D-11 | Approval Number is empty | Test data defect | `(empty)` | [TD-TC-033189.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Populate Approval Number. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 64](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L64) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033189.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532427589799171` | [TD-TC-033189.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3003` | [TD-TC-033189.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532427589799171 / 3003` | [TD-TC-033189.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L14), [TD-TC-033189.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532427589799171=3003. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-033189.json (click to expand)</summary>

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
        "TransactionType": "8",
        "CardType": "041"
      },
      "AccountNumber": "5532427589799171",
      "CardDiscretionaryBlockData": "3003",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "331891",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "RURXM6CFHGSMGKV35GOMKEC2FYK3R774OJV0PQHZVVZBNGAFJU",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

<details open><summary>Test data - expected, step 1: TD-TC-033189.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '041' = see Appendix E.
        "TransactionType": "8",
        "CardType": "041"
      },
      "AccountNumber": "5532427589799171",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3003",  // INFO: the wire message sends AccountNumber '=' this value: 5532427589799171=3003; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "331891",
      "ApprovalNumber": "",  // D-11: Populate Approval Number.
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "RURXM6CFHGSMGKV35GOMKEC2FYK3R774OJV0PQHZVVZBNGAFJU",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

<a id="tc-033256"></a>

### TC-033256 (BR53_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 115](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L115) · **Every field against ATL105:** [Result_MD_Folder/TC-033256.md](Result_MD_Folder/TC-033256.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0041` | [TD-TC-033256.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-033256.json line 41](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json#L41) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 115](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L115) → `spec_basis[7]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033256.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533192783468432` | [TD-TC-033256.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0728` | [TD-TC-033256.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0728` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-033256.json (click to expand)</summary>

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
        "CardType": "041"
      },
      "AccountNumber": "5533192783468432",
      "CardDiscretionaryBlockData": "0728",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "332561",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "D7M4QVEWZ1NYDWUK0QIKDX08OXED20N3JANPSX9UCHD2IIV9HY",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "4912742686",
      "CustomerLastName": "16M6UA9GHO0RUG7KE1CKFQZG",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

<details open><summary>Test data - expected, step 1: TD-TC-033256.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5533192783468432",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0728",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "332561",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "D7M4QVEWZ1NYDWUK0QIKDX08OXED20N3JANPSX9UCHD2IIV9HY",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "4912742686",
      "CustomerLastName": "16M6UA9GHO0RUG7KE1CKFQZG",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

<a id="tc-033332"></a>

### TC-033332 (BR53_TS2_TC2) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 176](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L176) · **Every field against ATL105:** [Result_MD_Folder/TC-033332.md](Result_MD_Folder/TC-033332.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-033332.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033332.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-033332.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-033332.json (click to expand)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CA41F1F3DD855AF69F2701809F3303E0F0C89F34035E03029F3501229F36022A9B9F3704566774BA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-033332.json (changed lines end with //)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CA41F1F3DD855AF69F2701809F3303E0F0C89F34035E03029F3501229F36022A9B9F3704566774BA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Other negative tests that break a second rule besides the one under test** - open [TC-033188](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L63) and read the test name and objective, then open [TD-TC-033188.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L10) → `Standard Message Data Segment → PromptCode`: actual `U041`; expected: A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '041' = see Appendix E.
2. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-033190](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open test case record [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L65) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
3. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-033188](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L63) and read the test name and objective, then open [TD-TC-033188.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
4. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-033119](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open [TD-TC-033119.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0041`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
5. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-033332](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L176) and read the test name and objective, then open [TD-TC-033332.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033332.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
6. **EMV chip data is generated, not captured from a card or simulator** - open [TC-033119](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open [TD-TC-033119.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
7. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-033188](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L63) and read the test name and objective, then open [TD-TC-033188.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5567058089523122`; expected: Client to supply the value; recalculate the segment length when it is filled in.
8. **Totals Request device versions are generated placeholders** - open [TC-033133](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L15) and read the test name and objective, then open [TD-TC-033133.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json#L5) → `Totals Data Segment`: actual `SLBKGPQW, JGQOPNEZ, 56CZAXU2`; expected: Use the versions of the certified device that runs the test.
9. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-033189](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L64) and read the test name and objective, then open test case record [test_cases.jsonl line 64](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L64) → `expected_response.response_code (step 1)`: actual `expected_response.response_code (step 1)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
10. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-033256](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L115) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0728`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
11. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-033320](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168) and read the test name and objective, then open test case record [test_cases.jsonl line 168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168) → `spec_basis[0]`, `spec_basis[1]`: actual `spec_basis[0]` = `p.244: "Required for Number manually keyed check data."`; `spec_basis[1]` = `p.244: "Required for Number manually keyed check data."`; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**11 defects in 8 of the 8 test cases; 4 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 2 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Other negative tests that break a second rule besides the one under test - 3 test case(s) (also in 27-11 (3 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 7 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 4 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (2); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (7); Totals Request device versions are generated placeholders (1); Expected Response Code not stated for a step, or several codes accepted (1); Expiry format for stored credentials (entry mode 10) not stated (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (2).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 9 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 2 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 176 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 164 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 1 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 57 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 176 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 8 | - | SEG-RULE-055, SEG-RULE-056 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 5 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 15 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| Q-03 | Quote is not word-for-word | 35 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (176), 105 (8), 110 (117), 111 (177), 130 (58). Appendix I tables sent in Segment 111: 003 (10), 004 (1), 005 (177), 006 (8), 007 (7), 012 (8), 014 (8), 018 (8), 030 (75), 031 (177), 032 (16), 040 (2), 041 (8), 042 (8), 049 (15), 055 (8), 060 (8).

10 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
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
Run key `paypoint_check:main:20261130-173856-9c451f` - 21 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: NEEDS_SME 10 · REJECTED 6 · COMPLIANT 3 · CONFIRMED 2. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `b410aefb` | **COMPLIANT** | TC-033119 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-033119.json and its sidecar. The test case is a Purchase/Capture approved (BR53_TS1_TC4), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `1a2036f0` | **COMPLIANT** | TC-033119 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-033119.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `752c9119` | **COMPLIANT** | TC-033194 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A3: Opened TD-TC-033194.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 4 | `28ff4acc` | **NEEDS_SME** | TC-033256 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A4: Opened TD-TC-033256.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 5 | `3702face` | **NEEDS_SME** | TC-033256 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A5: Opened TD-TC-033256.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 6 | `c6d8ee67` | **NEEDS_SME** | TC-033256 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A6: Opened TD-TC-033256.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 7 | `954db936` | **NEEDS_SME** | TC-033256 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A7: Opened TD-TC-033256.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `2f178c06` | **NEEDS_SME** | TC-033256 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A8: Opened TD-TC-033256.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `eea2ccc8` | **NEEDS_SME** | TC-033256 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A9: Opened TD-TC-033256.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `7f8cdaf7` | **NEEDS_SME** | TC-033256 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A10: Opened TD-TC-033256.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `a4eed94d` | **REJECTED** | TC-033188 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `U041 (card type 041)` | An Appendix E-2b financial card type of the check family (041 is listed as '041 Certegy (Formerly Telecredit) Check'); not 020 Credit | - | high | Worklist main C1: Opened TD-TC-033188.json. The validator expects card type 020 (Credit) on every request, but this is a PayPoint Check test and Appendix E-2b lists 041 as a financial Prompt Code card type of the check family; the 'not 020' finding is a framework false positive for this network. Whe | copilot |
| 12 | `1e1902d6` | **REJECTED** | TC-033190 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) -> decl` | Keep the negative test: Mail/Phone Reversal is not a supported check transaction | - | high | Worklist main C2: Opened TD-TC-033190.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of PayPoint Check: the check list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 13 | `a27ff39a` | **REJECTED** | TC-033119 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0041 (card type 041)` | An Appendix E-2b financial card type of the check family (041 is listed as '041 Certegy (Formerly Telecredit) Check'); not 020 Credit | - | high | Worklist main C3: Opened TD-TC-033119.json. The validator expects card type 020 (Credit) on every request, but this is a PayPoint Check test and Appendix E-2b lists 041 as a financial Prompt Code card type of the check family; the 'not 020' finding is a framework false positive for this network. Whe | copilot |
| 14 | `965eee3f` | **REJECTED** | TC-033332 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C4: Opened TD-TC-033332.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 15 | `c7985a2d` | **NEEDS_SME** | TC-033189 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C5: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-033189.json. | copilot |
| 16 | `49b759f8` | **NEEDS_SME** | TC-033256 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0728` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C6: Opened TD-TC-033256.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 17 | `0fe317a0` | **CONFIRMED** | TC-033119 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5532826341905184` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-033119.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 18 | `939f9a0b` | **CONFIRMED** | TC-033188 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5567058089523122` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-033188.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 19 | `2eefcdd5` | **NEEDS_SME** | TC-033188 | C-05 | Segment 100 -> PromptCode -> CardType | `U041 (041 Certegy (Formerly Telecredit) Check); card type 041 in 173 of 173 test data files with a financial Prompt Code` | The Appendix E-2b card type BUYPASS uses for PayPoint Check (Appendix E-2b also lists 045 Generic check) | - | medium | Additional review (not in the worklist): opened TD-TC-033188.json and counted the card types of the network's test data. This is the PayPoint Check business requirement (Appendix C authorizer 47 PayPoint Check), but its requests use the card type that Appendix E-2b assigns to '041 Certegy (Formerly  | copilot |
| 20 | `1da9c0ca` | **REJECTED** | TC-033256 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a PayPoint Check card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P4 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-033256.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 21 | `87357f8b` | **REJECTED** | TC-033133 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'CK'` | 'CK' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P5 (FIELD_105_13, not in the worklist): opened TD-TC-033133.step1.purchase.json, TD-TC-033133.step2.totals.json. The totals request (line 20) uses the 'CK' category and check transactions, which Section 9.2 groups under 'CK'. The validator expects the CC bucket of | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 2]: "carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 3]: "Table 032 sub-table 11 → Reserved"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 4]: "I-049/18 = 0/1 or absent → not returned"
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [result 5]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 6]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [result 7]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 8]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [result 9]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y"
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [result 10]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request"
- **compendium p.274** [result 11]: "041 Certegy (Formerly Telecredit) Check"
- **ATL105 2026-3, PDF p.130** [result 12]: "The following transaction is supported for check processing:"
- **compendium p.274** [result 13]: "041 Certegy (Formerly Telecredit) Check"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 16]: "Manually keyed card → expiration date MMYY in No. 12"
- **compendium p.274** [result 19]: "041 Certegy (Formerly Telecredit) Check"
- **ATL105 2026-3, PDF p.142** [result 20]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 21]: "CK Check"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 441 files with their SHA-256; 441 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl) | `9adf4daabe78e3da…` | yes |
| [test_data/TD-TC-033188.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033188.json) | `fe151834d9761a2d…` | yes |
| [test_data/TD-TC-033190.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json) | `d6b18b9bdf9bdb0b…` | yes |
| [test_data/TD-TC-033320.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json) | `fb0fa0dd0d0cd7b4…` | yes |
| [test_data/TD-TC-033119.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033119.json) | `0f5e6b94607295f8…` | yes |
| [test_data/TD-TC-033133.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step1.purchase.json) | `14b85d755521b843…` | yes |
| [test_data/TD-TC-033133.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033133.step2.totals.json) | `69c7645b46406582…` | yes |
| [test_data/TD-TC-033189.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json) | `5075968da1045e09…` | yes |
| [test_data/TD-TC-033256.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033256.json) | `cb813cd7144349c2…` | yes |
| [test_data/TD-TC-033332.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033332.json) | `844d0b89c617eb3f…` | yes |

The other 176 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-033188.md](Result_MD_Folder/TC-033188.md) | BR53_TS3_TC20: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033190.md](Result_MD_Folder/TC-033190.md) | BR53_TS3_TC22: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033320.md](Result_MD_Folder/TC-033320.md) | BR53_TS5_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033119.md](Result_MD_Folder/TC-033119.md) | BR53_TS1_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033133.md](Result_MD_Folder/TC-033133.md) | BR53_TS1_TC18: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033189.md](Result_MD_Folder/TC-033189.md) | BR53_TS3_TC21: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033256.md](Result_MD_Folder/TC-033256.md) | BR53_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033332.md](Result_MD_Folder/TC-033332.md) | BR53_TS2_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-033188-Manual-Validation.md](Manual%20Validation/TC-033188-Manual-Validation.md) | BR53_TS3_TC20: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-033190-Manual-Validation.md](Manual%20Validation/TC-033190-Manual-Validation.md) | BR53_TS3_TC22: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-033320-Manual-Validation.md](Manual%20Validation/TC-033320-Manual-Validation.md) | BR53_TS5_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-033119-Manual-Validation.md](Manual%20Validation/TC-033119-Manual-Validation.md) | BR53_TS1_TC4: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-033189-Manual-Validation.md](Manual%20Validation/TC-033189-Manual-Validation.md) | BR53_TS3_TC21: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\paypoint_check --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\paypoint_check" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 177 test cases of the run; this sheet covers the test cases above.

