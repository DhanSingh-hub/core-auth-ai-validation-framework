# Maestro Direct Debit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md](Maestro_Direct_Debit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `maestro_direct_debit` (main run, 424 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [maestro_direct_debit](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-32bae153cf` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-029053](#tc-029053), [TC-028724](#tc-028724), [TC-028772](#tc-028772), [TC-028737](#tc-028737), [TC-028717](#tc-028717), [TC-028725](#tc-028725), [TC-029057](#tc-029057), [TC-028937](#tc-028937) |
| AI result | FAIL 6 · BLOCKED 1 · REVIEW 1 |
| Readiness | 4 `requires_review`, 3 `needs_client_input`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (424 test cases, 730 test data files: FAIL 26 · BLOCKED 397 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `maestro_direct_debit:main:20261130-171117-6a045c`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (424 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 18 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 1 | fewer |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 12 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 149 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 33 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 421 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 175 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 48 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 423 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 33 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 0 | **fixed** |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 6 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 24 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 6 | fewer |

New in this run: **C-02**. Gone: D-13, Q-02, S-01.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,780 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 1,188 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 592 |

## Defects in this sheet

**In the run** = test cases of the whole run (424) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 1 | 1 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Totals Request does not match the transactions of the flow](#d2) | 18 | 3 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [3. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d3) | 1 | 1 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 421 | 7 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 12 | 2 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 33 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. EMV chip data is generated, not captured from a card or simulator](#d7) | 175 | 6 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [8. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d8) | 423 | 7 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [9. Other points to confirm](#d9) | 24 | 3 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [10. Totals Request device versions are generated placeholders](#d10) | 48 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [11. Totals: Authorization Only (AO) bucket after the flow](#d11) | 6 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [12. Expected Response Code not stated for a step, or several codes accepted](#d12) | 149 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [13. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d13) | 6 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [14. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d14) | 34 | 1 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-029053](#tc-029053)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029053](#tc-029053) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-029053.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029053 | 1 | [TD-TC-029053.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `(empty)` | The card data is empty (Card Discretionary Block Data) |

### Expected behavior

- Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Maestro Direct Debit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.

### Why this is a defect

- This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." ([ATL105 text line 21708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21708))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))

**Test data excerpt - [TC-029053](#tc-029053), step 1, `TD-TC-029053.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "",
// expected
"CardDiscretionaryBlockData": "",  // D-09: Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Maestro Direct Debit test card. Until the card
```

<a id="d2"></a>

## Defect 2: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (18 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 18 test cases of the run with this defect (click to expand)</summary>

[TC-028724](#tc-028724), [TC-028725](#tc-028725), [TC-028772](#tc-028772), [TC-028773](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L185), [TC-028810](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L216), [TC-028811](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L217), [TC-028847](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L245), [TC-028848](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L246), [TC-028884](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L274), [TC-028885](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L275), [TC-028921](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L303), [TC-028922](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L304), [TC-028936](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L315), [TC-028945](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L323), [TC-028954](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L331), [TC-028962](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L338), [TC-028970](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L345), [TC-028978](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L352)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-028724](#tc-028724) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028724.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json), [TD-TC-028724.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json), [TD-TC-028724.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json) |
| [TC-028772](#tc-028772) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L184)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028772.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json), [TD-TC-028772.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json), [TD-TC-028772.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json) |
| [TC-028725](#tc-028725) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L138)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-028725.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json), [TD-TC-028725.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-028724 | 3 | [TD-TC-028724.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-028772 | 3 | [TD-TC-028772.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-028725 | 2 | [TD-TC-028725.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-028724](#tc-028724), step 3, `TD-TC-028724.step3.totals.json` (selected fields, actual then expected):**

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

[TC-028737](#tc-028737)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-028737](#tc-028737) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L149)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) -> declined | [TD-TC-028737.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-028737 | - | test case record [test_cases.jsonl line 149](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L149) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-028737](#tc-028737), step 1, `TD-TC-028737.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 7 shown (421 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 421 test cases of the run with this defect (click to expand)</summary>

[TC-028582](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L1), [TC-028583](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L2), [TC-028584](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L3), [TC-028585](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L4), [TC-028586](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L5), [TC-028587](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L6), [TC-028588](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L7), [TC-028589](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L8), [TC-028590](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L9), [TC-028591](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L10), [TC-028592](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L11), [TC-028593](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L12), [TC-028594](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L13), [TC-028595](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L14), [TC-028596](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L15), [TC-028597](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L16), [TC-028598](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L17), [TC-028599](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L18), [TC-028600](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L19), [TC-028602](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L20), [TC-028603](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L21), [TC-028604](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L22), [TC-028605](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L23), [TC-028606](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L24), [TC-028607](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L25), [TC-028608](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L26), [TC-028609](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L27), [TC-028610](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L28), [TC-028611](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L29), [TC-028612](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L30), [TC-028613](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L31), [TC-028614](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L32), [TC-028615](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L33), [TC-028616](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L34), [TC-028617](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L35), [TC-028618](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L36), [TC-028620](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L37), [TC-028621](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L38), [TC-028622](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L39), [TC-028623](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L40), [TC-028624](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L41), [TC-028625](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L42), [TC-028626](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L43), [TC-028627](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L44), [TC-028628](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L45), [TC-028629](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L46), [TC-028630](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L47), [TC-028631](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L48), [TC-028632](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L49), [TC-028633](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L50), [TC-028634](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L51), [TC-028635](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L52), [TC-028637](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L53), [TC-028638](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L54), [TC-028639](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L55), [TC-028640](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L56), [TC-028641](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L57), [TC-028642](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L58), [TC-028643](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L59), [TC-028644](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L60), [TC-028645](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L61), [TC-028646](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L62), [TC-028647](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L63), [TC-028648](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L64), [TC-028649](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L65), [TC-028650](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L66), [TC-028651](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L67), [TC-028652](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L68), [TC-028654](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L69), [TC-028655](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L70), [TC-028656](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L71), [TC-028657](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L72), [TC-028658](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L73), [TC-028659](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L74), [TC-028660](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L75), [TC-028661](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L76), [TC-028662](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L77), [TC-028663](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L78), [TC-028664](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L79), [TC-028665](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L80), [TC-028666](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L81), [TC-028667](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L82), [TC-028668](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L83), [TC-028669](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L84), [TC-028671](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L85), [TC-028672](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L86), [TC-028673](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L87), [TC-028674](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L88), [TC-028675](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L89), [TC-028676](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L90), [TC-028677](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L91), [TC-028678](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L92), [TC-028679](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L93), [TC-028680](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L94), [TC-028681](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L95), [TC-028682](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L96), [TC-028683](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L97), [TC-028684](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L98), [TC-028685](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L99), [TC-028686](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L100), [TC-028688](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L101), [TC-028689](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L102), [TC-028690](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L103), [TC-028691](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L104), [TC-028692](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L105), [TC-028693](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L106), [TC-028694](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L107), [TC-028695](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L108), [TC-028696](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L109), [TC-028697](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L110), [TC-028698](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L111), [TC-028699](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L112), [TC-028700](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L113), [TC-028701](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L114), [TC-028702](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L115), [TC-028703](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L116), [TC-028704](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L117), [TC-028705](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L118), [TC-028706](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L119), [TC-028707](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L120), [TC-028708](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L121), [TC-028709](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L122), [TC-028710](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L123), [TC-028711](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L124), [TC-028712](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L125), [TC-028713](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L126), [TC-028714](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L127), [TC-028715](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L128), [TC-028716](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L129), [TC-028717](#tc-028717), [TC-028718](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L131), [TC-028719](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L132), [TC-028720](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L133), [TC-028721](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L134), [TC-028722](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L135), [TC-028723](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L136), [TC-028724](#tc-028724), [TC-028725](#tc-028725), [TC-028726](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L139), [TC-028727](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L140), [TC-028728](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L141), [TC-028729](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L142), [TC-028730](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L143), [TC-028731](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L144), [TC-028732](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L145), [TC-028734](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L146), [TC-028735](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L147), [TC-028736](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L148), [TC-028737](#tc-028737), [TC-028738](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L150), [TC-028739](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L151), [TC-028740](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L152), [TC-028741](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L153), [TC-028742](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L154), [TC-028743](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L155), [TC-028744](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L156), [TC-028745](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L157), [TC-028746](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L158), [TC-028747](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L159), [TC-028748](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L160), [TC-028749](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L161), [TC-028750](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L162), [TC-028751](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L163), [TC-028752](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L164), [TC-028753](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L165), [TC-028754](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L166), [TC-028755](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L167), [TC-028756](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L168), [TC-028757](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L169), [TC-028758](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L170), [TC-028759](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L171), [TC-028760](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L172), [TC-028761](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L173), [TC-028762](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L174), [TC-028763](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L175), [TC-028764](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L176), [TC-028765](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L177), [TC-028766](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L178), [TC-028767](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L179), [TC-028768](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L180), [TC-028769](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L181), [TC-028770](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L182), [TC-028771](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L183), [TC-028772](#tc-028772), [TC-028773](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L185), [TC-028774](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L186), [TC-028775](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L187), [TC-028776](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L188), [TC-028777](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L189), [TC-028778](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L190), [TC-028780](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L191), [TC-028781](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L192), [TC-028783](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L193), [TC-028784](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L194), [TC-028785](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L195), [TC-028786](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L196), [TC-028787](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L197), [TC-028789](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L198), [TC-028790](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L199), [TC-028791](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L200), [TC-028792](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L201), [TC-028796](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L202), [TC-028797](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L203), [TC-028798](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L204), [TC-028799](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L205), [TC-028800](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L206), [TC-028801](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L207), [TC-028802](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L208), [TC-028803](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L209), [TC-028804](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L210), [TC-028805](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L211), [TC-028806](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L212), [TC-028807](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L213), [TC-028808](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L214), [TC-028809](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L215), [TC-028810](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L216), [TC-028811](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L217), [TC-028813](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L218), [TC-028814](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L219), [TC-028815](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L220), [TC-028818](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L221), [TC-028820](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L222), [TC-028821](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L223), [TC-028822](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L224), [TC-028823](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L225), [TC-028824](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L226), [TC-028826](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L227), [TC-028827](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L228), [TC-028828](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L229), [TC-028829](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L230), [TC-028833](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L231), [TC-028834](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L232), [TC-028835](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L233), [TC-028836](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L234), [TC-028837](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L235), [TC-028838](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L236), [TC-028839](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L237), [TC-028840](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L238), [TC-028841](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L239), [TC-028842](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L240), [TC-028843](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L241), [TC-028844](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L242), [TC-028845](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L243), [TC-028846](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L244), [TC-028847](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L245), [TC-028848](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L246), [TC-028850](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L247), [TC-028851](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L248), [TC-028852](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L249), [TC-028855](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L250) and 171 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029053](#tc-029053) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-029053.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json) |
| [TC-028724](#tc-028724) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028724.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json), [TD-TC-028724.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json), [TD-TC-028724.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json) |
| [TC-028772](#tc-028772) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L184)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028772.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json), [TD-TC-028772.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json), [TD-TC-028772.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json) |
| [TC-028737](#tc-028737) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L149)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) -> declined | [TD-TC-028737.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json) |
| [TC-028717](#tc-028717) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-028717.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json), [TD-TC-028717.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json), [TD-TC-028717.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json) |
| [TC-028725](#tc-028725) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L138)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-028725.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json), [TD-TC-028725.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json) |
| [TC-028937](#tc-028937) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L316)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-028937.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json), [TD-TC-028937.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029053 | - | [TD-TC-029053.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-028724 | - | [TD-TC-028724.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L9), [TD-TC-028724.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-028772 | - | [TD-TC-028772.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L9), [TD-TC-028772.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-028737 | - | [TD-TC-028737.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-028717 | - | [TD-TC-028717.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L9), [TD-TC-028717.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json#L9), [TD-TC-028717.step3.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-028725 | - | [TD-TC-028725.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-028937 | - | [TD-TC-028937.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-029053](#tc-029053), step 1, `TD-TC-029053.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "109",
// expected
"SegmentLength": "109",  // I-01: recalculate: 096 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d5"></a>

## Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (12 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 12 test cases of the run with this defect (click to expand)</summary>

[TC-028717](#tc-028717), [TC-028725](#tc-028725), [TC-028765](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L177), [TC-028773](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L185), [TC-028805](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L211), [TC-028811](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L217), [TC-028842](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L240), [TC-028848](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L246), [TC-028879](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L269), [TC-028885](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L275), [TC-028916](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L298), [TC-028922](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L304)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-028717](#tc-028717) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-028717.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json), [TD-TC-028717.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json), [TD-TC-028717.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json) |
| [TC-028725](#tc-028725) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L138)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-028725.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json), [TD-TC-028725.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-028717 | 3 | [TD-TC-028717.step3.timeout-reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `Z (Time-out Reversal)` | A Time-out Reversal is sent for a debit Completion |
| TC-028725 | 2 | [TD-TC-028725.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `AO  ` | Card Label (Totals) is not valid |

### Expected behavior

- Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be handled.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket.

### Why this is a defect

- Step 3 reverses the debit Completion of step 2 with a Time-out Reversal, but ATL105 does not support a Time-out Reversal for a debit Completion transaction.
- 'AO  ' is not the DB bucket of a Maestro Direct Debit card.

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Section 10.2.2 Supported Transaction Types, PDF p.97 (printed 10-18): "Note: Time-out Reversal for debit Completion transaction is not supported." ([ATL105 text line 4670](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4670))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-028717](#tc-028717), step 3, `TD-TC-028717.step3.timeout-reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be han
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (33 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 33 test cases of the run with this defect (click to expand)</summary>

[TC-028586](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L5), [TC-028589](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L8), [TC-028604](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L22), [TC-028607](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L25), [TC-028622](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L39), [TC-028625](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L42), [TC-028639](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L55), [TC-028642](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L58), [TC-028656](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L71), [TC-028659](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L74), [TC-028673](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L87), [TC-028676](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L90), [TC-028709](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L122), [TC-028711](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L124), [TC-028756](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L168), [TC-028758](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L170), [TC-028797](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L203), [TC-028799](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L205), [TC-028834](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L232), [TC-028836](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L234), [TC-028871](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L261), [TC-028873](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L263), [TC-028908](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L290), [TC-028910](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L292), [TC-028933](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L312), [TC-028942](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L320), [TC-028951](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L328), [TC-028959](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L335), [TC-028967](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L342), [TC-028975](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L349), [TC-029057](#tc-029057), [TC-029058](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L418), [TC-029059](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L419)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029057](#tc-029057) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L417)) | `ready` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-029057.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029057.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029057 | 1 | [TD-TC-029057.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029057.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 6 shown (175 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 175 test cases of the run with this defect (click to expand)</summary>

[TC-028582](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L1), [TC-028583](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L2), [TC-028584](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L3), [TC-028585](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L4), [TC-028586](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L5), [TC-028587](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L6), [TC-028588](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L7), [TC-028589](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L8), [TC-028590](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L9), [TC-028591](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L10), [TC-028592](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L11), [TC-028593](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L12), [TC-028594](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L13), [TC-028595](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L14), [TC-028596](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L15), [TC-028597](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L16), [TC-028598](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L17), [TC-028599](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L18), [TC-028600](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L19), [TC-028602](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L20), [TC-028603](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L21), [TC-028604](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L22), [TC-028605](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L23), [TC-028606](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L24), [TC-028607](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L25), [TC-028608](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L26), [TC-028609](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L27), [TC-028610](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L28), [TC-028611](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L29), [TC-028612](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L30), [TC-028613](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L31), [TC-028614](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L32), [TC-028615](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L33), [TC-028616](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L34), [TC-028617](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L35), [TC-028618](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L36), [TC-028688](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L101), [TC-028689](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L102), [TC-028690](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L103), [TC-028691](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L104), [TC-028692](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L105), [TC-028693](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L106), [TC-028694](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L107), [TC-028695](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L108), [TC-028696](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L109), [TC-028697](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L110), [TC-028698](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L111), [TC-028699](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L112), [TC-028700](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L113), [TC-028701](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L114), [TC-028702](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L115), [TC-028703](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L116), [TC-028704](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L117), [TC-028705](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L118), [TC-028706](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L119), [TC-028707](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L120), [TC-028708](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L121), [TC-028709](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L122), [TC-028710](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L123), [TC-028711](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L124), [TC-028712](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L125), [TC-028713](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L126), [TC-028714](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L127), [TC-028715](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L128), [TC-028716](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L129), [TC-028717](#tc-028717), [TC-028718](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L131), [TC-028719](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L132), [TC-028720](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L133), [TC-028721](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L134), [TC-028722](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L135), [TC-028723](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L136), [TC-028724](#tc-028724), [TC-028725](#tc-028725), [TC-028726](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L139), [TC-028727](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L140), [TC-028728](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L141), [TC-028729](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L142), [TC-028730](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L143), [TC-028731](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L144), [TC-028732](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L145), [TC-028734](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L146), [TC-028735](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L147), [TC-028736](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L148), [TC-028738](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L150), [TC-028739](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L151), [TC-028740](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L152), [TC-028741](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L153), [TC-028742](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L154), [TC-028743](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L155), [TC-028744](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L156), [TC-028745](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L157), [TC-028746](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L158), [TC-028747](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L159), [TC-028748](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L160), [TC-028749](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L161), [TC-028750](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L162), [TC-028751](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L163), [TC-028752](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L164), [TC-028753](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L165), [TC-028754](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L166), [TC-028755](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L167), [TC-028756](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L168), [TC-028757](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L169), [TC-028758](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L170), [TC-028759](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L171), [TC-028760](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L172), [TC-028761](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L173), [TC-028762](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L174), [TC-028763](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L175), [TC-028764](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L176), [TC-028765](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L177), [TC-028766](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L178), [TC-028767](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L179), [TC-028768](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L180), [TC-028769](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L181), [TC-028770](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L182), [TC-028771](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L183), [TC-028772](#tc-028772), [TC-028773](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L185), [TC-028774](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L186), [TC-028775](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L187), [TC-028776](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L188), [TC-028777](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L189), [TC-028778](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L190), [TC-028780](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L191), [TC-028929](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L308), [TC-028930](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L309), [TC-028931](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L310), [TC-028932](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L311), [TC-028933](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L312), [TC-028934](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L313), [TC-028935](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L314), [TC-028936](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L315), [TC-028937](#tc-028937), [TC-028938](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L317), [TC-028940](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L318), [TC-028941](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L319), [TC-028942](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L320), [TC-028943](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L321), [TC-028944](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L322), [TC-028945](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L323), [TC-028946](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L324), [TC-028947](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L325), [TC-028981](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L354), [TC-028982](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L355), [TC-028983](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L356), [TC-028985](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L357), [TC-028986](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L358), [TC-028987](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L359), [TC-029001](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L368), [TC-029002](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L369), [TC-029007](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L374), [TC-029008](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L375), [TC-029013](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L380), [TC-029014](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L381), [TC-029015](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L382), [TC-029016](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L383), [TC-029025](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L392), [TC-029026](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L393), [TC-029028](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L394), [TC-029029](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L395), [TC-029039](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L400), [TC-029040](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L401), [TC-029045](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L406), [TC-029046](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L407), [TC-029051](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L412), [TC-029053](#tc-029053), [TC-029054](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L414), [TC-029056](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L416), [TC-029059](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L419), [TC-029060](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L420), [TC-029061](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L421), [TC-029064](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L422), [TC-029065](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L423)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029053](#tc-029053) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-029053.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json) |
| [TC-028724](#tc-028724) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028724.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json), [TD-TC-028724.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json), [TD-TC-028724.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json) |
| [TC-028772](#tc-028772) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L184)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028772.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json), [TD-TC-028772.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json), [TD-TC-028772.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json) |
| [TC-028717](#tc-028717) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-028717.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json), [TD-TC-028717.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json), [TD-TC-028717.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json) |
| [TC-028725](#tc-028725) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L138)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-028725.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json), [TD-TC-028725.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json) |
| [TC-028937](#tc-028937) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L316)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-028937.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json), [TD-TC-028937.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029053 | - | [TD-TC-029053.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-029053 | - | [TD-TC-029053.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=BBB37E78823B1AFA, 9F36=1F8D, 9F37=80E096C2, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-029053 | - | [TD-TC-029053.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 420300` | Contactless chip data reuses the contact tag set |
| TC-028724 | - | [TD-TC-028724.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-028724 | - | [TD-TC-028724.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=527C3635F715F698, 9F36=747D, 9F37=7ABF49E6, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-028772 | - | [TD-TC-028772.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-028772 | - | [TD-TC-028772.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=7997AFE679527696, 9F36=04D2, 9F37=98D8EBDA, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-028772 | - | [TD-TC-028772.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 420300` | Contactless chip data reuses the contact tag set |
| TC-028717 | - | [TD-TC-028717.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-028717 | - | [TD-TC-028717.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=F09F19D28E0E5D83, 9F36=DBCB, 9F37=E57F2C76, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-028725 | - | [TD-TC-028725.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-028725 | - | [TD-TC-028725.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=943FDE22EBEA0B45, 9F36=5C4A, 9F37=53C575C7, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-028937 | - | [TD-TC-028937.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-028937 | - | [TD-TC-028937.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=519B74D6DF3EC6A4, 9F36=BDF4, 9F37=F846CFA8, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 7 shown (423 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 423 test cases of the run with this defect (click to expand)</summary>

[TC-028582](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L1), [TC-028583](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L2), [TC-028584](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L3), [TC-028585](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L4), [TC-028586](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L5), [TC-028587](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L6), [TC-028588](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L7), [TC-028589](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L8), [TC-028590](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L9), [TC-028591](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L10), [TC-028592](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L11), [TC-028593](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L12), [TC-028594](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L13), [TC-028595](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L14), [TC-028596](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L15), [TC-028597](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L16), [TC-028598](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L17), [TC-028599](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L18), [TC-028600](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L19), [TC-028602](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L20), [TC-028603](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L21), [TC-028604](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L22), [TC-028605](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L23), [TC-028606](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L24), [TC-028607](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L25), [TC-028608](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L26), [TC-028609](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L27), [TC-028610](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L28), [TC-028611](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L29), [TC-028612](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L30), [TC-028613](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L31), [TC-028614](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L32), [TC-028615](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L33), [TC-028616](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L34), [TC-028617](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L35), [TC-028618](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L36), [TC-028620](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L37), [TC-028621](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L38), [TC-028622](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L39), [TC-028623](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L40), [TC-028624](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L41), [TC-028625](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L42), [TC-028626](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L43), [TC-028627](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L44), [TC-028628](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L45), [TC-028629](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L46), [TC-028630](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L47), [TC-028631](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L48), [TC-028632](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L49), [TC-028633](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L50), [TC-028634](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L51), [TC-028635](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L52), [TC-028637](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L53), [TC-028638](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L54), [TC-028639](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L55), [TC-028640](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L56), [TC-028641](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L57), [TC-028642](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L58), [TC-028643](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L59), [TC-028644](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L60), [TC-028645](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L61), [TC-028646](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L62), [TC-028647](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L63), [TC-028648](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L64), [TC-028649](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L65), [TC-028650](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L66), [TC-028651](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L67), [TC-028652](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L68), [TC-028654](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L69), [TC-028655](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L70), [TC-028656](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L71), [TC-028657](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L72), [TC-028658](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L73), [TC-028659](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L74), [TC-028660](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L75), [TC-028661](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L76), [TC-028662](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L77), [TC-028663](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L78), [TC-028664](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L79), [TC-028665](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L80), [TC-028666](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L81), [TC-028667](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L82), [TC-028668](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L83), [TC-028669](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L84), [TC-028671](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L85), [TC-028672](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L86), [TC-028673](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L87), [TC-028674](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L88), [TC-028675](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L89), [TC-028676](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L90), [TC-028677](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L91), [TC-028678](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L92), [TC-028679](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L93), [TC-028680](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L94), [TC-028681](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L95), [TC-028682](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L96), [TC-028683](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L97), [TC-028684](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L98), [TC-028685](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L99), [TC-028686](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L100), [TC-028688](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L101), [TC-028689](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L102), [TC-028690](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L103), [TC-028691](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L104), [TC-028692](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L105), [TC-028693](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L106), [TC-028694](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L107), [TC-028695](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L108), [TC-028696](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L109), [TC-028697](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L110), [TC-028698](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L111), [TC-028699](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L112), [TC-028700](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L113), [TC-028701](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L114), [TC-028702](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L115), [TC-028703](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L116), [TC-028704](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L117), [TC-028705](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L118), [TC-028706](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L119), [TC-028707](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L120), [TC-028708](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L121), [TC-028709](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L122), [TC-028710](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L123), [TC-028711](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L124), [TC-028712](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L125), [TC-028713](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L126), [TC-028714](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L127), [TC-028715](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L128), [TC-028716](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L129), [TC-028717](#tc-028717), [TC-028718](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L131), [TC-028719](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L132), [TC-028720](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L133), [TC-028721](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L134), [TC-028722](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L135), [TC-028723](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L136), [TC-028724](#tc-028724), [TC-028725](#tc-028725), [TC-028726](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L139), [TC-028727](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L140), [TC-028728](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L141), [TC-028729](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L142), [TC-028730](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L143), [TC-028731](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L144), [TC-028732](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L145), [TC-028734](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L146), [TC-028735](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L147), [TC-028736](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L148), [TC-028737](#tc-028737), [TC-028738](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L150), [TC-028739](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L151), [TC-028740](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L152), [TC-028741](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L153), [TC-028742](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L154), [TC-028743](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L155), [TC-028744](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L156), [TC-028745](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L157), [TC-028746](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L158), [TC-028747](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L159), [TC-028748](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L160), [TC-028749](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L161), [TC-028750](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L162), [TC-028751](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L163), [TC-028752](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L164), [TC-028753](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L165), [TC-028754](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L166), [TC-028755](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L167), [TC-028756](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L168), [TC-028757](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L169), [TC-028758](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L170), [TC-028759](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L171), [TC-028760](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L172), [TC-028761](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L173), [TC-028762](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L174), [TC-028763](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L175), [TC-028764](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L176), [TC-028765](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L177), [TC-028766](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L178), [TC-028767](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L179), [TC-028768](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L180), [TC-028769](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L181), [TC-028770](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L182), [TC-028771](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L183), [TC-028772](#tc-028772), [TC-028773](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L185), [TC-028774](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L186), [TC-028775](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L187), [TC-028776](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L188), [TC-028777](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L189), [TC-028778](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L190), [TC-028780](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L191), [TC-028781](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L192), [TC-028783](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L193), [TC-028784](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L194), [TC-028785](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L195), [TC-028786](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L196), [TC-028787](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L197), [TC-028789](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L198), [TC-028790](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L199), [TC-028791](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L200), [TC-028792](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L201), [TC-028796](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L202), [TC-028797](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L203), [TC-028798](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L204), [TC-028799](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L205), [TC-028800](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L206), [TC-028801](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L207), [TC-028802](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L208), [TC-028803](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L209), [TC-028804](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L210), [TC-028805](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L211), [TC-028806](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L212), [TC-028807](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L213), [TC-028808](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L214), [TC-028809](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L215), [TC-028810](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L216), [TC-028811](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L217), [TC-028813](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L218), [TC-028814](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L219), [TC-028815](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L220), [TC-028818](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L221), [TC-028820](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L222), [TC-028821](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L223), [TC-028822](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L224), [TC-028823](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L225), [TC-028824](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L226), [TC-028826](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L227), [TC-028827](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L228), [TC-028828](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L229), [TC-028829](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L230), [TC-028833](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L231), [TC-028834](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L232), [TC-028835](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L233), [TC-028836](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L234), [TC-028837](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L235), [TC-028838](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L236), [TC-028839](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L237), [TC-028840](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L238), [TC-028841](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L239), [TC-028842](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L240), [TC-028843](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L241), [TC-028844](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L242), [TC-028845](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L243), [TC-028846](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L244), [TC-028847](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L245), [TC-028848](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L246), [TC-028850](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L247), [TC-028851](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L248), [TC-028852](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L249), [TC-028855](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L250) and 173 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029053](#tc-029053) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-029053.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json) |
| [TC-028724](#tc-028724) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028724.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json), [TD-TC-028724.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json), [TD-TC-028724.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json) |
| [TC-028772](#tc-028772) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L184)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028772.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json), [TD-TC-028772.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json), [TD-TC-028772.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json) |
| [TC-028737](#tc-028737) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L149)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) -> declined | [TD-TC-028737.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json) |
| [TC-028717](#tc-028717) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-028717.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json), [TD-TC-028717.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json), [TD-TC-028717.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json) |
| [TC-028725](#tc-028725) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L138)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-028725.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json), [TD-TC-028725.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json) |
| [TC-028937](#tc-028937) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L316)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-028937.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json), [TD-TC-028937.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029053 | 1 | [TD-TC-029053.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-028724 | 1 | [TD-TC-028724.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562934568132814` | Declared stand-in (awaiting_client_value): Account Number |
| TC-028724 | 1 | [TD-TC-028724.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `28072016997821428810` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-028724 | 1 | [TD-TC-028724.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `1A5A6EA38D195BBA2CD102E0703252CDE629` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-028724 | 2 | [TD-TC-028724.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562934568132814` | Declared stand-in (awaiting_client_value): Account Number |
| TC-028724 | 2 | [TD-TC-028724.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2807` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-028772 | 1 | [TD-TC-028772.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567944702795322` | Declared stand-in (awaiting_client_value): Account Number |
| TC-028772 | 1 | [TD-TC-028772.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `29032015005060651610` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-028772 | 1 | [TD-TC-028772.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `65C4902B2CE4820818774D831DB6DD37BE4C` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-028772 | 2 | [TD-TC-028772.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567944702795322` | Declared stand-in (awaiting_client_value): Account Number |
| TC-028772 | 2 | [TD-TC-028772.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2903` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-028737 | 1 | [TD-TC-028737.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565118333532501` | Declared stand-in (awaiting_client_value): Account Number |
| TC-028737 | 1 | [TD-TC-028737.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3102` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-028717 | 1 | [TD-TC-028717.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568554796103330` | Declared stand-in (awaiting_client_value): Account Number |
| TC-028717 | 1 | [TD-TC-028717.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `28082015831288633010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-028717 | 1 | [TD-TC-028717.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `91DA1FB3793379E9512934D29753F64CAE7F` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-028717 | 2 | [TD-TC-028717.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568554796103330` | Declared stand-in (awaiting_client_value): Account Number |
| TC-028717 | 2 | [TD-TC-028717.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2808` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-028717 | 3 | [TD-TC-028717.step3.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568554796103330` | Declared stand-in (awaiting_client_value): Account Number |
| TC-028717 | 3 | [TD-TC-028717.step3.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2808` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-028725 | 1 | [TD-TC-028725.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567696175923209` | Declared stand-in (awaiting_client_value): Account Number |
| TC-028725 | 1 | [TD-TC-028725.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32062013298959390810` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-028725 | 1 | [TD-TC-028725.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `AA314396E71105E66AD6A9227906352A21B3` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-028937 | 1 | [TD-TC-028937.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | `5563015470937315` | Declared stand-in (awaiting_client_value): Account Number |
| + 1 more with the same kind of finding: [TC-028937](#tc-028937) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-029053.meta.json lists EncryptedPINBlockData = '05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA'.
- Declared stand-in: test_data_meta/TD-TC-028724.step1.auth-only.meta.json lists AccountNumber = '5562934568132814' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5562934568132814'.
- Declared stand-in: test_data_meta/TD-TC-028724.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '28072016997821428810' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '28072016997821428810'.
- Declared stand-in: test_data_meta/TD-TC-028724.step1.auth-only.meta.json lists EncryptedPINBlockData = '1A5A6EA38D195BBA2CD102E0703252CDE629' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '1A5A6EA38D195BBA2CD102E0703252CDE629'.
- Declared stand-in: test_data_meta/TD-TC-028724.step2.completion.meta.json lists AccountNumber = '5562934568132814' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5562934568132814'.
- Declared stand-in: test_data_meta/TD-TC-028724.step2.completion.meta.json lists CardDiscretionaryBlockData = '2807' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2807'.
- Declared stand-in: test_data_meta/TD-TC-028772.step1.auth-only.meta.json lists EncryptedPINBlockData = '65C4902B2CE4820818774D831DB6DD37BE4C' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '65C4902B2CE4820818774D831DB6DD37BE4C'.
- Declared stand-in: test_data_meta/TD-TC-028737.meta.json lists AccountNumber = '5565118333532501' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5565118333532501'.
- Declared stand-in: test_data_meta/TD-TC-028737.meta.json lists CardDiscretionaryBlockData = '3102' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3102'.
- Declared stand-in: test_data_meta/TD-TC-028717.step1.auth-only.meta.json lists EncryptedPINBlockData = '91DA1FB3793379E9512934D29753F64CAE7F' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '91DA1FB3793379E9512934D29753F64CAE7F'.
- Declared stand-in: test_data_meta/TD-TC-028717.step3.timeout-reversal.meta.json lists AccountNumber = '5568554796103330' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568554796103330'.
- Declared stand-in: test_data_meta/TD-TC-028717.step3.timeout-reversal.meta.json lists CardDiscretionaryBlockData = '2808' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2808'.
- Declared stand-in: test_data_meta/TD-TC-028725.step1.auth-only.meta.json lists EncryptedPINBlockData = 'AA314396E71105E66AD6A9227906352A21B3' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'AA314396E71105E66AD6A9227906352A21B3'.
- Declared stand-in: test_data_meta/TD-TC-028937.step1.return.meta.json lists AccountNumber = '5563015470937315' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5563015470937315'.
- Declared stand-in: test_data_meta/TD-TC-028937.step1.return.meta.json lists CardDiscretionaryBlockData = '32052017798950539610' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '32052017798950539610'.
- Declared stand-in: test_data_meta/TD-TC-028937.step1.return.meta.json lists EncryptedPINBlockData = 'AB398CB4CED77E1EDC5ACCD276AA2DF44E44' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'AB398CB4CED77E1EDC5ACCD276AA2DF44E44'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-029053](#tc-029053), step 1, `TD-TC-029053.json` (selected fields, actual then expected):**

```jsonc
// actual - line 16
"EncryptedPINBlockData": "05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA",
// expected
"EncryptedPINBlockData": "05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (24 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 24 test cases of the run with this defect (click to expand)</summary>

[TC-028689](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L102), [TC-028691](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L104), [TC-028710](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L123), [TC-028711](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L124), [TC-028715](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L128), [TC-028716](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L129), [TC-028717](#tc-028717), [TC-028718](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L131), [TC-028719](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L132), [TC-028720](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L133), [TC-028721](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L134), [TC-028724](#tc-028724), [TC-028730](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L143), [TC-028757](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L169), [TC-028758](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L170), [TC-028763](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L175), [TC-028764](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L176), [TC-028765](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L177), [TC-028766](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L178), [TC-028767](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L179), [TC-028768](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L180), [TC-028769](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L181), [TC-028772](#tc-028772), [TC-028776](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L188)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-028724](#tc-028724) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028724.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json), [TD-TC-028724.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json), [TD-TC-028724.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json) |
| [TC-028772](#tc-028772) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L184)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028772.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json), [TD-TC-028772.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json), [TD-TC-028772.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json) |
| [TC-028717](#tc-028717) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-028717.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json), [TD-TC-028717.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json), [TD-TC-028717.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-028724 | 2 | TD-TC-028724.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-028772 | 2 | TD-TC-028772.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-028717 | 2 | TD-TC-028717.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

### Expected behavior

- Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.

### Why it matters

- ATL105 says EMV data is not required on reversal transactions, but it says nothing about completions. The completion is a preauthorized Purchase/Capture (it carries the authorization's Approval Number).

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Section 10.14.2.4 Supported Transaction Types (EMV), PDF p.161 (printed 10-82): "EMV data is not required on Reversal transactions." ([ATL105 text line 7663](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7663))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

<a id="d10"></a>

## Defect 10: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (48 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 48 test cases of the run with this defect (click to expand)</summary>

[TC-028598](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L17), [TC-028599](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L18), [TC-028616](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L34), [TC-028617](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L35), [TC-028634](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L51), [TC-028635](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L52), [TC-028651](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L67), [TC-028652](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L68), [TC-028668](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L83), [TC-028669](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L84), [TC-028685](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L99), [TC-028686](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L100), [TC-028723](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L136), [TC-028724](#tc-028724), [TC-028725](#tc-028725), [TC-028771](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L183), [TC-028772](#tc-028772), [TC-028773](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L185), [TC-028809](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L215), [TC-028810](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L216), [TC-028811](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L217), [TC-028846](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L244), [TC-028847](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L245), [TC-028848](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L246), [TC-028883](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L273), [TC-028884](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L274), [TC-028885](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L275), [TC-028920](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L302), [TC-028921](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L303), [TC-028922](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L304), [TC-028936](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L315), [TC-028937](#tc-028937), [TC-028945](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L323), [TC-028946](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L324), [TC-028954](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L331), [TC-028955](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L332), [TC-028962](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L338), [TC-028963](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L339), [TC-028970](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L345), [TC-028971](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L346), [TC-028978](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L352), [TC-028979](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L353), [TC-028982](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L355), [TC-028986](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L358), [TC-028990](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L361), [TC-028993](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L363), [TC-028996](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L365), [TC-028999](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L367)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-028724](#tc-028724) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028724.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json), [TD-TC-028724.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json), [TD-TC-028724.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json) |
| [TC-028772](#tc-028772) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L184)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028772.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json), [TD-TC-028772.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json), [TD-TC-028772.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json) |
| [TC-028725](#tc-028725) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L138)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-028725.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json), [TD-TC-028725.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json) |
| [TC-028937](#tc-028937) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L316)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-028937.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json), [TD-TC-028937.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-028724 | 3 | [TD-TC-028724.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5) → `Totals Data Segment` | `8SB0KF0F, N1SWQMYX, 4WLV7NHR` | The device version fields of the Totals Request are generated values |
| TC-028772 | 3 | [TD-TC-028772.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json#L5) → `Totals Data Segment` | `GSKQAWR1, 37XQO149, ZKZVY7YY` | The device version fields of the Totals Request are generated values |
| TC-028725 | 2 | [TD-TC-028725.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json#L5) → `Totals Data Segment` | `E7G9QF08, X9037H31, 3EM0W0YB` | The device version fields of the Totals Request are generated values |
| TC-028937 | 2 | [TD-TC-028937.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json#L5) → `Totals Data Segment` | `MSBO57QN, KQJT5AB1, G8W1E4N0` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-028724](#tc-028724), step 3, `TD-TC-028724.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d11"></a>

## Defect 11: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (6 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-028724](#tc-028724), [TC-028772](#tc-028772), [TC-028810](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L216), [TC-028847](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L245), [TC-028884](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L274), [TC-028921](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L303)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-028724](#tc-028724) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028724.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json), [TD-TC-028724.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json), [TD-TC-028724.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json) |
| [TC-028772](#tc-028772) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L184)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-028772.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json), [TD-TC-028772.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json), [TD-TC-028772.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-028724 | 3 | [TD-TC-028724.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |
| TC-028772 | 3 | [TD-TC-028772.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the DB bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-028724](#tc-028724), step 3, `TD-TC-028724.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d12"></a>

## Defect 12: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (149 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 149 test cases of the run with this defect (click to expand)</summary>

[TC-028582](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L1), [TC-028583](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L2), [TC-028591](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L10), [TC-028592](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L11), [TC-028593](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L12), [TC-028595](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L14), [TC-028596](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L15), [TC-028597](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L16), [TC-028598](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L17), [TC-028609](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L27), [TC-028610](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L28), [TC-028611](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L29), [TC-028613](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L31), [TC-028614](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L32), [TC-028615](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L33), [TC-028616](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L34), [TC-028627](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L44), [TC-028628](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L45), [TC-028629](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L46), [TC-028631](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L48), [TC-028632](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L49), [TC-028633](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L50), [TC-028634](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L51), [TC-028644](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L60), [TC-028645](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L61), [TC-028646](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L62), [TC-028648](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L64), [TC-028649](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L65), [TC-028650](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L66), [TC-028651](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L67), [TC-028661](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L76), [TC-028662](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L77), [TC-028663](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L78), [TC-028665](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L80), [TC-028666](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L81), [TC-028667](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L82), [TC-028668](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L83), [TC-028678](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L92), [TC-028679](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L93), [TC-028680](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L94), [TC-028682](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L96), [TC-028683](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L97), [TC-028684](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L98), [TC-028685](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L99), [TC-028688](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L101), [TC-028690](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L103), [TC-028714](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L127), [TC-028716](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L129), [TC-028717](#tc-028717), [TC-028722](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L135), [TC-028723](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L136), [TC-028738](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L150), [TC-028762](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L174), [TC-028764](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L176), [TC-028765](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L177), [TC-028770](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L182), [TC-028771](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L183), [TC-028802](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L208), [TC-028804](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L210), [TC-028805](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L211), [TC-028808](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L214), [TC-028809](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L215), [TC-028839](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L237), [TC-028841](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L239), [TC-028842](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L240), [TC-028845](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L243), [TC-028846](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L244), [TC-028876](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L266), [TC-028878](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L268), [TC-028879](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L269), [TC-028882](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L272), [TC-028883](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L273), [TC-028913](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L295), [TC-028915](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L297), [TC-028916](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L298), [TC-028919](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L301), [TC-028920](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L302), [TC-028929](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L308), [TC-028930](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L309), [TC-028931](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L310), [TC-028932](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L311), [TC-028933](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L312), [TC-028934](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L313), [TC-028935](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L314), [TC-028936](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L315), [TC-028937](#tc-028937), [TC-028938](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L317), [TC-028940](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L318), [TC-028941](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L319), [TC-028942](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L320), [TC-028943](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L321), [TC-028944](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L322), [TC-028945](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L323), [TC-028946](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L324), [TC-028947](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L325), [TC-028949](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L326), [TC-028950](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L327), [TC-028951](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L328), [TC-028952](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L329), [TC-028953](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L330), [TC-028954](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L331), [TC-028955](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L332), [TC-028957](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L333), [TC-028958](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L334), [TC-028959](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L335), [TC-028960](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L336), [TC-028961](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L337), [TC-028962](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L338), [TC-028963](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L339), [TC-028965](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L340), [TC-028966](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L341), [TC-028967](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L342), [TC-028968](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L343), [TC-028969](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L344), [TC-028970](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L345), [TC-028971](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L346), [TC-028973](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L347), [TC-028974](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L348), [TC-028975](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L349), [TC-028976](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L350), [TC-028977](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L351), [TC-028978](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L352), [TC-028979](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L353), [TC-028981](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L354), [TC-028982](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L355), [TC-028983](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L356), [TC-028985](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L357), [TC-028986](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L358), [TC-028987](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L359), [TC-028989](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L360), [TC-028990](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L361), [TC-028992](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L362), [TC-028993](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L363), [TC-028995](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L364), [TC-028996](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L365), [TC-028998](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L366), [TC-028999](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L367), [TC-029014](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L381), [TC-029016](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L383), [TC-029018](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L385), [TC-029020](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L387), [TC-029022](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L389), [TC-029024](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L391), [TC-029039](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L400), [TC-029040](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L401), [TC-029041](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L402), [TC-029042](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L403), [TC-029043](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L404), [TC-029044](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L405)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-028717](#tc-028717) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-028717.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json), [TD-TC-028717.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json), [TD-TC-028717.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json) |
| [TC-028937](#tc-028937) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L316)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-028937.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json), [TD-TC-028937.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-028717 | - | test case record [test_cases.jsonl line 130](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130) → `expected_response.response_code (step 3)` | `expected_response.response_code (step 3)` = `null` | The test case accepts several Response Codes instead of one |
| TC-028937 | - | test case record [test_cases.jsonl line 316](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L316) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
- State the expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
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

[TC-028937](#tc-028937), [TC-028946](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L324), [TC-028955](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L332), [TC-028963](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L339), [TC-028971](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L346), [TC-028979](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L353)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-028937](#tc-028937) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L316)) | `requires_review` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-028937.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json), [TD-TC-028937.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-028937 | 2 | [TD-TC-028937.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-028937](#tc-028937), step 2, `TD-TC-028937.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d14"></a>

## Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 1 shown (34 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 34 test cases of the run with this defect (click to expand)</summary>

[TC-028693](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L106), [TC-028700](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L113), [TC-028701](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L114), [TC-028707](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L120), [TC-028712](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L125), [TC-028740](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L152), [TC-028747](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L159), [TC-028748](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L160), [TC-028754](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L166), [TC-028759](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L171), [TC-028781](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L192), [TC-028789](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L198), [TC-028800](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L206), [TC-028818](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L221), [TC-028826](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L227), [TC-028837](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L235), [TC-028855](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L250), [TC-028863](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L256), [TC-028874](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L264), [TC-028892](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L279), [TC-028900](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L285), [TC-028911](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L293), [TC-029051](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L412), [TC-029053](#tc-029053), [TC-029054](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L414), [TC-029055](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L415), [TC-029056](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L416), [TC-029058](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L418), [TC-029059](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L419), [TC-029060](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L420), [TC-029061](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L421), [TC-029064](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L422), [TC-029065](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L423), [TC-029066](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L424)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029053](#tc-029053) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413)) | `needs_client_input` | BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-029053.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029053 | - | test case record [test_cases.jsonl line 413](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |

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
| Intended violation of a negative test (correct) | Account Number is not valid | [TC-029053](#tc-029053) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-029053.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit.`). |
| Information | Join Account Number and expiry with '=' in the wire message | [TC-028724](#tc-028724), [TC-028772](#tc-028772), [TC-028737](#tc-028737), [TC-028717](#tc-028717) | `5562934568132814 / 2807` | [TD-TC-028724.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json#L14), [TD-TC-028724.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562934568132814=2807. No change in the test data. |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-028737](#tc-028737) | `(empty)` | [TD-TC-028737.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-029057](#tc-029057) | `(absent)` | TD-TC-029057.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-029053"></a>

### TC-029053 (BR40_TS20_TC1) - Account Number one byte over its documented maximum length (24)

**Test name:** BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined. **What the test does:** step 1 sends `E011` (Balance Inquiry), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 413](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413) · **Every field against ATL105:** [Result_MD_Folder/TC-029053.md](Result_MD_Folder/TC-029053.md) · **Step-by-step guide:** [TC-029053-Manual-Validation.md](Manual%20Validation/TC-029053-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | The card data is empty (Card Discretionary Block Data) | Test data defect | `(empty)` | [TD-TC-029053.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Maestro Direct Debit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 413](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-029053.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=BBB37E78823B1AFA, 9F36=1F8D, 9F37=80E096C2, 95=8000008000` | [TD-TC-029053.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 420300` | [TD-TC-029053.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-029053.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA` | [TD-TC-029053.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Account Number is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-029053.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit.`). |

<details><summary>Test data - actual, step 1: TD-TC-029053.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "109",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "011"
      },
      "AccountNumber": "AAAAAAAAAAAAAAAAAAAAAAAAA",
      "CardDiscretionaryBlockData": "",
      "EncryptedPINBlockData": "05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "290531",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601159C01319F02060000000000009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BBB37E78823B1AFA9F2701809F3303E0F0C89F34034203009F3501229F36021F8D9F370480E096C29F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-029053.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "109",  // I-01: recalculate: 096 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "011"
      },
      "AccountNumber": "AAAAAAAAAAAAAAAAAAAAAAAAA",  // N-01: different from step None ('A value that meets: Up to 24 characters; valid check digit.') on purpose - the rule this negative test breaks; keep
      "CardDiscretionaryBlockData": "",  // D-09: Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Maestro Direct Debit test card. Until the card
      "EncryptedPINBlockData": "05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "290531",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601159C01319F02060000000000009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BBB37E78823B1AFA9F2701809F3303E0F0C89F34034203009F3501229F36021F8D9F370480E096C29F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-028724"></a>

### TC-028724 (BR40_TS7_TC38) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 137](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137) · **Every field against ATL105:** [Result_MD_Folder/TC-028724.md](Result_MD_Folder/TC-028724.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-028724.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-028724.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=527C3635F715F698, 9F36=747D, 9F37=7ABF49E6, 95=8000008000` | [TD-TC-028724.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `8SB0KF0F, N1SWQMYX, 4WLV7NHR` | [TD-TC-028724.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-028724.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L9), [TD-TC-028724.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562934568132814` | [TD-TC-028724.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28072016997821428810` | [TD-TC-028724.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `1A5A6EA38D195BBA2CD102E0703252CDE629` | [TD-TC-028724.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562934568132814` | [TD-TC-028724.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2807` | [TD-TC-028724.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-028724.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-028724.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5562934568132814 / 2807` | [TD-TC-028724.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json#L14), [TD-TC-028724.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562934568132814=2807. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-028724.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5562934568132814",
      "CardDiscretionaryBlockData": "28072016997821428810",
      "EncryptedPINBlockData": "1A5A6EA38D195BBA2CD102E0703252CDE629",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287241",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608527C3635F715F6989F2701809F3303E0F0C89F34034203009F3501229F3602747D9F37047ABF49E69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-028724.step1.auth-only.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5562934568132814",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28072016997821428810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "1A5A6EA38D195BBA2CD102E0703252CDE629",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287241",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608527C3635F715F6989F2701809F3303E0F0C89F34034203009F3501229F3602747D9F37047ABF49E69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-028724.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5562934568132814",
      "CardDiscretionaryBlockData": "2807",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287241",
      "ApprovalNumber": "57GXJY",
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

<details open><summary>Test data - expected, step 2: TD-TC-028724.step2.completion.json (changed lines end with //)</summary>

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
        "CardType": "011"
      },
      "AccountNumber": "5562934568132814",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2807",  // INFO: the wire message sends AccountNumber '=' this value: 5562934568132814=2807; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287241",
      "ApprovalNumber": "57GXJY",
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

<details><summary>Test data - actual, step 3: TD-TC-028724.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "8SB0KF0F",
      "SoftwareVersion": "N1SWQMYX",
      "FirmwareVersion": "4WLV7NHR",
      "SequenceNumber": "287242",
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

<details open><summary>Test data - expected, step 3: TD-TC-028724.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "8SB0KF0F",
      "SoftwareVersion": "N1SWQMYX",
      "FirmwareVersion": "4WLV7NHR",
      "SequenceNumber": "287242",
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

<a id="tc-028772"></a>

### TC-028772 (BR40_TS8_TC34) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 184](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L184) · **Every field against ATL105:** [Result_MD_Folder/TC-028772.md](Result_MD_Folder/TC-028772.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-028772.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-028772.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=7997AFE679527696, 9F36=04D2, 9F37=98D8EBDA, 95=8000008000` | [TD-TC-028772.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 420300` | [TD-TC-028772.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `GSKQAWR1, 37XQO149, ZKZVY7YY` | [TD-TC-028772.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-028772.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L9), [TD-TC-028772.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567944702795322` | [TD-TC-028772.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29032015005060651610` | [TD-TC-028772.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `65C4902B2CE4820818774D831DB6DD37BE4C` | [TD-TC-028772.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567944702795322` | [TD-TC-028772.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2903` | [TD-TC-028772.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-028772.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-028772.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567944702795322 / 2903` | [TD-TC-028772.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json#L14), [TD-TC-028772.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567944702795322=2903. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-028772.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5567944702795322",
      "CardDiscretionaryBlockData": "29032015005060651610",
      "EncryptedPINBlockData": "65C4902B2CE4820818774D831DB6DD37BE4C",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287721",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601049C01009F02060000000015009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087997AFE6795276969F2701809F3303E0F0C89F34034203009F3501229F360204D29F370498D8EBDA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-028772.step1.auth-only.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5567944702795322",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29032015005060651610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "65C4902B2CE4820818774D831DB6DD37BE4C",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287721",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601049C01009F02060000000015009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087997AFE6795276969F2701809F3303E0F0C89F34034203009F3501229F360204D29F370498D8EBDA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-028772.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5567944702795322",
      "CardDiscretionaryBlockData": "2903",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287721",
      "ApprovalNumber": "G70RTV",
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

<details open><summary>Test data - expected, step 2: TD-TC-028772.step2.completion.json (changed lines end with //)</summary>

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
        "CardType": "011"
      },
      "AccountNumber": "5567944702795322",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2903",  // INFO: the wire message sends AccountNumber '=' this value: 5567944702795322=2903; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287721",
      "ApprovalNumber": "G70RTV",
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

<details><summary>Test data - actual, step 3: TD-TC-028772.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "GSKQAWR1",
      "SoftwareVersion": "37XQO149",
      "FirmwareVersion": "ZKZVY7YY",
      "SequenceNumber": "287722",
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

<details open><summary>Test data - expected, step 3: TD-TC-028772.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "GSKQAWR1",
      "SoftwareVersion": "37XQO149",
      "FirmwareVersion": "ZKZVY7YY",
      "SequenceNumber": "287722",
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

<a id="tc-028737"></a>

### TC-028737 (BR40_TS7_TC50) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C011` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 149](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L149) · **Every field against ATL105:** [Result_MD_Folder/TC-028737.md](Result_MD_Folder/TC-028737.md) · **Step-by-step guide:** [TC-028737-Manual-Validation.md](Manual%20Validation/TC-028737-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 149](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L149) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-028737.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565118333532501` | [TD-TC-028737.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3102` | [TD-TC-028737.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-028737.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565118333532501 / 3102` | [TD-TC-028737.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json#L14), [TD-TC-028737.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565118333532501=3102. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-028737.json (click to expand)</summary>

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
      "AccountNumber": "5565118333532501",
      "CardDiscretionaryBlockData": "3102",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287371",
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

<details open><summary>Test data - expected, step 1: TD-TC-028737.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "C",
        "CardType": "011"
      },
      "AccountNumber": "5565118333532501",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3102",  // INFO: the wire message sends AccountNumber '=' this value: 5565118333532501=3102; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287371",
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

<a id="tc-028717"></a>

### TC-028717 (BR40_TS7_TC31) - Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal

**Test name:** BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code no response; step 3 sends `Z011` (Time-out Reversal), expected Response Code 0/2/3/4/5/6/7/8/9/B/C/D/E/F/G/H/J/K/L/N/O/S/T/U/V/W/X/Y.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 130](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130) · **Every field against ATL105:** [Result_MD_Folder/TC-028717.md](Result_MD_Folder/TC-028717.md) · **Step-by-step guide:** [TC-028717-Manual-Validation.md](Manual%20Validation/TC-028717-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | A Time-out Reversal is sent for a debit Completion | Test data defect | `Z (Time-out Reversal)` | [TD-TC-028717.step3.timeout-reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L10) → `Standard Message Data Segment → PromptCode` | Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be handled. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 3)` = `null` | test case record [test_cases.jsonl line 130](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130) → `expected_response.response_code (step 3)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-028717.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=F09F19D28E0E5D83, 9F36=DBCB, 9F37=E57F2C76, 95=8000008000` | [TD-TC-028717.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-028717.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L9), [TD-TC-028717.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json#L9), [TD-TC-028717.step3.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568554796103330` | [TD-TC-028717.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28082015831288633010` | [TD-TC-028717.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `91DA1FB3793379E9512934D29753F64CAE7F` | [TD-TC-028717.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568554796103330` | [TD-TC-028717.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2808` | [TD-TC-028717.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568554796103330` | [TD-TC-028717.step3.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2808` | [TD-TC-028717.step3.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-028717.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568554796103330 / 2808` | [TD-TC-028717.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json#L14), [TD-TC-028717.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568554796103330=2808. No change in the test data. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568554796103330 / 2808` | [TD-TC-028717.step3.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L14), [TD-TC-028717.step3.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568554796103330=2808. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-028717.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5568554796103330",
      "CardDiscretionaryBlockData": "28082015831288633010",
      "EncryptedPINBlockData": "91DA1FB3793379E9512934D29753F64CAE7F",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287171",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601059C01009F02060000000015009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F09F19D28E0E5D839F2701809F3303E0F0C89F34034203009F3501229F3602DBCB9F3704E57F2C769F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-028717.step1.auth-only.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5568554796103330",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28082015831288633010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "91DA1FB3793379E9512934D29753F64CAE7F",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287171",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601059C01009F02060000000015009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F09F19D28E0E5D839F2701809F3303E0F0C89F34034203009F3501229F3602DBCB9F3704E57F2C769F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-028717.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5568554796103330",
      "CardDiscretionaryBlockData": "2808",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287171",
      "ApprovalNumber": "WL3Y5B",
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

<details open><summary>Test data - expected, step 2: TD-TC-028717.step2.completion.json (changed lines end with //)</summary>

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
        "CardType": "011"
      },
      "AccountNumber": "5568554796103330",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2808",  // INFO: the wire message sends AccountNumber '=' this value: 5568554796103330=2808; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287171",
      "ApprovalNumber": "WL3Y5B",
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

<details><summary>Test data - actual, step 3: TD-TC-028717.step3.timeout-reversal.json (click to expand)</summary>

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
        "CardType": "011"
      },
      "AccountNumber": "5568554796103330",
      "CardDiscretionaryBlockData": "2808",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287171",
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

<details open><summary>Test data - expected, step 3: TD-TC-028717.step3.timeout-reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be han
        "TransactionType": "Z",
        "CardType": "011"
      },
      "AccountNumber": "5568554796103330",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2808",  // INFO: the wire message sends AccountNumber '=' this value: 5568554796103330=2808; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287171",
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

<a id="tc-028725"></a>

### TC-028725 (BR40_TS7_TC39) - Running total / state: Authorization Only approved -> Totals Request

**Test name:** BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 138](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L138) · **Every field against ATL105:** [Result_MD_Folder/TC-028725.md](Result_MD_Folder/TC-028725.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Card Label (Totals) is not valid | Test data defect | `AO  ` | [TD-TC-028725.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00000000` | [TD-TC-028725.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json#L5) → `Totals Data Segment` | Leave out the AO bucket and send Grand Total 00000000 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-028725.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=943FDE22EBEA0B45, 9F36=5C4A, 9F37=53C575C7, 95=8000008000` | [TD-TC-028725.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `E7G9QF08, X9037H31, 3EM0W0YB` | [TD-TC-028725.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-028725.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567696175923209` | [TD-TC-028725.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32062013298959390810` | [TD-TC-028725.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `AA314396E71105E66AD6A9227906352A21B3` | [TD-TC-028725.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-028725.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5567696175923209",
      "CardDiscretionaryBlockData": "32062013298959390810",
      "EncryptedPINBlockData": "AA314396E71105E66AD6A9227906352A21B3",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287251",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608943FDE22EBEA0B459F2701809F3303E0F0C89F34034203009F3501229F36025C4A9F370453C575C79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-028725.step1.auth-only.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5567696175923209",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32062013298959390810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "AA314396E71105E66AD6A9227906352A21B3",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "287251",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608943FDE22EBEA0B459F2701809F3303E0F0C89F34034203009F3501229F36025C4A9F370453C575C79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-028725.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "E7G9QF08",
      "SoftwareVersion": "X9037H31",
      "FirmwareVersion": "3EM0W0YB",
      "SequenceNumber": "287252",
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

<details open><summary>Test data - expected, step 2: TD-TC-028725.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "E7G9QF08",
      "SoftwareVersion": "X9037H31",
      "FirmwareVersion": "3EM0W0YB",
      "SequenceNumber": "287252",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "AO  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-029057"></a>

### TC-029057 (BR40_TS2_TC1) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 417](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L417) · **Every field against ATL105:** [Result_MD_Folder/TC-029057.md](Result_MD_Folder/TC-029057.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-029057.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029057.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-029057.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-029057.json (click to expand)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601019C01009F02060000000000009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AA98D9422BAD39839F2701809F3303E0F0C89F34034203009F3501229F36028E0B9F3704C9FC032C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-029057.json (changed lines end with //)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601019C01009F02060000000000009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AA98D9422BAD39839F2701809F3303E0F0C89F34034203009F3501229F36028E0B9F3704C9FC032C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-028937"></a>

### TC-028937 (BR40_TS13_TC10) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7011` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 316](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L316) · **Every field against ATL105:** [Result_MD_Folder/TC-028937.md](Result_MD_Folder/TC-028937.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 316](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L316) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-028937.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=519B74D6DF3EC6A4, 9F36=BDF4, 9F37=F846CFA8, 95=8000008000` | [TD-TC-028937.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `MSBO57QN, KQJT5AB1, G8W1E4N0` | [TD-TC-028937.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-028937.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563015470937315` | [TD-TC-028937.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32052017798950539610` | [TD-TC-028937.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `AB398CB4CED77E1EDC5ACCD276AA2DF44E44` | [TD-TC-028937.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-028937.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-028937.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5563015470937315",
      "CardDiscretionaryBlockData": "32052017798950539610",
      "EncryptedPINBlockData": "AB398CB4CED77E1EDC5ACCD276AA2DF44E44",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "289371",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601149C01209F02060000000015009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608519B74D6DF3EC6A49F2701809F3303E0F0C89F34034203009F3501229F3602BDF49F3704F846CFA89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-028937.step1.return.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "011"
      },
      "AccountNumber": "5563015470937315",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32052017798950539610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "AB398CB4CED77E1EDC5ACCD276AA2DF44E44",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "289371",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601149C01209F02060000000015009F03060000000000009F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608519B74D6DF3EC6A49F2701809F3303E0F0C89F34034203009F3501229F3602BDF49F3704F846CFA89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-028937.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "MSBO57QN",
      "SoftwareVersion": "KQJT5AB1",
      "FirmwareVersion": "G8W1E4N0",
      "SequenceNumber": "289372",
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

<details open><summary>Test data - expected, step 2: TD-TC-028937.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "MSBO57QN",
      "SoftwareVersion": "KQJT5AB1",
      "FirmwareVersion": "G8W1E4N0",
      "SequenceNumber": "289372",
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

## How to demonstrate the defects during the BA discussion

1. **Other negative tests that break a second rule besides the one under test** - open [TC-029053](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413) and read the test name and objective, then open [TD-TC-029053.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `(empty)`; expected: Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Maestro Direct Debit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.
2. **Totals Request does not match the transactions of the flow** - open [TC-028724](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137) and read the test name and objective, then open [TD-TC-028724.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
3. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-028737](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L149) and read the test name and objective, then open test case record [test_cases.jsonl line 149](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L149) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-029053](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413) and read the test name and objective, then open [TD-TC-029053.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-028717](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130) and read the test name and objective, then open [TD-TC-028717.step3.timeout-reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json#L10) → `Standard Message Data Segment → PromptCode`: actual `Z (Time-out Reversal)`; expected: Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be handled.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-029057](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L417) and read the test name and objective, then open [TD-TC-029057.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029057.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **EMV chip data is generated, not captured from a card or simulator** - open [TC-029053](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413) and read the test name and objective, then open [TD-TC-029053.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-029053](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413) and read the test name and objective, then open [TD-TC-029053.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData`: actual `05C5E4F09FC9F33BDF8FBDCEB76B65C52BFA`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Other points to confirm** - open [TC-028724](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137) and read the test name and objective, then open TD-TC-028724.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
10. **Totals Request device versions are generated placeholders** - open [TC-028724](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137) and read the test name and objective, then open [TD-TC-028724.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5) → `Totals Data Segment`: actual `8SB0KF0F, N1SWQMYX, 4WLV7NHR`; expected: Use the versions of the certified device that runs the test.
11. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-028724](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L137) and read the test name and objective, then open [TD-TC-028724.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json#L5) → `Totals Data Segment`: actual `DB  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-028717](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130) and read the test name and objective, then open test case record [test_cases.jsonl line 130](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L130) → `expected_response.response_code (step 3)`: actual `expected_response.response_code (step 3)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-028937](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L316) and read the test name and objective, then open [TD-TC-028937.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-029053](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413) and read the test name and objective, then open test case record [test_cases.jsonl line 413](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl#L413) → `spec_basis[1]`: actual `spec_basis[1]` = `p.363: "Account Number: ANS max 24"`; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**14 defects in 8 of the 8 test cases; 5 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 1 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Other negative tests that break a second rule besides the one under test - 1 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 3 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 7 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 2 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (6); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (7); Other points to confirm (3); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (2); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (1).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 1 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 18 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 1 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 421 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 12 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 33 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 175 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 149 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 423 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 48 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-05 | Other points to confirm | 24 | - | - | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 6 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 6 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 33 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (681), 105 (48), 111 (682), 130 (176). Appendix I tables sent in Segment 111: 003 (8), 005 (682), 006 (6), 007 (6), 009 (6), 012 (6), 014 (6), 018 (6), 028 (4), 029 (4), 030 (181), 031 (682), 032 (7), 040 (6), 041 (6), 042 (6), 049 (4), 055 (6), 060 (6), 072 (4), 082 (6).

15 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [updated in v2026-5]: "Visa Fleet EMV 2.0 or MasterCard Enhanced Fleet EMV + I-049/18 = 2/3 + network returns → Table 034 (≤32); I-049/18 = 0/1 or absent → not returned (updated v2026-5) pK-26" - about info table I-049
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [updated in v2026-5]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent (updated v2026-5) pK-31" - about info table I-049
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y; ≤95; Moneris ≤15 (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [new in v2026-5]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request; length 001; value ∈ {1 Issuer never approves, 2 cannot approve at this time, 3 data quality/revalidate} (new v2026-5) pK-33–pK-34" - about info table I-049
- **ADDINFO-RULE-057** (compendium p.264; spec pK-30, pI-78–pI-79) [new in v2026-5]: "Table 038 received → merchant retains TLID and sends it in I-072 on subsequent MasterCard/Maestro txns (new v2026-5) pK-30, pI-78–pI-79" - about info table I-072
- **VARINFO-RULE-184** (compendium p.262; spec pI-78–pI-79) [new in v2026-5]: "Subsequent MasterCard/Maestro txn whose original response contained K-038 → Table 072 carries the retained TLID (ans, ≤22, special characters allowed) (new v2026-5) pI-78–pI-79" - about info table I-072
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [new in v2026-5]: "Discover Original/Estimated Auth and all subsequent txns (Incremental Auths, partial/full reversals, IA completions) → Table 082 Terminal Transaction Number (length 004) mandatory (new v2026-5) pI-87–pI-88" - about info table I-082
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `maestro_direct_debit:main:20261130-171117-6a045c` - 27 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: NEEDS_SME 13 · COMPLIANT 7 · CONFIRMED 4 · REJECTED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `da342c19` | **COMPLIANT** | TC-028582 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json and its sidecar. The test case is a Purchase/Capture (returns Transaction Link Identifier) -> Purchase Reversal sending Table 072 Transaction Link Identifier (BR40_TS1_TC3), not an Incremental Authorization s | copilot |
| 2 | `c74bd340` | **COMPLIANT** | TC-028582 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `adc19c89` | **NEEDS_SME** | TC-028582 | NONE | Request I-049/18; response K-034 | `I-049=221Y; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A3: Opened TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 4 | `dac08d07` | **NEEDS_SME** | TC-028582 | NONE | Request I-049/22; response K-038 | `I-049=221Y; gating sub-table 22 present; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A4: Opened TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json and its sidecar. The request carries Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 5 | `4f78d27d` | **NEEDS_SME** | TC-028582 | NONE | Request I-049/26; response K-039 | `I-049=221Y; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A5: Opened TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 6 | `201ef65a` | **NEEDS_SME** | TC-028582 | NONE | Request I-049/25; response K-044 | `I-049=221Y; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A6: Opened TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 7 | `6873a5d6` | **NEEDS_SME** | TC-028582 | NONE | Request I-049/27; response K-045 | `I-049=221Y; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A7: Opened TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `17502d36` | **NEEDS_SME** | TC-028582 | NONE | Request I-049/28; response K-046 | `I-049=221Y; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A8: Opened TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `ac3bbf22` | **NEEDS_SME** | TC-028582 | NONE | Request I-049/30; response K-047 | `I-049=221Y; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A9: Opened TD-TC-028582.step1.purchase.json, TD-TC-028582.step2.reversal.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `2bf95ef4` | **COMPLIANT** | TC-028582 | NONE | Step 2 Segment 111 -> Table 072 | `5GTJF7MQILJ4UAOJ3HYJ5E (22 characters); runtime_link to the step 1 response` | Retain the original response TLID in the subsequent request | ADDINFO-RULE-057 | high | Worklist main A10: Opened TD-TC-028582.step1.purchase.json and TD-TC-028582.step2.reversal.json with both sidecars. Step 1 requests I-049/22=Y; step 2 carries a 22-character Table 072 and the sidecar links it to the step 1 response. This checks the declared wiring, not an executed host response. | copilot |
| 11 | `2e2e986d` | **COMPLIANT** | TC-028582 | NONE | Step 2 Segment 111 -> Table 072 | `5GTJF7MQILJ4UAOJ3HYJ5E (22 characters); runtime_link to the step 1 response` | Retain the original response TLID in the subsequent request | VARINFO-RULE-184 | high | Worklist main A11: Opened TD-TC-028582.step1.purchase.json and TD-TC-028582.step2.reversal.json with both sidecars. Step 1 requests I-049/22=Y; step 2 carries a 22-character Table 072 and the sidecar links it to the step 1 response. This checks the declared wiring, not an executed host response. | copilot |
| 12 | `48cad644` | **COMPLIANT** | TC-028590 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 9070` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A12: Opened TD-TC-028590.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR40_TS1_TC11) request sends Table 082 with length 004 (9070, an awaited client value). The mandate is for Discover only; the Maestro Direct Debit request carries the tabl | copilot |
| 13 | `ab3182b5` | **NEEDS_SME** | TC-028590 | NONE | Segment 111 -> Table 082 | `9070; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A13: Opened TD-TC-028590.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 14 | `47c08492` | **COMPLIANT** | TC-028590 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 9070` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A14: Opened TD-TC-028590.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the Maestro Direct Debit request sends it anyway, so its presence cannot break the rule. | copilot |
| 15 | `16597a6c` | **COMPLIANT** | TC-028713 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A15: Opened TD-TC-028713.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 16 | `a8b4836e` | **NEEDS_SME** | TC-029053 | D-09 (CARD_DATA_MISSING) | Segment 100 -> CardDiscretionaryBlockData | `(empty); Table 005=071` | BUYPASS-confirmed card data for a chip-read balance inquiry whose Account Number is deliberately oversized | - | medium | Worklist main C1: Opened TD-TC-029053.json and its sidecar. The negative objective is 'Account Number one byte over its documented maximum length (24)'; the empty Card Discretionary Block Data would be a second violation only if a chip-read request must carry card data in Element 12, which the compe | copilot |
| 17 | `4d9c1d89` | **CONFIRMED** | TC-028724 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `DB count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 18 | `ae676d7c` | **REJECTED** | TC-028737 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Maestro Direct Debit card (transaction not supported) -` | Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction | - | high | Worklist main C3: Opened TD-TC-028737.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Maestro Direct Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 19 | `ad7b2f31` | **CONFIRMED** | TC-028717 | D-11 (DEBIT_COMPLETION_TOR) | Step 3 Segment 100 -> PromptCode | `Z011 (Time-out Reversal of the step 2 debit Completion)` | No Time-out Reversal of a debit Completion (reverse the Authorization Only, or change the flow) | - | high | Worklist main C4: Opened TD-TC-028717.step1.auth-only.json, TD-TC-028717.step2.completion.json, TD-TC-028717.step3.timeout-reversal.json and their sidecars: an Authorization Only, its debit Completion and then a Time-out Reversal of that Completion. The debit section of ATL105 states that this is no | copilot |
| 20 | `ccf32a8a` | **REJECTED** | TC-029057 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C5: Opened TD-TC-029057.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 21 | `06a68a26` | **NEEDS_SME** | TC-028717 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-028717.step1.auth-only | copilot |
| 22 | `d6ef589c` | **NEEDS_SME** | TC-028717 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C7: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-028717.step1.auth-only.json, TD-TC-028717.step2.completi | copilot |
| 23 | `3d0b6f7d` | **NEEDS_SME** | TC-028724 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `DB  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C8: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-028724.step1.aut | copilot |
| 24 | `6041bd2e` | **NEEDS_SME** | TC-028937 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C9: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-028937.step1.return.json, TD-TC-028937.step2.totals.json. | copilot |
| 25 | `13f3b314` | **CONFIRMED** | TC-028582 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560854323293366` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-028582.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 26 | `5207bc23` | **CONFIRMED** | TC-028585 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560884569557422` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-028585.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 27 | `b5fcfeee` | **REJECTED** | TC-028725 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'AO'` | 'AO' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P5 (FIELD_105_13, not in the worklist): opened TD-TC-028725.step1.auth-only.json, TD-TC-028725.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The valida | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 2]: "carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 3]: "I-049/18 = 0/1 or absent → not returned"
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [result 4]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 5]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [result 6]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 7]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [result 8]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y"
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [result 9]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request"
- **ADDINFO-RULE-057** (compendium p.264; spec pK-30, pI-78–pI-79) [result 10]: "merchant retains TLID and sends it in I-072 on subsequent MasterCard/Maestro txns"
- **VARINFO-RULE-184** (compendium p.262; spec pI-78–pI-79) [result 11]: "Table 072 carries the retained TLID (ans, ≤22, special characters allowed)"
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [result 12]: "Table 082 Terminal Transaction Number (length 004) mandatory"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 13]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 14]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 15]: "Table 032 sub-table 11 → Reserved"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 17]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.95** [result 18]: "The following point-of-sale transactions are supported for debit card processing:"
- **ATL105 2026-3, PDF p.95** [result 19]: "Time-out Reversal for debit Completion transaction is not supported."
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 23]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 24]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.69** [result 27]: "AO Authorization only"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,532 files with their SHA-256; 1,532 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_cases/test_cases.jsonl) | `1d468ef75dc834fa…` | yes |
| [test_data/TD-TC-029053.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029053.json) | `90a7cd2bf2c04c68…` | yes |
| [test_data/TD-TC-028724.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step1.auth-only.json) | `67d864781d222213…` | yes |
| [test_data/TD-TC-028724.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step2.completion.json) | `5226ff772abb5511…` | yes |
| [test_data/TD-TC-028724.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028724.step3.totals.json) | `a7af5ae080efed3c…` | yes |
| [test_data/TD-TC-028772.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step1.auth-only.json) | `2b2034f52afbb78c…` | yes |
| [test_data/TD-TC-028772.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step2.completion.json) | `89cac34fdc5dfdbf…` | yes |
| [test_data/TD-TC-028772.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028772.step3.totals.json) | `ef25c9d03c22c178…` | yes |
| [test_data/TD-TC-028737.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028737.json) | `bf00f107b0bd1ded…` | yes |
| [test_data/TD-TC-028717.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step1.auth-only.json) | `c6bd7e12a077c191…` | yes |
| [test_data/TD-TC-028717.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step2.completion.json) | `31761b2ca4197afe…` | yes |
| [test_data/TD-TC-028717.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028717.step3.timeout-reversal.json) | `4ed117407e7784f9…` | yes |
| [test_data/TD-TC-028725.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step1.auth-only.json) | `8ca65840e13cc438…` | yes |
| [test_data/TD-TC-028725.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028725.step2.totals.json) | `ea85746d28f74037…` | yes |
| [test_data/TD-TC-029057.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-029057.json) | `2bea70255de2dbb6…` | yes |
| [test_data/TD-TC-028937.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step1.return.json) | `14908c84edcdadc0…` | yes |
| [test_data/TD-TC-028937.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_debit/test_data/TD-TC-028937.step2.totals.json) | `839a41b7ff53fc1b…` | yes |

The other 714 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-029053.md](Result_MD_Folder/TC-029053.md) | BR40_TS20_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-028724.md](Result_MD_Folder/TC-028724.md) | BR40_TS7_TC38: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-028772.md](Result_MD_Folder/TC-028772.md) | BR40_TS8_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-028737.md](Result_MD_Folder/TC-028737.md) | BR40_TS7_TC50: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-028717.md](Result_MD_Folder/TC-028717.md) | BR40_TS7_TC31: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-028725.md](Result_MD_Folder/TC-028725.md) | BR40_TS7_TC39: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-029057.md](Result_MD_Folder/TC-029057.md) | BR40_TS2_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-028937.md](Result_MD_Folder/TC-028937.md) | BR40_TS13_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-029053-Manual-Validation.md](Manual%20Validation/TC-029053-Manual-Validation.md) | BR40_TS20_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-028737-Manual-Validation.md](Manual%20Validation/TC-028737-Manual-Validation.md) | BR40_TS7_TC50: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-028717-Manual-Validation.md](Manual%20Validation/TC-028717-Manual-Validation.md) | BR40_TS7_TC31: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\maestro_direct_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\maestro_direct_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 424 test cases of the run; this sheet covers the test cases above.

