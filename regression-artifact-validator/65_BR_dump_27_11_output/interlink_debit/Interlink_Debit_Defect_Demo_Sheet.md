# Interlink Debit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Interlink_Debit_Defect_Sheet_Easy_Read.md](Interlink_Debit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `interlink_debit` (main run, 413 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [interlink_debit](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-26914aa6d1` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-033789](#tc-033789), [TC-033471](#tc-033471), [TC-033517](#tc-033517), [TC-033484](#tc-033484), [TC-033464](#tc-033464), [TC-033472](#tc-033472), [TC-033793](#tc-033793), [TC-033673](#tc-033673) |
| AI result | FAIL 6 · BLOCKED 1 · REVIEW 1 |
| Readiness | 4 `requires_review`, 3 `needs_client_input`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (413 test cases, 715 test data files: FAIL 26 · BLOCKED 386 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `interlink_debit:main:20261130-171120-5c73b8`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (413 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 18 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 1 | fewer |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 12 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 146 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 32 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 410 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 168 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 48 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 412 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 33 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 0 | **fixed** |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 6 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 23 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 6 | fewer |

New in this run: **C-02**. Gone: D-13, Q-02, S-01.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,739 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 1,144 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 595 |

## Defects in this sheet

**In the run** = test cases of the whole run (413) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 1 | 1 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Totals Request does not match the transactions of the flow](#d2) | 18 | 3 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [3. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d3) | 1 | 1 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 410 | 7 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 12 | 2 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 33 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. EMV chip data is generated, not captured from a card or simulator](#d7) | 168 | 6 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [8. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d8) | 412 | 7 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [9. Other points to confirm](#d9) | 23 | 3 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [10. Totals Request device versions are generated placeholders](#d10) | 48 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [11. Totals: Authorization Only (AO) bucket after the flow](#d11) | 6 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [12. Expected Response Code not stated for a step, or several codes accepted](#d12) | 146 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [13. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d13) | 6 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [14. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d14) | 33 | 1 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-033789](#tc-033789)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033789](#tc-033789) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-033789.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033789 | 1 | [TD-TC-033789.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `(empty)` | The card data is empty (Card Discretionary Block Data) |

### Expected behavior

- Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Interlink Debit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.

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

**Test data excerpt - [TC-033789](#tc-033789), step 1, `TD-TC-033789.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "",
// expected
"CardDiscretionaryBlockData": "",  // D-09: Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Interlink Debit test card. Until the card prof
```

<a id="d2"></a>

## Defect 2: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (18 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 18 test cases of the run with this defect (click to expand)</summary>

[TC-033471](#tc-033471), [TC-033472](#tc-033472), [TC-033517](#tc-033517), [TC-033518](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L178), [TC-033553](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L208), [TC-033554](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L209), [TC-033588](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L236), [TC-033589](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L237), [TC-033623](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L264), [TC-033624](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L265), [TC-033658](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L292), [TC-033659](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L293), [TC-033672](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L303), [TC-033681](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L311), [TC-033690](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L319), [TC-033698](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L326), [TC-033706](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L333), [TC-033714](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L340)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033471](#tc-033471) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033471.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json), [TD-TC-033471.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json), [TD-TC-033471.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json) |
| [TC-033517](#tc-033517) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033517.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json), [TD-TC-033517.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json), [TD-TC-033517.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json) |
| [TC-033472](#tc-033472) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L133)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-033472.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json), [TD-TC-033472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033471 | 3 | [TD-TC-033471.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-033517 | 3 | [TD-TC-033517.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-033472 | 2 | [TD-TC-033472.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-033471](#tc-033471), step 3, `TD-TC-033471.step3.totals.json` (selected fields, actual then expected):**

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

[TC-033484](#tc-033484)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033484](#tc-033484) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Interlink Debit card (transaction not supported) -> declined | [TD-TC-033484.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033484 | - | test case record [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L144) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Interlink Debit card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-033484](#tc-033484), step 1, `TD-TC-033484.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 7 shown (410 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 410 test cases of the run with this defect (click to expand)</summary>

[TC-033334](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L1), [TC-033335](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L2), [TC-033336](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L3), [TC-033337](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L4), [TC-033338](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L5), [TC-033339](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L6), [TC-033340](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L7), [TC-033341](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L8), [TC-033342](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L9), [TC-033343](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L10), [TC-033344](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L11), [TC-033345](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L12), [TC-033346](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L13), [TC-033347](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L14), [TC-033348](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L15), [TC-033349](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L16), [TC-033350](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L17), [TC-033351](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L18), [TC-033353](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L19), [TC-033354](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L20), [TC-033355](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L21), [TC-033356](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L22), [TC-033357](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L23), [TC-033358](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L24), [TC-033359](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L25), [TC-033360](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L26), [TC-033361](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L27), [TC-033362](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L28), [TC-033363](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L29), [TC-033364](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L30), [TC-033365](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L31), [TC-033366](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L32), [TC-033367](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L33), [TC-033368](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L34), [TC-033369](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L35), [TC-033371](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L36), [TC-033372](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L37), [TC-033373](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L38), [TC-033374](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L39), [TC-033375](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L40), [TC-033376](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L41), [TC-033377](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L42), [TC-033378](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L43), [TC-033379](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L44), [TC-033380](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L45), [TC-033381](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L46), [TC-033382](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L47), [TC-033383](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L48), [TC-033384](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L49), [TC-033385](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L50), [TC-033386](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L51), [TC-033388](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L52), [TC-033389](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L53), [TC-033390](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L54), [TC-033391](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L55), [TC-033392](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L56), [TC-033393](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L57), [TC-033394](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L58), [TC-033395](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L59), [TC-033396](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L60), [TC-033397](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L61), [TC-033398](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L62), [TC-033399](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L63), [TC-033400](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L64), [TC-033401](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L65), [TC-033402](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L66), [TC-033403](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L67), [TC-033405](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L68), [TC-033406](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L69), [TC-033407](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L70), [TC-033408](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L71), [TC-033409](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L72), [TC-033410](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L73), [TC-033411](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L74), [TC-033412](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L75), [TC-033413](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L76), [TC-033414](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L77), [TC-033415](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L78), [TC-033416](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L79), [TC-033417](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L80), [TC-033418](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L81), [TC-033419](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L82), [TC-033420](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L83), [TC-033422](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L84), [TC-033423](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L85), [TC-033424](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L86), [TC-033425](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L87), [TC-033426](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L88), [TC-033427](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L89), [TC-033428](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L90), [TC-033429](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L91), [TC-033430](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L92), [TC-033431](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L93), [TC-033432](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L94), [TC-033433](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L95), [TC-033434](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L96), [TC-033435](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L97), [TC-033436](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L98), [TC-033437](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L99), [TC-033439](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L100), [TC-033440](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L101), [TC-033441](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L102), [TC-033442](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L103), [TC-033443](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L104), [TC-033444](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L105), [TC-033445](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L106), [TC-033446](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L107), [TC-033447](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L108), [TC-033448](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L109), [TC-033449](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L110), [TC-033450](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L111), [TC-033451](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L112), [TC-033452](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L113), [TC-033453](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L114), [TC-033454](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L115), [TC-033455](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L116), [TC-033456](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L117), [TC-033457](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L118), [TC-033458](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L119), [TC-033459](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L120), [TC-033460](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L121), [TC-033461](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L122), [TC-033462](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L123), [TC-033463](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L124), [TC-033464](#tc-033464), [TC-033465](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L126), [TC-033466](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L127), [TC-033467](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L128), [TC-033468](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L129), [TC-033469](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L130), [TC-033470](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L131), [TC-033471](#tc-033471), [TC-033472](#tc-033472), [TC-033473](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L134), [TC-033474](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L135), [TC-033475](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L136), [TC-033476](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L137), [TC-033477](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L138), [TC-033478](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L139), [TC-033479](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L140), [TC-033481](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L141), [TC-033482](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L142), [TC-033483](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L143), [TC-033484](#tc-033484), [TC-033485](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L145), [TC-033486](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L146), [TC-033487](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L147), [TC-033488](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L148), [TC-033489](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L149), [TC-033490](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L150), [TC-033491](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L151), [TC-033492](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L152), [TC-033493](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L153), [TC-033494](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L154), [TC-033495](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L155), [TC-033496](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L156), [TC-033497](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L157), [TC-033498](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L158), [TC-033499](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L159), [TC-033500](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L160), [TC-033501](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L161), [TC-033502](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L162), [TC-033503](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L163), [TC-033504](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L164), [TC-033505](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L165), [TC-033506](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L166), [TC-033507](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L167), [TC-033508](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L168), [TC-033509](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L169), [TC-033510](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L170), [TC-033511](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L171), [TC-033512](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L172), [TC-033513](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L173), [TC-033514](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L174), [TC-033515](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L175), [TC-033516](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L176), [TC-033517](#tc-033517), [TC-033518](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L178), [TC-033519](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L179), [TC-033520](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L180), [TC-033521](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L181), [TC-033522](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L182), [TC-033523](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L183), [TC-033525](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L184), [TC-033526](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L185), [TC-033528](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L186), [TC-033529](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L187), [TC-033530](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L188), [TC-033531](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L189), [TC-033532](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L190), [TC-033534](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L191), [TC-033535](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L192), [TC-033536](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L193), [TC-033537](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L194), [TC-033540](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L195), [TC-033541](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L196), [TC-033542](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L197), [TC-033543](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L198), [TC-033544](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L199), [TC-033545](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L200), [TC-033546](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L201), [TC-033547](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L202), [TC-033548](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L203), [TC-033549](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L204), [TC-033550](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L205), [TC-033551](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L206), [TC-033552](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L207), [TC-033553](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L208), [TC-033554](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L209), [TC-033556](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L210), [TC-033557](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L211), [TC-033558](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L212), [TC-033561](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L213), [TC-033563](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L214), [TC-033564](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L215), [TC-033565](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L216), [TC-033566](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L217), [TC-033567](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L218), [TC-033569](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L219), [TC-033570](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L220), [TC-033571](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L221), [TC-033572](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L222), [TC-033575](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L223), [TC-033576](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L224), [TC-033577](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L225), [TC-033578](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L226), [TC-033579](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L227), [TC-033580](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L228), [TC-033581](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L229), [TC-033582](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L230), [TC-033583](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L231), [TC-033584](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L232), [TC-033585](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L233), [TC-033586](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L234), [TC-033587](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L235), [TC-033588](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L236), [TC-033589](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L237), [TC-033591](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L238), [TC-033592](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L239), [TC-033593](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L240), [TC-033596](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L241), [TC-033598](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L242), [TC-033599](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L243), [TC-033600](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L244), [TC-033601](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L245), [TC-033602](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L246), [TC-033604](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L247), [TC-033605](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L248), [TC-033606](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L249), [TC-033607](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L250) and 160 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033789](#tc-033789) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-033789.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json) |
| [TC-033471](#tc-033471) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033471.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json), [TD-TC-033471.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json), [TD-TC-033471.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json) |
| [TC-033517](#tc-033517) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033517.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json), [TD-TC-033517.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json), [TD-TC-033517.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json) |
| [TC-033484](#tc-033484) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Interlink Debit card (transaction not supported) -> declined | [TD-TC-033484.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json) |
| [TC-033464](#tc-033464) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-033464.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json), [TD-TC-033464.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json), [TD-TC-033464.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json) |
| [TC-033472](#tc-033472) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L133)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-033472.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json), [TD-TC-033472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json) |
| [TC-033673](#tc-033673) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-033673.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json), [TD-TC-033673.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033789 | - | [TD-TC-033789.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033471 | - | [TD-TC-033471.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L9), [TD-TC-033471.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033517 | - | [TD-TC-033517.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L9), [TD-TC-033517.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033484 | - | [TD-TC-033484.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033464 | - | [TD-TC-033464.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L9), [TD-TC-033464.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json#L9), [TD-TC-033464.step3.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033472 | - | [TD-TC-033472.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-033673 | - | [TD-TC-033673.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-033789](#tc-033789), step 1, `TD-TC-033789.json` (selected fields, actual then expected):**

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

[TC-033464](#tc-033464), [TC-033472](#tc-033472), [TC-033510](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L170), [TC-033518](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L178), [TC-033548](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L203), [TC-033554](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L209), [TC-033583](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L231), [TC-033589](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L237), [TC-033618](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L259), [TC-033624](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L265), [TC-033653](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L287), [TC-033659](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L293)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033464](#tc-033464) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-033464.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json), [TD-TC-033464.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json), [TD-TC-033464.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json) |
| [TC-033472](#tc-033472) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L133)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-033472.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json), [TD-TC-033472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033464 | 3 | [TD-TC-033464.step3.timeout-reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `Z (Time-out Reversal)` | A Time-out Reversal is sent for a debit Completion |
| TC-033472 | 2 | [TD-TC-033472.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `AO  ` | Card Label (Totals) is not valid |

### Expected behavior

- Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be handled.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket.

### Why this is a defect

- Step 3 reverses the debit Completion of step 2 with a Time-out Reversal, but ATL105 does not support a Time-out Reversal for a debit Completion transaction.
- 'AO  ' is not the DB bucket of a Interlink Debit card.

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Section 10.2.2 Supported Transaction Types, PDF p.97 (printed 10-18): "Note: Time-out Reversal for debit Completion transaction is not supported." ([ATL105 text line 4670](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4670))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-033464](#tc-033464), step 3, `TD-TC-033464.step3.timeout-reversal.json` (selected fields, actual then expected):**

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

[TC-033337](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L4), [TC-033340](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L7), [TC-033355](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L21), [TC-033358](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L24), [TC-033373](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L38), [TC-033376](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L41), [TC-033390](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L54), [TC-033393](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L57), [TC-033407](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L70), [TC-033410](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L73), [TC-033424](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L86), [TC-033427](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L89), [TC-033457](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L118), [TC-033459](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L120), [TC-033502](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L162), [TC-033504](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L164), [TC-033541](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L196), [TC-033543](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L198), [TC-033576](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L224), [TC-033578](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L226), [TC-033611](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L252), [TC-033613](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L254), [TC-033646](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L280), [TC-033648](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L282), [TC-033669](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L300), [TC-033678](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L308), [TC-033687](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L316), [TC-033695](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L323), [TC-033703](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L330), [TC-033711](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L337), [TC-033793](#tc-033793), [TC-033795](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L407), [TC-033796](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L408)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033793](#tc-033793) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L405)) | `ready` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-033793.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033793.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033793 | 1 | [TD-TC-033793.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033793.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 6 shown (168 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 168 test cases of the run with this defect (click to expand)</summary>

[TC-033334](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L1), [TC-033335](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L2), [TC-033336](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L3), [TC-033337](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L4), [TC-033338](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L5), [TC-033339](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L6), [TC-033340](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L7), [TC-033341](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L8), [TC-033342](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L9), [TC-033343](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L10), [TC-033344](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L11), [TC-033345](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L12), [TC-033346](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L13), [TC-033347](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L14), [TC-033348](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L15), [TC-033349](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L16), [TC-033350](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L17), [TC-033351](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L18), [TC-033353](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L19), [TC-033354](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L20), [TC-033355](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L21), [TC-033356](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L22), [TC-033357](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L23), [TC-033358](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L24), [TC-033359](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L25), [TC-033360](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L26), [TC-033361](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L27), [TC-033362](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L28), [TC-033363](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L29), [TC-033364](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L30), [TC-033365](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L31), [TC-033366](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L32), [TC-033367](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L33), [TC-033368](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L34), [TC-033369](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L35), [TC-033439](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L100), [TC-033440](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L101), [TC-033441](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L102), [TC-033442](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L103), [TC-033443](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L104), [TC-033444](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L105), [TC-033445](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L106), [TC-033446](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L107), [TC-033447](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L108), [TC-033448](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L109), [TC-033449](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L110), [TC-033450](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L111), [TC-033451](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L112), [TC-033452](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L113), [TC-033453](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L114), [TC-033454](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L115), [TC-033455](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L116), [TC-033456](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L117), [TC-033457](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L118), [TC-033458](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L119), [TC-033459](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L120), [TC-033460](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L121), [TC-033461](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L122), [TC-033462](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L123), [TC-033463](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L124), [TC-033464](#tc-033464), [TC-033465](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L126), [TC-033466](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L127), [TC-033467](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L128), [TC-033468](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L129), [TC-033469](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L130), [TC-033470](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L131), [TC-033471](#tc-033471), [TC-033472](#tc-033472), [TC-033473](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L134), [TC-033474](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L135), [TC-033475](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L136), [TC-033476](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L137), [TC-033477](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L138), [TC-033478](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L139), [TC-033479](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L140), [TC-033481](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L141), [TC-033482](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L142), [TC-033483](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L143), [TC-033485](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L145), [TC-033486](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L146), [TC-033487](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L147), [TC-033488](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L148), [TC-033489](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L149), [TC-033490](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L150), [TC-033491](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L151), [TC-033492](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L152), [TC-033493](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L153), [TC-033494](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L154), [TC-033495](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L155), [TC-033496](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L156), [TC-033497](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L157), [TC-033498](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L158), [TC-033499](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L159), [TC-033500](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L160), [TC-033501](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L161), [TC-033502](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L162), [TC-033503](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L163), [TC-033504](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L164), [TC-033505](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L165), [TC-033506](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L166), [TC-033507](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L167), [TC-033508](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L168), [TC-033509](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L169), [TC-033510](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L170), [TC-033511](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L171), [TC-033512](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L172), [TC-033513](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L173), [TC-033514](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L174), [TC-033515](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L175), [TC-033516](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L176), [TC-033517](#tc-033517), [TC-033518](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L178), [TC-033519](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L179), [TC-033520](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L180), [TC-033521](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L181), [TC-033522](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L182), [TC-033523](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L183), [TC-033525](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L184), [TC-033666](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L297), [TC-033667](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L298), [TC-033668](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L299), [TC-033669](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L300), [TC-033670](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L301), [TC-033671](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L302), [TC-033672](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L303), [TC-033673](#tc-033673), [TC-033674](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L305), [TC-033676](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L306), [TC-033677](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L307), [TC-033678](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L308), [TC-033679](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L309), [TC-033680](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L310), [TC-033681](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L311), [TC-033682](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L312), [TC-033683](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L313), [TC-033717](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L342), [TC-033718](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L343), [TC-033719](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L344), [TC-033721](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L345), [TC-033722](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L346), [TC-033723](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L347), [TC-033737](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L356), [TC-033738](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L357), [TC-033743](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L362), [TC-033744](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L363), [TC-033749](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L368), [TC-033750](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L369), [TC-033751](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L370), [TC-033752](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L371), [TC-033761](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L380), [TC-033762](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L381), [TC-033764](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L382), [TC-033765](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L383), [TC-033775](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L388), [TC-033776](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L389), [TC-033781](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L394), [TC-033782](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L395), [TC-033787](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L400), [TC-033789](#tc-033789), [TC-033790](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L402), [TC-033792](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L404), [TC-033794](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L406), [TC-033796](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L408), [TC-033797](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L409), [TC-033798](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L410), [TC-033801](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L411), [TC-033802](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L412)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033789](#tc-033789) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-033789.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json) |
| [TC-033471](#tc-033471) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033471.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json), [TD-TC-033471.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json), [TD-TC-033471.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json) |
| [TC-033517](#tc-033517) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033517.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json), [TD-TC-033517.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json), [TD-TC-033517.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json) |
| [TC-033464](#tc-033464) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-033464.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json), [TD-TC-033464.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json), [TD-TC-033464.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json) |
| [TC-033472](#tc-033472) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L133)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-033472.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json), [TD-TC-033472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json) |
| [TC-033673](#tc-033673) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-033673.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json), [TD-TC-033673.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033789 | - | [TD-TC-033789.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-033789 | - | [TD-TC-033789.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=81857A7F6F7CD725, 9F36=BA13, 9F37=7CA24704, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-033789 | - | [TD-TC-033789.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 420300` | Contactless chip data reuses the contact tag set |
| TC-033471 | - | [TD-TC-033471.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-033471 | - | [TD-TC-033471.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=864FC97583469B57, 9F36=347F, 9F37=BDC7CF13, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-033517 | - | [TD-TC-033517.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-033517 | - | [TD-TC-033517.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=BCECAE636CFD7F50, 9F36=E7BC, 9F37=C02C4F61, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-033517 | - | [TD-TC-033517.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 420300` | Contactless chip data reuses the contact tag set |
| TC-033464 | - | [TD-TC-033464.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-033464 | - | [TD-TC-033464.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=7E2382C271B52304, 9F36=06B1, 9F37=F2E780F0, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-033472 | - | [TD-TC-033472.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-033472 | - | [TD-TC-033472.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=1358004B26770558, 9F36=6C22, 9F37=316BDD0E, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-033673 | - | [TD-TC-033673.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-033673 | - | [TD-TC-033673.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=884A91E02990FA1F, 9F36=A55E, 9F37=D9915465, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 7 shown (412 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 412 test cases of the run with this defect (click to expand)</summary>

[TC-033334](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L1), [TC-033335](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L2), [TC-033336](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L3), [TC-033337](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L4), [TC-033338](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L5), [TC-033339](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L6), [TC-033340](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L7), [TC-033341](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L8), [TC-033342](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L9), [TC-033343](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L10), [TC-033344](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L11), [TC-033345](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L12), [TC-033346](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L13), [TC-033347](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L14), [TC-033348](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L15), [TC-033349](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L16), [TC-033350](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L17), [TC-033351](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L18), [TC-033353](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L19), [TC-033354](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L20), [TC-033355](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L21), [TC-033356](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L22), [TC-033357](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L23), [TC-033358](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L24), [TC-033359](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L25), [TC-033360](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L26), [TC-033361](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L27), [TC-033362](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L28), [TC-033363](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L29), [TC-033364](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L30), [TC-033365](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L31), [TC-033366](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L32), [TC-033367](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L33), [TC-033368](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L34), [TC-033369](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L35), [TC-033371](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L36), [TC-033372](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L37), [TC-033373](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L38), [TC-033374](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L39), [TC-033375](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L40), [TC-033376](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L41), [TC-033377](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L42), [TC-033378](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L43), [TC-033379](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L44), [TC-033380](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L45), [TC-033381](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L46), [TC-033382](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L47), [TC-033383](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L48), [TC-033384](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L49), [TC-033385](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L50), [TC-033386](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L51), [TC-033388](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L52), [TC-033389](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L53), [TC-033390](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L54), [TC-033391](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L55), [TC-033392](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L56), [TC-033393](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L57), [TC-033394](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L58), [TC-033395](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L59), [TC-033396](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L60), [TC-033397](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L61), [TC-033398](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L62), [TC-033399](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L63), [TC-033400](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L64), [TC-033401](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L65), [TC-033402](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L66), [TC-033403](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L67), [TC-033405](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L68), [TC-033406](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L69), [TC-033407](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L70), [TC-033408](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L71), [TC-033409](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L72), [TC-033410](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L73), [TC-033411](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L74), [TC-033412](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L75), [TC-033413](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L76), [TC-033414](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L77), [TC-033415](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L78), [TC-033416](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L79), [TC-033417](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L80), [TC-033418](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L81), [TC-033419](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L82), [TC-033420](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L83), [TC-033422](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L84), [TC-033423](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L85), [TC-033424](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L86), [TC-033425](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L87), [TC-033426](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L88), [TC-033427](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L89), [TC-033428](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L90), [TC-033429](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L91), [TC-033430](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L92), [TC-033431](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L93), [TC-033432](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L94), [TC-033433](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L95), [TC-033434](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L96), [TC-033435](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L97), [TC-033436](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L98), [TC-033437](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L99), [TC-033439](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L100), [TC-033440](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L101), [TC-033441](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L102), [TC-033442](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L103), [TC-033443](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L104), [TC-033444](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L105), [TC-033445](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L106), [TC-033446](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L107), [TC-033447](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L108), [TC-033448](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L109), [TC-033449](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L110), [TC-033450](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L111), [TC-033451](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L112), [TC-033452](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L113), [TC-033453](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L114), [TC-033454](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L115), [TC-033455](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L116), [TC-033456](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L117), [TC-033457](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L118), [TC-033458](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L119), [TC-033459](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L120), [TC-033460](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L121), [TC-033461](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L122), [TC-033462](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L123), [TC-033463](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L124), [TC-033464](#tc-033464), [TC-033465](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L126), [TC-033466](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L127), [TC-033467](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L128), [TC-033468](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L129), [TC-033469](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L130), [TC-033470](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L131), [TC-033471](#tc-033471), [TC-033472](#tc-033472), [TC-033473](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L134), [TC-033474](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L135), [TC-033475](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L136), [TC-033476](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L137), [TC-033477](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L138), [TC-033478](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L139), [TC-033479](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L140), [TC-033481](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L141), [TC-033482](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L142), [TC-033483](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L143), [TC-033484](#tc-033484), [TC-033485](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L145), [TC-033486](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L146), [TC-033487](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L147), [TC-033488](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L148), [TC-033489](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L149), [TC-033490](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L150), [TC-033491](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L151), [TC-033492](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L152), [TC-033493](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L153), [TC-033494](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L154), [TC-033495](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L155), [TC-033496](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L156), [TC-033497](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L157), [TC-033498](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L158), [TC-033499](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L159), [TC-033500](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L160), [TC-033501](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L161), [TC-033502](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L162), [TC-033503](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L163), [TC-033504](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L164), [TC-033505](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L165), [TC-033506](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L166), [TC-033507](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L167), [TC-033508](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L168), [TC-033509](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L169), [TC-033510](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L170), [TC-033511](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L171), [TC-033512](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L172), [TC-033513](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L173), [TC-033514](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L174), [TC-033515](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L175), [TC-033516](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L176), [TC-033517](#tc-033517), [TC-033518](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L178), [TC-033519](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L179), [TC-033520](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L180), [TC-033521](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L181), [TC-033522](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L182), [TC-033523](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L183), [TC-033525](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L184), [TC-033526](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L185), [TC-033528](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L186), [TC-033529](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L187), [TC-033530](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L188), [TC-033531](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L189), [TC-033532](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L190), [TC-033534](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L191), [TC-033535](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L192), [TC-033536](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L193), [TC-033537](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L194), [TC-033540](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L195), [TC-033541](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L196), [TC-033542](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L197), [TC-033543](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L198), [TC-033544](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L199), [TC-033545](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L200), [TC-033546](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L201), [TC-033547](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L202), [TC-033548](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L203), [TC-033549](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L204), [TC-033550](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L205), [TC-033551](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L206), [TC-033552](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L207), [TC-033553](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L208), [TC-033554](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L209), [TC-033556](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L210), [TC-033557](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L211), [TC-033558](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L212), [TC-033561](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L213), [TC-033563](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L214), [TC-033564](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L215), [TC-033565](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L216), [TC-033566](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L217), [TC-033567](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L218), [TC-033569](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L219), [TC-033570](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L220), [TC-033571](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L221), [TC-033572](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L222), [TC-033575](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L223), [TC-033576](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L224), [TC-033577](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L225), [TC-033578](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L226), [TC-033579](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L227), [TC-033580](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L228), [TC-033581](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L229), [TC-033582](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L230), [TC-033583](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L231), [TC-033584](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L232), [TC-033585](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L233), [TC-033586](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L234), [TC-033587](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L235), [TC-033588](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L236), [TC-033589](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L237), [TC-033591](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L238), [TC-033592](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L239), [TC-033593](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L240), [TC-033596](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L241), [TC-033598](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L242), [TC-033599](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L243), [TC-033600](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L244), [TC-033601](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L245), [TC-033602](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L246), [TC-033604](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L247), [TC-033605](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L248), [TC-033606](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L249), [TC-033607](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L250) and 162 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033789](#tc-033789) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-033789.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json) |
| [TC-033471](#tc-033471) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033471.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json), [TD-TC-033471.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json), [TD-TC-033471.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json) |
| [TC-033517](#tc-033517) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033517.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json), [TD-TC-033517.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json), [TD-TC-033517.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json) |
| [TC-033484](#tc-033484) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Interlink Debit card (transaction not supported) -> declined | [TD-TC-033484.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json) |
| [TC-033464](#tc-033464) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-033464.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json), [TD-TC-033464.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json), [TD-TC-033464.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json) |
| [TC-033472](#tc-033472) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L133)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-033472.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json), [TD-TC-033472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json) |
| [TC-033673](#tc-033673) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-033673.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json), [TD-TC-033673.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033789 | 1 | [TD-TC-033789.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `359B4D0F4ADED035EE4C4EF377CD7D638619` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-033471 | 1 | [TD-TC-033471.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560899826011500` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033471 | 1 | [TD-TC-033471.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `28082011143896601710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033471 | 1 | [TD-TC-033471.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `32959212FD97136724E018AB843D0E50C1EB` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-033471 | 2 | [TD-TC-033471.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560899826011500` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033471 | 2 | [TD-TC-033471.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2808` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033517 | 1 | [TD-TC-033517.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533442001748192` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033517 | 1 | [TD-TC-033517.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `30072017403113872310` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033517 | 1 | [TD-TC-033517.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `5DA14F528FE3B9429A3EE43DD1764C0BF30C` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-033517 | 2 | [TD-TC-033517.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533442001748192` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033517 | 2 | [TD-TC-033517.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3007` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033484 | 1 | [TD-TC-033484.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533179455804077` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033484 | 1 | [TD-TC-033484.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3107` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033464 | 1 | [TD-TC-033464.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567994202982847` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033464 | 1 | [TD-TC-033464.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `30032012516854105110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033464 | 1 | [TD-TC-033464.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `751BF42D68E87F5AB8512D97BAA499AA1FB0` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-033464 | 2 | [TD-TC-033464.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567994202982847` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033464 | 2 | [TD-TC-033464.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3003` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033464 | 3 | [TD-TC-033464.step3.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567994202982847` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033464 | 3 | [TD-TC-033464.step3.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3003` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033472 | 1 | [TD-TC-033472.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560968824346836` | Declared stand-in (awaiting_client_value): Account Number |
| TC-033472 | 1 | [TD-TC-033472.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `30092014062191772610` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-033472 | 1 | [TD-TC-033472.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `22829DBA602DB4D01F32F1DB754CAC81D141` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-033673 | 1 | [TD-TC-033673.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532768244074306` | Declared stand-in (awaiting_client_value): Account Number |
| + 1 more with the same kind of finding: [TC-033673](#tc-033673) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-033789.meta.json lists EncryptedPINBlockData = '359B4D0F4ADED035EE4C4EF377CD7D638619' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '359B4D0F4ADED035EE4C4EF377CD7D638619'.
- Declared stand-in: test_data_meta/TD-TC-033471.step1.auth-only.meta.json lists AccountNumber = '5560899826011500' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560899826011500'.
- Declared stand-in: test_data_meta/TD-TC-033471.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '28082011143896601710' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '28082011143896601710'.
- Declared stand-in: test_data_meta/TD-TC-033471.step1.auth-only.meta.json lists EncryptedPINBlockData = '32959212FD97136724E018AB843D0E50C1EB' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '32959212FD97136724E018AB843D0E50C1EB'.
- Declared stand-in: test_data_meta/TD-TC-033471.step2.completion.meta.json lists AccountNumber = '5560899826011500' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560899826011500'.
- Declared stand-in: test_data_meta/TD-TC-033471.step2.completion.meta.json lists CardDiscretionaryBlockData = '2808' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2808'.
- Declared stand-in: test_data_meta/TD-TC-033517.step1.auth-only.meta.json lists EncryptedPINBlockData = '5DA14F528FE3B9429A3EE43DD1764C0BF30C' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '5DA14F528FE3B9429A3EE43DD1764C0BF30C'.
- Declared stand-in: test_data_meta/TD-TC-033484.meta.json lists AccountNumber = '5533179455804077' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533179455804077'.
- Declared stand-in: test_data_meta/TD-TC-033484.meta.json lists CardDiscretionaryBlockData = '3107' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3107'.
- Declared stand-in: test_data_meta/TD-TC-033464.step1.auth-only.meta.json lists EncryptedPINBlockData = '751BF42D68E87F5AB8512D97BAA499AA1FB0' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '751BF42D68E87F5AB8512D97BAA499AA1FB0'.
- Declared stand-in: test_data_meta/TD-TC-033464.step3.timeout-reversal.meta.json lists AccountNumber = '5567994202982847' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567994202982847'.
- Declared stand-in: test_data_meta/TD-TC-033464.step3.timeout-reversal.meta.json lists CardDiscretionaryBlockData = '3003' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3003'.
- Declared stand-in: test_data_meta/TD-TC-033472.step1.auth-only.meta.json lists EncryptedPINBlockData = '22829DBA602DB4D01F32F1DB754CAC81D141' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '22829DBA602DB4D01F32F1DB754CAC81D141'.
- Declared stand-in: test_data_meta/TD-TC-033673.step1.return.meta.json lists AccountNumber = '5532768244074306' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532768244074306'.
- Declared stand-in: test_data_meta/TD-TC-033673.step1.return.meta.json lists CardDiscretionaryBlockData = '27042011702312913910' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '27042011702312913910'.
- Declared stand-in: test_data_meta/TD-TC-033673.step1.return.meta.json lists EncryptedPINBlockData = '82CFC3FEFB9F6ACA06CEB248E07067BAC8D2' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '82CFC3FEFB9F6ACA06CEB248E07067BAC8D2'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-033789](#tc-033789), step 1, `TD-TC-033789.json` (selected fields, actual then expected):**

```jsonc
// actual - line 16
"EncryptedPINBlockData": "359B4D0F4ADED035EE4C4EF377CD7D638619",
// expected
"EncryptedPINBlockData": "359B4D0F4ADED035EE4C4EF377CD7D638619",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (23 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 23 test cases of the run with this defect (click to expand)</summary>

[TC-033440](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L101), [TC-033458](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L119), [TC-033459](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L120), [TC-033462](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L123), [TC-033463](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L124), [TC-033464](#tc-033464), [TC-033465](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L126), [TC-033466](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L127), [TC-033467](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L128), [TC-033468](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L129), [TC-033471](#tc-033471), [TC-033477](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L138), [TC-033503](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L163), [TC-033504](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L164), [TC-033508](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L168), [TC-033509](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L169), [TC-033510](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L170), [TC-033511](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L171), [TC-033512](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L172), [TC-033513](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L173), [TC-033514](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L174), [TC-033517](#tc-033517), [TC-033521](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L181)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033471](#tc-033471) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033471.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json), [TD-TC-033471.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json), [TD-TC-033471.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json) |
| [TC-033517](#tc-033517) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033517.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json), [TD-TC-033517.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json), [TD-TC-033517.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json) |
| [TC-033464](#tc-033464) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-033464.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json), [TD-TC-033464.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json), [TD-TC-033464.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033471 | 2 | TD-TC-033471.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-033517 | 2 | TD-TC-033517.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-033464 | 2 | TD-TC-033464.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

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

[TC-033349](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L16), [TC-033350](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L17), [TC-033367](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L33), [TC-033368](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L34), [TC-033385](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L50), [TC-033386](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L51), [TC-033402](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L66), [TC-033403](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L67), [TC-033419](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L82), [TC-033420](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L83), [TC-033436](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L98), [TC-033437](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L99), [TC-033470](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L131), [TC-033471](#tc-033471), [TC-033472](#tc-033472), [TC-033516](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L176), [TC-033517](#tc-033517), [TC-033518](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L178), [TC-033552](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L207), [TC-033553](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L208), [TC-033554](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L209), [TC-033587](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L235), [TC-033588](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L236), [TC-033589](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L237), [TC-033622](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L263), [TC-033623](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L264), [TC-033624](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L265), [TC-033657](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L291), [TC-033658](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L292), [TC-033659](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L293), [TC-033672](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L303), [TC-033673](#tc-033673), [TC-033681](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L311), [TC-033682](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L312), [TC-033690](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L319), [TC-033691](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L320), [TC-033698](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L326), [TC-033699](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L327), [TC-033706](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L333), [TC-033707](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L334), [TC-033714](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L340), [TC-033715](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L341), [TC-033718](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L343), [TC-033722](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L346), [TC-033726](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L349), [TC-033729](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L351), [TC-033732](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L353), [TC-033735](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L355)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033471](#tc-033471) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033471.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json), [TD-TC-033471.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json), [TD-TC-033471.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json) |
| [TC-033517](#tc-033517) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033517.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json), [TD-TC-033517.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json), [TD-TC-033517.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json) |
| [TC-033472](#tc-033472) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L133)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-033472.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json), [TD-TC-033472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json) |
| [TC-033673](#tc-033673) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-033673.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json), [TD-TC-033673.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033471 | 3 | [TD-TC-033471.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5) → `Totals Data Segment` | `SCDOV4DY, G6M9GL7C, RCCLPZB6` | The device version fields of the Totals Request are generated values |
| TC-033517 | 3 | [TD-TC-033517.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json#L5) → `Totals Data Segment` | `ZOU6M1L7, OQA47359, IY0KZV4A` | The device version fields of the Totals Request are generated values |
| TC-033472 | 2 | [TD-TC-033472.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json#L5) → `Totals Data Segment` | `LQOY92KG, 8KFZ7U1O, 1KB08MU6` | The device version fields of the Totals Request are generated values |
| TC-033673 | 2 | [TD-TC-033673.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json#L5) → `Totals Data Segment` | `TJATN4OK, VCH3WG9P, 7GKQBBNX` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-033471](#tc-033471), step 3, `TD-TC-033471.step3.totals.json` (selected fields, actual then expected):**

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

[TC-033471](#tc-033471), [TC-033517](#tc-033517), [TC-033553](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L208), [TC-033588](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L236), [TC-033623](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L264), [TC-033658](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L292)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033471](#tc-033471) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033471.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json), [TD-TC-033471.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json), [TD-TC-033471.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json) |
| [TC-033517](#tc-033517) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-033517.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json), [TD-TC-033517.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json), [TD-TC-033517.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033471 | 3 | [TD-TC-033471.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |
| TC-033517 | 3 | [TD-TC-033517.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the DB bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-033471](#tc-033471), step 3, `TD-TC-033471.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d12"></a>

## Defect 12: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (146 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 146 test cases of the run with this defect (click to expand)</summary>

[TC-033334](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L1), [TC-033342](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L9), [TC-033343](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L10), [TC-033344](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L11), [TC-033346](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L13), [TC-033347](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L14), [TC-033348](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L15), [TC-033349](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L16), [TC-033360](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L26), [TC-033361](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L27), [TC-033362](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L28), [TC-033364](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L30), [TC-033365](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L31), [TC-033366](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L32), [TC-033367](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L33), [TC-033378](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L43), [TC-033379](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L44), [TC-033380](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L45), [TC-033382](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L47), [TC-033383](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L48), [TC-033384](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L49), [TC-033385](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L50), [TC-033395](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L59), [TC-033396](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L60), [TC-033397](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L61), [TC-033399](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L63), [TC-033400](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L64), [TC-033401](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L65), [TC-033402](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L66), [TC-033412](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L75), [TC-033413](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L76), [TC-033414](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L77), [TC-033416](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L79), [TC-033417](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L80), [TC-033418](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L81), [TC-033419](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L82), [TC-033429](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L91), [TC-033430](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L92), [TC-033431](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L93), [TC-033433](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L95), [TC-033434](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L96), [TC-033435](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L97), [TC-033436](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L98), [TC-033439](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L100), [TC-033461](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L122), [TC-033463](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L124), [TC-033464](#tc-033464), [TC-033469](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L130), [TC-033470](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L131), [TC-033485](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L145), [TC-033507](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L167), [TC-033509](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L169), [TC-033510](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L170), [TC-033515](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L175), [TC-033516](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L176), [TC-033545](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L200), [TC-033547](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L202), [TC-033548](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L203), [TC-033551](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L206), [TC-033552](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L207), [TC-033580](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L228), [TC-033582](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L230), [TC-033583](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L231), [TC-033586](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L234), [TC-033587](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L235), [TC-033615](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L256), [TC-033617](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L258), [TC-033618](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L259), [TC-033621](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L262), [TC-033622](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L263), [TC-033650](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L284), [TC-033652](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L286), [TC-033653](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L287), [TC-033656](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L290), [TC-033657](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L291), [TC-033666](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L297), [TC-033667](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L298), [TC-033668](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L299), [TC-033669](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L300), [TC-033670](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L301), [TC-033671](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L302), [TC-033672](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L303), [TC-033673](#tc-033673), [TC-033674](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L305), [TC-033676](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L306), [TC-033677](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L307), [TC-033678](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L308), [TC-033679](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L309), [TC-033680](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L310), [TC-033681](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L311), [TC-033682](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L312), [TC-033683](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L313), [TC-033685](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L314), [TC-033686](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L315), [TC-033687](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L316), [TC-033688](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L317), [TC-033689](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L318), [TC-033690](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L319), [TC-033691](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L320), [TC-033693](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L321), [TC-033694](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L322), [TC-033695](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L323), [TC-033696](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L324), [TC-033697](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L325), [TC-033698](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L326), [TC-033699](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L327), [TC-033701](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L328), [TC-033702](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L329), [TC-033703](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L330), [TC-033704](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L331), [TC-033705](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L332), [TC-033706](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L333), [TC-033707](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L334), [TC-033709](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L335), [TC-033710](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L336), [TC-033711](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L337), [TC-033712](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L338), [TC-033713](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L339), [TC-033714](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L340), [TC-033715](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L341), [TC-033717](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L342), [TC-033718](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L343), [TC-033719](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L344), [TC-033721](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L345), [TC-033722](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L346), [TC-033723](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L347), [TC-033725](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L348), [TC-033726](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L349), [TC-033728](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L350), [TC-033729](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L351), [TC-033731](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L352), [TC-033732](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L353), [TC-033734](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L354), [TC-033735](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L355), [TC-033750](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L369), [TC-033752](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L371), [TC-033754](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L373), [TC-033756](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L375), [TC-033758](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L377), [TC-033760](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L379), [TC-033775](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L388), [TC-033776](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L389), [TC-033777](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L390), [TC-033778](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L391), [TC-033779](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L392), [TC-033780](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L393)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033464](#tc-033464) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal | [TD-TC-033464.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json), [TD-TC-033464.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json), [TD-TC-033464.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json) |
| [TC-033673](#tc-033673) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-033673.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json), [TD-TC-033673.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033464 | - | test case record [test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125) → `expected_response.response_code (step 3)` | `expected_response.response_code (step 3)` = `null` | The test case accepts several Response Codes instead of one |
| TC-033673 | - | test case record [test_cases.jsonl line 304](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

[TC-033673](#tc-033673), [TC-033682](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L312), [TC-033691](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L320), [TC-033699](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L327), [TC-033707](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L334), [TC-033715](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L341)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033673](#tc-033673) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-033673.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json), [TD-TC-033673.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033673 | 2 | [TD-TC-033673.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-033673](#tc-033673), step 2, `TD-TC-033673.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d14"></a>

## Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 1 shown (33 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 33 test cases of the run with this defect (click to expand)</summary>

[TC-033442](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L103), [TC-033449](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L110), [TC-033450](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L111), [TC-033460](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L121), [TC-033487](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L147), [TC-033494](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L154), [TC-033495](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L155), [TC-033505](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L165), [TC-033526](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L185), [TC-033534](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L191), [TC-033544](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L199), [TC-033561](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L213), [TC-033569](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L219), [TC-033579](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L227), [TC-033596](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L241), [TC-033604](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L247), [TC-033614](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L255), [TC-033631](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L269), [TC-033639](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L275), [TC-033649](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L283), [TC-033787](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L400), [TC-033789](#tc-033789), [TC-033790](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L402), [TC-033791](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L403), [TC-033792](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L404), [TC-033794](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L406), [TC-033795](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L407), [TC-033796](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L408), [TC-033797](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L409), [TC-033798](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L410), [TC-033801](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L411), [TC-033802](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L412), [TC-033803](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L413)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-033789](#tc-033789) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-033789.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-033789 | - | test case record [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |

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
| Intended violation of a negative test (correct) | Account Number is not valid | [TC-033789](#tc-033789) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-033789.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit.`). |
| Information | Join Account Number and expiry with '=' in the wire message | [TC-033471](#tc-033471), [TC-033517](#tc-033517), [TC-033484](#tc-033484), [TC-033464](#tc-033464) | `5560899826011500 / 2808` | [TD-TC-033471.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json#L14), [TD-TC-033471.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560899826011500=2808. No change in the test data. |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-033484](#tc-033484) | `(empty)` | [TD-TC-033484.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-033793](#tc-033793) | `(absent)` | TD-TC-033793.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-033789"></a>

### TC-033789 (BR54_TS20_TC1) - Account Number one byte over its documented maximum length (24)

**Test name:** BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined. **What the test does:** step 1 sends `E011` (Balance Inquiry), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401) · **Every field against ATL105:** [Result_MD_Folder/TC-033789.md](Result_MD_Folder/TC-033789.md) · **Step-by-step guide:** [TC-033789-Manual-Validation.md](Manual%20Validation/TC-033789-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | The card data is empty (Card Discretionary Block Data) | Test data defect | `(empty)` | [TD-TC-033789.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Interlink Debit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-033789.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=81857A7F6F7CD725, 9F36=BA13, 9F37=7CA24704, 95=8000008000` | [TD-TC-033789.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 420300` | [TD-TC-033789.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033789.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `359B4D0F4ADED035EE4C4EF377CD7D638619` | [TD-TC-033789.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Account Number is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-033789.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit.`). |

<details><summary>Test data - actual, step 1: TD-TC-033789.json (click to expand)</summary>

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
      "EncryptedPINBlockData": "359B4D0F4ADED035EE4C4EF377CD7D638619",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "337891",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601119C01319F02060000000000009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260881857A7F6F7CD7259F2701809F3303E0F0C89F34034203009F3501229F3602BA139F37047CA247049F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-033789.json (changed lines end with //)</summary>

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
      "CardDiscretionaryBlockData": "",  // D-09: Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Interlink Debit test card. Until the card prof
      "EncryptedPINBlockData": "359B4D0F4ADED035EE4C4EF377CD7D638619",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "337891",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601119C01319F02060000000000009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260881857A7F6F7CD7259F2701809F3303E0F0C89F34034203009F3501229F3602BA139F37047CA247049F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-033471"></a>

### TC-033471 (BR54_TS7_TC34) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 132](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132) · **Every field against ATL105:** [Result_MD_Folder/TC-033471.md](Result_MD_Folder/TC-033471.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-033471.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-033471.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=864FC97583469B57, 9F36=347F, 9F37=BDC7CF13, 95=8000008000` | [TD-TC-033471.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `SCDOV4DY, G6M9GL7C, RCCLPZB6` | [TD-TC-033471.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033471.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L9), [TD-TC-033471.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560899826011500` | [TD-TC-033471.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28082011143896601710` | [TD-TC-033471.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `32959212FD97136724E018AB843D0E50C1EB` | [TD-TC-033471.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560899826011500` | [TD-TC-033471.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2808` | [TD-TC-033471.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-033471.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-033471.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560899826011500 / 2808` | [TD-TC-033471.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json#L14), [TD-TC-033471.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560899826011500=2808. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-033471.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5560899826011500",
      "CardDiscretionaryBlockData": "28082011143896601710",
      "EncryptedPINBlockData": "32959212FD97136724E018AB843D0E50C1EB",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334711",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608864FC97583469B579F2701809F3303E0F0C89F34034203009F3501229F3602347F9F3704BDC7CF139F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-033471.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560899826011500",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28082011143896601710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "32959212FD97136724E018AB843D0E50C1EB",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334711",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608864FC97583469B579F2701809F3303E0F0C89F34034203009F3501229F3602347F9F3704BDC7CF139F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-033471.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5560899826011500",
      "CardDiscretionaryBlockData": "2808",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334711",
      "ApprovalNumber": "RBQBUC",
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

<details open><summary>Test data - expected, step 2: TD-TC-033471.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560899826011500",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2808",  // INFO: the wire message sends AccountNumber '=' this value: 5560899826011500=2808; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334711",
      "ApprovalNumber": "RBQBUC",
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

<details><summary>Test data - actual, step 3: TD-TC-033471.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "SCDOV4DY",
      "SoftwareVersion": "G6M9GL7C",
      "FirmwareVersion": "RCCLPZB6",
      "SequenceNumber": "334712",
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

<details open><summary>Test data - expected, step 3: TD-TC-033471.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "SCDOV4DY",
      "SoftwareVersion": "G6M9GL7C",
      "FirmwareVersion": "RCCLPZB6",
      "SequenceNumber": "334712",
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

<a id="tc-033517"></a>

### TC-033517 (BR54_TS8_TC32) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 177](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L177) · **Every field against ATL105:** [Result_MD_Folder/TC-033517.md](Result_MD_Folder/TC-033517.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-033517.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-033517.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=BCECAE636CFD7F50, 9F36=E7BC, 9F37=C02C4F61, 95=8000008000` | [TD-TC-033517.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 420300` | [TD-TC-033517.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `ZOU6M1L7, OQA47359, IY0KZV4A` | [TD-TC-033517.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033517.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L9), [TD-TC-033517.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533442001748192` | [TD-TC-033517.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30072017403113872310` | [TD-TC-033517.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `5DA14F528FE3B9429A3EE43DD1764C0BF30C` | [TD-TC-033517.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533442001748192` | [TD-TC-033517.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3007` | [TD-TC-033517.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-033517.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-033517.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533442001748192 / 3007` | [TD-TC-033517.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json#L14), [TD-TC-033517.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533442001748192=3007. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-033517.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5533442001748192",
      "CardDiscretionaryBlockData": "30072017403113872310",
      "EncryptedPINBlockData": "5DA14F528FE3B9429A3EE43DD1764C0BF30C",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "335171",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BCECAE636CFD7F509F2701809F3303E0F0C89F34034203009F3501229F3602E7BC9F3704C02C4F619F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-033517.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533442001748192",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30072017403113872310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "5DA14F528FE3B9429A3EE43DD1764C0BF30C",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "335171",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BCECAE636CFD7F509F2701809F3303E0F0C89F34034203009F3501229F3602E7BC9F3704C02C4F619F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-033517.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5533442001748192",
      "CardDiscretionaryBlockData": "3007",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "335171",
      "ApprovalNumber": "JX1LCP",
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

<details open><summary>Test data - expected, step 2: TD-TC-033517.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533442001748192",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3007",  // INFO: the wire message sends AccountNumber '=' this value: 5533442001748192=3007; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "335171",
      "ApprovalNumber": "JX1LCP",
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

<details><summary>Test data - actual, step 3: TD-TC-033517.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "ZOU6M1L7",
      "SoftwareVersion": "OQA47359",
      "FirmwareVersion": "IY0KZV4A",
      "SequenceNumber": "335172",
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

<details open><summary>Test data - expected, step 3: TD-TC-033517.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "ZOU6M1L7",
      "SoftwareVersion": "OQA47359",
      "FirmwareVersion": "IY0KZV4A",
      "SequenceNumber": "335172",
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

<a id="tc-033484"></a>

### TC-033484 (BR54_TS7_TC46) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Interlink Debit card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C011` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L144) · **Every field against ATL105:** [Result_MD_Folder/TC-033484.md](Result_MD_Folder/TC-033484.md) · **Step-by-step guide:** [TC-033484-Manual-Validation.md](Manual%20Validation/TC-033484-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Interlink Debit card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L144) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033484.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533179455804077` | [TD-TC-033484.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3107` | [TD-TC-033484.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-033484.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533179455804077 / 3107` | [TD-TC-033484.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json#L14), [TD-TC-033484.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533179455804077=3107. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-033484.json (click to expand)</summary>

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
      "AccountNumber": "5533179455804077",
      "CardDiscretionaryBlockData": "3107",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334841",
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

<details open><summary>Test data - expected, step 1: TD-TC-033484.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533179455804077",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3107",  // INFO: the wire message sends AccountNumber '=' this value: 5533179455804077=3107; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334841",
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

<a id="tc-033464"></a>

### TC-033464 (BR54_TS7_TC27) - Valid flow: Authorization Only -> Purchase/Capture -> Time-out Reversal

**Test name:** BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code no response; step 3 sends `Z011` (Time-out Reversal), expected Response Code 0/2/3/4/5/6/7/8/9/B/C/D/E/F/G/H/J/K/L/N/O/S/T/U/V/W/X/Y.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125) · **Every field against ATL105:** [Result_MD_Folder/TC-033464.md](Result_MD_Folder/TC-033464.md) · **Step-by-step guide:** [TC-033464-Manual-Validation.md](Manual%20Validation/TC-033464-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | A Time-out Reversal is sent for a debit Completion | Test data defect | `Z (Time-out Reversal)` | [TD-TC-033464.step3.timeout-reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L10) → `Standard Message Data Segment → PromptCode` | Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be handled. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 3)` = `null` | test case record [test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125) → `expected_response.response_code (step 3)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-033464.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=7E2382C271B52304, 9F36=06B1, 9F37=F2E780F0, 95=8000008000` | [TD-TC-033464.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033464.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L9), [TD-TC-033464.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json#L9), [TD-TC-033464.step3.timeout-reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567994202982847` | [TD-TC-033464.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30032012516854105110` | [TD-TC-033464.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `751BF42D68E87F5AB8512D97BAA499AA1FB0` | [TD-TC-033464.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567994202982847` | [TD-TC-033464.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3003` | [TD-TC-033464.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567994202982847` | [TD-TC-033464.step3.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3003` | [TD-TC-033464.step3.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-033464.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567994202982847 / 3003` | [TD-TC-033464.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json#L14), [TD-TC-033464.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567994202982847=3003. No change in the test data. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567994202982847 / 3003` | [TD-TC-033464.step3.timeout-reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L14), [TD-TC-033464.step3.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567994202982847=3003. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-033464.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5567994202982847",
      "CardDiscretionaryBlockData": "30032012516854105110",
      "EncryptedPINBlockData": "751BF42D68E87F5AB8512D97BAA499AA1FB0",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334641",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087E2382C271B523049F2701809F3303E0F0C89F34034203009F3501229F360206B19F3704F2E780F09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-033464.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567994202982847",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30032012516854105110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "751BF42D68E87F5AB8512D97BAA499AA1FB0",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334641",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087E2382C271B523049F2701809F3303E0F0C89F34034203009F3501229F360206B19F3704F2E780F09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-033464.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5567994202982847",
      "CardDiscretionaryBlockData": "3003",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334641",
      "ApprovalNumber": "LONTFG",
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

<details open><summary>Test data - expected, step 2: TD-TC-033464.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567994202982847",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3003",  // INFO: the wire message sends AccountNumber '=' this value: 5567994202982847=3003; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334641",
      "ApprovalNumber": "LONTFG",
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

<details><summary>Test data - actual, step 3: TD-TC-033464.step3.timeout-reversal.json (click to expand)</summary>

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
      "AccountNumber": "5567994202982847",
      "CardDiscretionaryBlockData": "3003",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334641",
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

<details open><summary>Test data - expected, step 3: TD-TC-033464.step3.timeout-reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567994202982847",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3003",  // INFO: the wire message sends AccountNumber '=' this value: 5567994202982847=3003; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334641",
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

<a id="tc-033472"></a>

### TC-033472 (BR54_TS7_TC35) - Running total / state: Authorization Only approved -> Totals Request

**Test name:** BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 133](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L133) · **Every field against ATL105:** [Result_MD_Folder/TC-033472.md](Result_MD_Folder/TC-033472.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Card Label (Totals) is not valid | Test data defect | `AO  ` | [TD-TC-033472.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00000000` | [TD-TC-033472.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json#L5) → `Totals Data Segment` | Leave out the AO bucket and send Grand Total 00000000 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-033472.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=1358004B26770558, 9F36=6C22, 9F37=316BDD0E, 95=8000008000` | [TD-TC-033472.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `LQOY92KG, 8KFZ7U1O, 1KB08MU6` | [TD-TC-033472.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033472.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560968824346836` | [TD-TC-033472.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30092014062191772610` | [TD-TC-033472.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `22829DBA602DB4D01F32F1DB754CAC81D141` | [TD-TC-033472.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-033472.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5560968824346836",
      "CardDiscretionaryBlockData": "30092014062191772610",
      "EncryptedPINBlockData": "22829DBA602DB4D01F32F1DB754CAC81D141",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334721",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601139C01009F02060000000015009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081358004B267705589F2701809F3303E0F0C89F34034203009F3501229F36026C229F3704316BDD0E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-033472.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560968824346836",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30092014062191772610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "22829DBA602DB4D01F32F1DB754CAC81D141",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "334721",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601139C01009F02060000000015009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081358004B267705589F2701809F3303E0F0C89F34034203009F3501229F36026C229F3704316BDD0E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-033472.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "LQOY92KG",
      "SoftwareVersion": "8KFZ7U1O",
      "FirmwareVersion": "1KB08MU6",
      "SequenceNumber": "334722",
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

<details open><summary>Test data - expected, step 2: TD-TC-033472.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "LQOY92KG",
      "SoftwareVersion": "8KFZ7U1O",
      "FirmwareVersion": "1KB08MU6",
      "SequenceNumber": "334722",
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

<a id="tc-033793"></a>

### TC-033793 (BR54_TS2_TC1) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 405](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L405) · **Every field against ATL105:** [Result_MD_Folder/TC-033793.md](Result_MD_Folder/TC-033793.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-033793.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033793.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-033793.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-033793.json (click to expand)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601209C01009F02060000000000009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F5FE9F64C04752369F2701809F3303E0F0C89F34034203009F3501229F36026CEA9F3704BA41FABF9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-033793.json (changed lines end with //)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601209C01009F02060000000000009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F5FE9F64C04752369F2701809F3303E0F0C89F34034203009F3501229F36026CEA9F3704BA41FABF9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-033673"></a>

### TC-033673 (BR54_TS13_TC10) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7011` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 304](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304) · **Every field against ATL105:** [Result_MD_Folder/TC-033673.md](Result_MD_Folder/TC-033673.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 304](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-033673.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=884A91E02990FA1F, 9F36=A55E, 9F37=D9915465, 95=8000008000` | [TD-TC-033673.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `TJATN4OK, VCH3WG9P, 7GKQBBNX` | [TD-TC-033673.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-033673.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532768244074306` | [TD-TC-033673.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27042011702312913910` | [TD-TC-033673.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `82CFC3FEFB9F6ACA06CEB248E07067BAC8D2` | [TD-TC-033673.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-033673.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-033673.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5532768244074306",
      "CardDiscretionaryBlockData": "27042011702312913910",
      "EncryptedPINBlockData": "82CFC3FEFB9F6ACA06CEB248E07067BAC8D2",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "336731",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601169C01209F02060000000015009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608884A91E02990FA1F9F2701809F3303E0F0C89F34034203009F3501229F3602A55E9F3704D99154659F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-033673.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532768244074306",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27042011702312913910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "82CFC3FEFB9F6ACA06CEB248E07067BAC8D2",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "336731",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601169C01209F02060000000015009F03060000000000009F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608884A91E02990FA1F9F2701809F3303E0F0C89F34034203009F3501229F3602A55E9F3704D99154659F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-033673.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "TJATN4OK",
      "SoftwareVersion": "VCH3WG9P",
      "FirmwareVersion": "7GKQBBNX",
      "SequenceNumber": "336732",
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

<details open><summary>Test data - expected, step 2: TD-TC-033673.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "TJATN4OK",
      "SoftwareVersion": "VCH3WG9P",
      "FirmwareVersion": "7GKQBBNX",
      "SequenceNumber": "336732",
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

1. **Other negative tests that break a second rule besides the one under test** - open [TC-033789](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401) and read the test name and objective, then open [TD-TC-033789.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `(empty)`; expected: Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's Interlink Debit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.
2. **Totals Request does not match the transactions of the flow** - open [TC-033471](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-033471.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
3. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-033484](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L144) and read the test name and objective, then open test case record [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L144) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Interlink Debit card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-033789](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401) and read the test name and objective, then open [TD-TC-033789.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-033464](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125) and read the test name and objective, then open [TD-TC-033464.step3.timeout-reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L10) → `Standard Message Data Segment → PromptCode`: actual `Z (Time-out Reversal)`; expected: Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be handled.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-033793](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L405) and read the test name and objective, then open [TD-TC-033793.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033793.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **EMV chip data is generated, not captured from a card or simulator** - open [TC-033789](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401) and read the test name and objective, then open [TD-TC-033789.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-033789](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401) and read the test name and objective, then open [TD-TC-033789.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData`: actual `359B4D0F4ADED035EE4C4EF377CD7D638619`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Other points to confirm** - open [TC-033471](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open TD-TC-033471.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
10. **Totals Request device versions are generated placeholders** - open [TC-033471](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-033471.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5) → `Totals Data Segment`: actual `SCDOV4DY, G6M9GL7C, RCCLPZB6`; expected: Use the versions of the certified device that runs the test.
11. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-033471](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-033471.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5) → `Totals Data Segment`: actual `DB  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-033464](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125) and read the test name and objective, then open test case record [test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125) → `expected_response.response_code (step 3)`: actual `expected_response.response_code (step 3)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-033673](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304) and read the test name and objective, then open [TD-TC-033673.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-033789](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401) and read the test name and objective, then open test case record [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401) → `spec_basis[1]`: actual `spec_basis[1]` = `p.363: "Account Number: ANS max 24"`; expected: Quote the text exactly as it appears on the page.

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
| I-01 | Terminal Identifier is a generated placeholder | 410 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 12 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 33 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 168 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 146 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 412 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 48 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-05 | Other points to confirm | 23 | - | - | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 6 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 6 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 32 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (666), 105 (48), 111 (667), 130 (169). Appendix I tables sent in Segment 111: 003 (8), 005 (667), 006 (6), 007 (6), 009 (6), 012 (6), 014 (6), 018 (6), 028 (4), 029 (4), 030 (170), 031 (667), 032 (1), 040 (6), 041 (6), 042 (6), 055 (6), 060 (6), 082 (6).

6 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [new in v2026-5]: "Discover Original/Estimated Auth and all subsequent txns (Incremental Auths, partial/full reversals, IA completions) → Table 082 Terminal Transaction Number (length 004) mandatory (new v2026-5) pI-87–pI-88" - about info table I-082
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `interlink_debit:main:20261130-171120-5c73b8` - 18 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: NEEDS_SME 6 · COMPLIANT 5 · CONFIRMED 4 · REJECTED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `b10b3e45` | **COMPLIANT** | TC-033334 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-033334.step1.purchase.json, TD-TC-033334.step2.reversal.json and its sidecar. The test case is a Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier (BR54_TS1_TC3), not an Incremental Authorization s | copilot |
| 2 | `213881cd` | **COMPLIANT** | TC-033334 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-033334.step1.purchase.json, TD-TC-033334.step2.reversal.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `68cd963d` | **COMPLIANT** | TC-033341 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 6785` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-033341.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR54_TS1_TC10) request sends Table 082 with length 004 (6785, an awaited client value). The mandate is for Discover only; the Interlink Debit request carries the table in t | copilot |
| 4 | `be4cfdbe` | **NEEDS_SME** | TC-033341 | NONE | Segment 111 -> Table 082 | `6785; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-033341.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `59f6176c` | **COMPLIANT** | TC-033341 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 6785` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-033341.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the Interlink Debit request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `469632ea` | **COMPLIANT** | TC-033485 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-033485.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `af9d6f22` | **NEEDS_SME** | TC-033789 | D-09 (CARD_DATA_MISSING) | Segment 100 -> CardDiscretionaryBlockData | `(empty); Table 005=071` | BUYPASS-confirmed card data for a chip-read balance inquiry whose Account Number is deliberately oversized | - | medium | Worklist main C1: Opened TD-TC-033789.json and its sidecar. The negative objective is 'Account Number one byte over its documented maximum length (24)'; the empty Card Discretionary Block Data would be a second violation only if a chip-read request must carry card data in Element 12, which the compe | copilot |
| 8 | `77223f14` | **CONFIRMED** | TC-033471 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `DB count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 9 | `b381a5a9` | **REJECTED** | TC-033484 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Interlink Debit card (transaction not supported) -> dec` | Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction | - | high | Worklist main C3: Opened TD-TC-033484.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Interlink Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 10 | `9861b1b4` | **CONFIRMED** | TC-033464 | D-11 (DEBIT_COMPLETION_TOR) | Step 3 Segment 100 -> PromptCode | `Z011 (Time-out Reversal of the step 2 debit Completion)` | No Time-out Reversal of a debit Completion (reverse the Authorization Only, or change the flow) | - | high | Worklist main C4: Opened TD-TC-033464.step1.auth-only.json, TD-TC-033464.step2.completion.json, TD-TC-033464.step3.timeout-reversal.json and their sidecars: an Authorization Only, its debit Completion and then a Time-out Reversal of that Completion. The debit section of ATL105 states that this is no | copilot |
| 11 | `b78dfbfe` | **REJECTED** | TC-033793 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C5: Opened TD-TC-033793.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 12 | `8b0542e5` | **NEEDS_SME** | TC-033464 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-033464.step1.auth-only | copilot |
| 13 | `794b82e8` | **NEEDS_SME** | TC-033464 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C7: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-033464.step1.auth-only.json, TD-TC-033464.step2.completi | copilot |
| 14 | `d52ecc95` | **NEEDS_SME** | TC-033471 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `DB  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C8: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-033471.step1.aut | copilot |
| 15 | `085af039` | **NEEDS_SME** | TC-033673 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C9: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-033673.step1.return.json, TD-TC-033673.step2.totals.json. | copilot |
| 16 | `fe90cdaf` | **CONFIRMED** | TC-033334 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5533033734017516` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-033334.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 17 | `8b0906b9` | **CONFIRMED** | TC-033336 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5561347517143819` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-033336.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 18 | `dae35bf4` | **REJECTED** | TC-033472 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'AO'` | 'AO' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P5 (FIELD_105_13, not in the worklist): opened TD-TC-033472.step1.auth-only.json, TD-TC-033472.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The valida | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 2]: "carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14"
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [result 3]: "Table 082 Terminal Transaction Number (length 004) mandatory"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 4]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 5]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 6]: "Table 032 sub-table 11 → Reserved"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 8]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.95** [result 9]: "The following point-of-sale transactions are supported for debit card processing:"
- **ATL105 2026-3, PDF p.95** [result 10]: "Time-out Reversal for debit Completion transaction is not supported."
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 14]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 15]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.69** [result 18]: "AO Authorization only"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,502 files with their SHA-256; 1,502 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl) | `4b024adbf61a7b66…` | yes |
| [test_data/TD-TC-033789.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033789.json) | `fad2638cae8b4f96…` | yes |
| [test_data/TD-TC-033471.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json) | `b959718f78999242…` | yes |
| [test_data/TD-TC-033471.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json) | `7e7fde4909818ccd…` | yes |
| [test_data/TD-TC-033471.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json) | `047720ab8f7b5e19…` | yes |
| [test_data/TD-TC-033517.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step1.auth-only.json) | `d77e1186c8279a00…` | yes |
| [test_data/TD-TC-033517.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step2.completion.json) | `8660a70e95a8bce0…` | yes |
| [test_data/TD-TC-033517.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033517.step3.totals.json) | `cba609016ec15b93…` | yes |
| [test_data/TD-TC-033484.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033484.json) | `40fe40cfea1379d8…` | yes |
| [test_data/TD-TC-033464.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json) | `cee8146f8e854c2f…` | yes |
| [test_data/TD-TC-033464.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json) | `4cb997eba0335669…` | yes |
| [test_data/TD-TC-033464.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json) | `93a1104b1843e7e3…` | yes |
| [test_data/TD-TC-033472.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step1.auth-only.json) | `74707a79ce04d80b…` | yes |
| [test_data/TD-TC-033472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033472.step2.totals.json) | `898e85d616b377df…` | yes |
| [test_data/TD-TC-033793.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033793.json) | `da65bdc049b7a3c8…` | yes |
| [test_data/TD-TC-033673.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step1.return.json) | `db16b531fb500521…` | yes |
| [test_data/TD-TC-033673.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033673.step2.totals.json) | `63b7060bc3ea0d4e…` | yes |

The other 699 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-033789.md](Result_MD_Folder/TC-033789.md) | BR54_TS20_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033471.md](Result_MD_Folder/TC-033471.md) | BR54_TS7_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033517.md](Result_MD_Folder/TC-033517.md) | BR54_TS8_TC32: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033484.md](Result_MD_Folder/TC-033484.md) | BR54_TS7_TC46: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033464.md](Result_MD_Folder/TC-033464.md) | BR54_TS7_TC27: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033472.md](Result_MD_Folder/TC-033472.md) | BR54_TS7_TC35: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033793.md](Result_MD_Folder/TC-033793.md) | BR54_TS2_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-033673.md](Result_MD_Folder/TC-033673.md) | BR54_TS13_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-033789-Manual-Validation.md](Manual%20Validation/TC-033789-Manual-Validation.md) | BR54_TS20_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-033484-Manual-Validation.md](Manual%20Validation/TC-033484-Manual-Validation.md) | BR54_TS7_TC46: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-033464-Manual-Validation.md](Manual%20Validation/TC-033464-Manual-Validation.md) | BR54_TS7_TC27: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\interlink_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\interlink_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 413 test cases of the run; this sheet covers the test cases above.

