# ECA/ TeleCheck Service Check run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md](ECA_TeleCheck_Service_Check_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `eca_telecheck_service_check` (main run, 178 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [eca_telecheck_service_check](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-afcbdad2d0` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-016671](#tc-016671), [TC-016809](#tc-016809), [TC-016665](#tc-016665), [TC-016697](#tc-016697), [TC-016678](#tc-016678), [TC-016808](#tc-016808), [TC-016604](#tc-016604), [TC-016619](#tc-016619), [TC-016651](#tc-016651), [TC-016815](#tc-016815), [TC-016675](#tc-016675) |
| AI result | FAIL 10 · REVIEW 1 |
| Readiness | 11 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (178 test cases, 186 test data files: FAIL 177 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `eca_telecheck_service_check:main:20261130-174118-cdc250`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | no D-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | 4 test case(s) still have C-02 | **Still open** |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 27-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 27-11 (839 TCs) | this run (178 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 6 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 11 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 166 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 4 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 5 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 30 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 63 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 56 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 8 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 177 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 1 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 0 | **fixed** |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 0 | **fixed** |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 0 | **fixed** |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 0 | **fixed** |

New in this run: **C-02**. Gone: D-13, Q-02, S-01, S-02, S-05, S-06.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 361 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 339 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 22 |

## Defects in this sheet

**In the run** = test cases of the whole run (178) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 11 | 4 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Totals Request does not match the transactions of the flow](#d2) | 6 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [3. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d3) | 4 | 2 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 63 | 5 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 166 | 6 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 1 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. EMV chip data is generated, not captured from a card or simulator](#d7) | 56 | 3 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [8. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d8) | 177 | 10 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [9. Totals Request device versions are generated placeholders](#d9) | 8 | 3 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [10. Expected Response Code not stated for a step, or several codes accepted](#d10) | 5 | 1 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [11. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d11) | 31 | 3 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 4 shown (11 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 11 test cases of the run with this defect (click to expand)</summary>

[TC-016671](#tc-016671), [TC-016676](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L66), [TC-016678](#tc-016678), [TC-016681](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L71), [TC-016807](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L171), [TC-016808](#tc-016808), [TC-016809](#tc-016809), [TC-016810](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L174), [TC-016811](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L175), [TC-016812](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L176), [TC-016816](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L178)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016671](#tc-016671) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L61)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture without Use Unique ID (Universal Unique Identifier not returned) → approved | Response / oracle check: Purchase/Capture without Table 028 Use Unique ID -> Universal Unique Identifier not returned | [TD-TC-016671.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016671.json) |
| [TC-016809](#tc-016809) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined | Required field EMV Chip Data Length omitted | [TD-TC-016809.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json) |
| [TC-016678](#tc-016678) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supported) -> declined | [TD-TC-016678.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016678.json) |
| [TC-016808](#tc-016808) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined | Check Data Segment (segment 110) omitted where p.244 requires it | [TD-TC-016808.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016671 | 1 | TD-TC-016671.json | `ECA/TeleCheck Service Transaction Request` | The file is not a Financial Transaction Request |
| TC-016809 | 1 | [TD-TC-016809.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L10) → `Standard Message Data Segment → PromptCode` | `0041` | Prompt Code is not valid |
| TC-016678 | 1 | TD-TC-016678.json | `ECA/TeleCheck Service Transaction Request` | The file is not a Financial Transaction Request |
| TC-016808 | 1 | TD-TC-016808.json | `ECA/TeleCheck Service Transaction Request` | The file is not a Financial Transaction Request |

### Expected behavior

- Regenerate the test data file.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.

### Why this is a defect

- The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.
- '0041' has Card Type '041', not 020 (Credit).

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63." ([ATL105 text line 7891](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7891))
- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))

**Test data excerpt - [TC-016809](#tc-016809), step 1, `TD-TC-016809.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
```

<a id="d2"></a>

## Defect 2: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (6 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-016665](#tc-016665), [TC-016697](#tc-016697), [TC-016718](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L99), [TC-016738](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L114), [TC-016757](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L129), [TC-016778](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L144)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016665](#tc-016665) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016665.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json), [TD-TC-016665.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json) |
| [TC-016697](#tc-016697) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016697.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json), [TD-TC-016697.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016665 | 2 | [TD-TC-016665.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00001500` | The totals do not match the transactions of the flow |
| TC-016697 | 2 | [TD-TC-016697.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00001500` | The totals do not match the transactions of the flow |

### Expected behavior

- Count 00001, amount 00000000, grand total 00000000

### Why this is a defect

- Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $0.00: count +1, amount +$0.00. Card Type Total Amount should be 00000000 ($0.00), the file has 00001500; Grand Total should be 00000000, the file has 00001500.

**BA explanation:** "The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason."

### Acceptance criteria

- Card bucket count/amount and Grand Total are computed from the approved steps of the flow; an Authorization Only goes to the AO bucket; a bucket with net count 0 is not sent.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3729](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3729))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3731](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3731))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-016665](#tc-016665), step 2, `TD-TC-016665.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00000000, grand total 00000000
```

<a id="d3"></a>

## Defect 3: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 2 shown (4 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11))

<details><summary>All 4 test cases of the run with this defect (click to expand)</summary>

[TC-016678](#tc-016678), [TC-016807](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L171), [TC-016808](#tc-016808), [TC-016812](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L176)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016678](#tc-016678) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supported) -> declined | [TD-TC-016678.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016678.json) |
| [TC-016808](#tc-016808) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined | Check Data Segment (segment 110) omitted where p.244 requires it | [TD-TC-016808.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016678 | - | test case record [test_cases.jsonl line 68](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |
| TC-016808 | - | test case record [test_cases.jsonl line 172](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) → `test_objective` | `test_objective` = `Check Data Segment (segment 110) omitted where p.244 requires it`; expected Response Code `1`; `spec_basis[0]` = p.244: "Required for Number manually keyed check data." | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-016678](#tc-016678), step 1, `TD-TC-016678.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"ECA/TeleCheck Service Transaction Request": {
// expected
"ECA/TeleCheck Service Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 5 shown (63 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 63 test cases of the run with this defect (click to expand)</summary>

[TC-016604](#tc-016604), [TC-016605](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L2), [TC-016606](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L3), [TC-016607](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L4), [TC-016608](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L5), [TC-016609](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L6), [TC-016610](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L7), [TC-016611](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L8), [TC-016612](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L9), [TC-016613](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L10), [TC-016614](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L11), [TC-016615](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L12), [TC-016616](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L13), [TC-016617](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L14), [TC-016618](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L15), [TC-016619](#tc-016619), [TC-016620](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L17), [TC-016621](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L18), [TC-016622](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L19), [TC-016623](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L20), [TC-016624](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L21), [TC-016625](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L22), [TC-016627](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L23), [TC-016628](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L24), [TC-016629](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L25), [TC-016630](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L26), [TC-016631](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L27), [TC-016632](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L28), [TC-016633](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L29), [TC-016634](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L30), [TC-016635](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L31), [TC-016636](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L32), [TC-016637](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L33), [TC-016638](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L34), [TC-016639](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L35), [TC-016640](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L36), [TC-016641](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L37), [TC-016642](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L38), [TC-016643](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L39), [TC-016644](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L40), [TC-016645](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L41), [TC-016646](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L42), [TC-016647](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L43), [TC-016648](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L44), [TC-016650](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L45), [TC-016665](#tc-016665), [TC-016697](#tc-016697), [TC-016718](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L99), [TC-016738](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L114), [TC-016757](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L129), [TC-016778](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L144), [TC-016784](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L148), [TC-016785](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L149), [TC-016791](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L155), [TC-016792](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L156), [TC-016793](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L157), [TC-016794](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L158), [TC-016800](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L164), [TC-016801](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L165), [TC-016809](#tc-016809), [TC-016810](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L174), [TC-016811](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L175), [TC-016816](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L178)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016809](#tc-016809) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined | Required field EMV Chip Data Length omitted | [TD-TC-016809.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json) |
| [TC-016665](#tc-016665) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016665.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json), [TD-TC-016665.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json) |
| [TC-016697](#tc-016697) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016697.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json), [TD-TC-016697.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json) |
| [TC-016604](#tc-016604) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-016604.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json) |
| [TC-016619](#tc-016619) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016619.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json), [TD-TC-016619.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016809 | - | [TD-TC-016809.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-016665 | - | [TD-TC-016665.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-016697 | - | [TD-TC-016697.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-016604 | - | [TD-TC-016604.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-016619 | - | [TD-TC-016619.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-016809](#tc-016809), step 1, `TD-TC-016809.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "088",
// expected
"SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d5"></a>

## Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 6 shown (166 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 166 test cases of the run with this defect (click to expand)</summary>

[TC-016604](#tc-016604), [TC-016605](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L2), [TC-016606](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L3), [TC-016607](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L4), [TC-016608](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L5), [TC-016609](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L6), [TC-016610](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L7), [TC-016611](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L8), [TC-016612](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L9), [TC-016613](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L10), [TC-016614](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L11), [TC-016615](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L12), [TC-016616](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L13), [TC-016617](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L14), [TC-016618](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L15), [TC-016619](#tc-016619), [TC-016620](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L17), [TC-016621](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L18), [TC-016622](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L19), [TC-016623](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L20), [TC-016624](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L21), [TC-016625](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L22), [TC-016627](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L23), [TC-016628](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L24), [TC-016629](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L25), [TC-016630](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L26), [TC-016631](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L27), [TC-016632](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L28), [TC-016633](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L29), [TC-016634](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L30), [TC-016635](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L31), [TC-016636](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L32), [TC-016637](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L33), [TC-016638](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L34), [TC-016639](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L35), [TC-016640](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L36), [TC-016641](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L37), [TC-016642](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L38), [TC-016643](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L39), [TC-016644](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L40), [TC-016645](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L41), [TC-016646](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L42), [TC-016647](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L43), [TC-016648](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L44), [TC-016650](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L45), [TC-016651](#tc-016651), [TC-016653](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L47), [TC-016654](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L48), [TC-016655](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L49), [TC-016656](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L50), [TC-016657](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L51), [TC-016659](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L52), [TC-016660](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L53), [TC-016661](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L54), [TC-016662](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L55), [TC-016663](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L56), [TC-016665](#tc-016665), [TC-016666](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L58), [TC-016667](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L59), [TC-016668](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L60), [TC-016672](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L62), [TC-016673](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L63), [TC-016674](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L64), [TC-016675](#tc-016675), [TC-016677](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L67), [TC-016679](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L69), [TC-016680](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L70), [TC-016682](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L72), [TC-016683](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L73), [TC-016685](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L74), [TC-016686](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L75), [TC-016687](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L76), [TC-016688](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L77), [TC-016689](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L78), [TC-016691](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L79), [TC-016692](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L80), [TC-016693](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L81), [TC-016694](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L82), [TC-016695](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L83), [TC-016697](#tc-016697), [TC-016698](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L85), [TC-016699](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L86), [TC-016700](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L87), [TC-016703](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L88), [TC-016705](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L89), [TC-016706](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L90), [TC-016707](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L91), [TC-016708](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L92), [TC-016709](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L93), [TC-016711](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L94), [TC-016712](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L95), [TC-016713](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L96), [TC-016714](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L97), [TC-016716](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L98), [TC-016718](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L99), [TC-016719](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L100), [TC-016720](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L101), [TC-016721](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L102), [TC-016724](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L103), [TC-016726](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L104), [TC-016727](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L105), [TC-016728](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L106), [TC-016729](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L107), [TC-016730](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L108), [TC-016732](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L109), [TC-016733](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L110), [TC-016734](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L111), [TC-016735](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L112), [TC-016736](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L113), [TC-016738](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L114), [TC-016739](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L115), [TC-016740](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L116), [TC-016741](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L117), [TC-016744](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L118), [TC-016746](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L119), [TC-016747](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L120), [TC-016748](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L121), [TC-016749](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L122), [TC-016750](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L123), [TC-016752](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L124), [TC-016753](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L125), [TC-016754](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L126), [TC-016755](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L127), [TC-016756](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L128), [TC-016757](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L129), [TC-016758](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L130), [TC-016759](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L131), [TC-016763](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L132), [TC-016764](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L133), [TC-016766](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L134), [TC-016767](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L135), [TC-016768](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L136), [TC-016769](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L137), [TC-016770](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L138), [TC-016772](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L139), [TC-016773](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L140), [TC-016774](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L141), [TC-016775](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L142), [TC-016776](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L143), [TC-016778](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L144), [TC-016779](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L145), [TC-016780](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L146), [TC-016781](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L147), [TC-016784](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L148), [TC-016785](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L149), [TC-016786](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L150), [TC-016787](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L151), [TC-016788](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L152), [TC-016789](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L153), [TC-016790](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L154), [TC-016791](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L155), [TC-016792](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L156), [TC-016793](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L157), [TC-016794](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L158), [TC-016795](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L159), [TC-016796](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L160), [TC-016797](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L161), [TC-016798](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L162), [TC-016799](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L163), [TC-016800](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L164), [TC-016801](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L165), [TC-016802](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L166), [TC-016803](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L167), [TC-016804](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L168), [TC-016805](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L169), [TC-016806](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L170)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016665](#tc-016665) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016665.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json), [TD-TC-016665.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json) |
| [TC-016697](#tc-016697) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016697.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json), [TD-TC-016697.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json) |
| [TC-016604](#tc-016604) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-016604.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json) |
| [TC-016619](#tc-016619) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016619.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json), [TD-TC-016619.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json) |
| [TC-016651](#tc-016651) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L46)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-016651.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016651.json) |
| [TC-016675](#tc-016675) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved | Happy path: Merchandise Return as described on p.72 (support to confirm) | [TD-TC-016675.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016675.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016665 | 1 | TD-TC-016665.step1.purchase.json | `ECA/TeleCheck Service Transaction Request` | The file is not a Financial Transaction Request |
| TC-016665 | 2 | [TD-TC-016665.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `CK  ` | Card Label (Totals) is not valid |
| TC-016697 | 1 | TD-TC-016697.step1.purchase.json | `ECA/TeleCheck Service Transaction Request` | The file is not a Financial Transaction Request |
| TC-016697 | 2 | [TD-TC-016697.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `CK  ` | Card Label (Totals) is not valid |
| TC-016604 | 1 | [TD-TC-016604.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L10) → `Standard Message Data Segment → PromptCode` | `0041` | Prompt Code is not valid |
| TC-016619 | 1 | [TD-TC-016619.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0041` | Prompt Code is not valid |
| TC-016619 | 2 | [TD-TC-016619.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `CK  ` | Card Label (Totals) is not valid |
| TC-016651 | 1 | TD-TC-016651.json | `ECA/TeleCheck Service Transaction Request` | The file is not a Financial Transaction Request |
| TC-016675 | 1 | TD-TC-016675.json | `ECA/TeleCheck Service Transaction Request` | The file is not a Financial Transaction Request |

### Expected behavior

- Regenerate the test data file.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.

### Why this is a defect

- The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.
- 'CK  ' is not the CC bucket of a MasterCard Credit card.
- '0041' has Card Type '041', not 020 (Credit).

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63." ([ATL105 text line 7891](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7891))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))

**Test data excerpt - [TC-016665](#tc-016665), step 2, `TD-TC-016665.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 20
"CardLabel": "CK  ",
// expected
"CardLabel": "CK  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (1 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-016815](#tc-016815)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016815](#tc-016815) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L177)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-016815.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016815.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016815 | 1 | [TD-TC-016815.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016815.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 3 shown (56 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 56 test cases of the run with this defect (click to expand)</summary>

[TC-016604](#tc-016604), [TC-016605](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L2), [TC-016606](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L3), [TC-016607](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L4), [TC-016608](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L5), [TC-016609](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L6), [TC-016610](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L7), [TC-016611](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L8), [TC-016612](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L9), [TC-016613](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L10), [TC-016614](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L11), [TC-016615](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L12), [TC-016616](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L13), [TC-016617](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L14), [TC-016618](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L15), [TC-016619](#tc-016619), [TC-016620](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L17), [TC-016621](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L18), [TC-016622](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L19), [TC-016623](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L20), [TC-016624](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L21), [TC-016625](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L22), [TC-016627](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L23), [TC-016628](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L24), [TC-016629](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L25), [TC-016630](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L26), [TC-016631](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L27), [TC-016632](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L28), [TC-016633](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L29), [TC-016634](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L30), [TC-016635](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L31), [TC-016636](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L32), [TC-016637](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L33), [TC-016638](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L34), [TC-016639](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L35), [TC-016640](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L36), [TC-016641](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L37), [TC-016642](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L38), [TC-016643](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L39), [TC-016644](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L40), [TC-016645](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L41), [TC-016646](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L42), [TC-016647](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L43), [TC-016648](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L44), [TC-016650](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L45), [TC-016784](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L148), [TC-016785](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L149), [TC-016791](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L155), [TC-016792](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L156), [TC-016793](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L157), [TC-016794](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L158), [TC-016800](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L164), [TC-016801](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L165), [TC-016809](#tc-016809), [TC-016810](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L174), [TC-016811](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L175)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016809](#tc-016809) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined | Required field EMV Chip Data Length omitted | [TD-TC-016809.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json) |
| [TC-016604](#tc-016604) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-016604.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json) |
| [TC-016619](#tc-016619) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016619.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json), [TD-TC-016619.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016809 | - | [TD-TC-016809.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-016809 | - | [TD-TC-016809.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=39A6E97B059815FC, 9F36=06C8, 9F37=8D809EC1, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-016604 | - | [TD-TC-016604.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-016604 | - | [TD-TC-016604.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=C7574D8812AD6E06, 9F36=0A26, 9F37=B62F6601, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-016619 | - | [TD-TC-016619.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-016619 | - | [TD-TC-016619.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=7EE28D4D5F97D0E3, 9F36=87DC, 9F37=B5790E8A, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

<a id="d8"></a>

## Defect 8: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 10 shown (177 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 177 test cases of the run with this defect (click to expand)</summary>

[TC-016604](#tc-016604), [TC-016605](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L2), [TC-016606](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L3), [TC-016607](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L4), [TC-016608](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L5), [TC-016609](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L6), [TC-016610](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L7), [TC-016611](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L8), [TC-016612](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L9), [TC-016613](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L10), [TC-016614](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L11), [TC-016615](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L12), [TC-016616](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L13), [TC-016617](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L14), [TC-016618](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L15), [TC-016619](#tc-016619), [TC-016620](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L17), [TC-016621](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L18), [TC-016622](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L19), [TC-016623](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L20), [TC-016624](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L21), [TC-016625](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L22), [TC-016627](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L23), [TC-016628](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L24), [TC-016629](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L25), [TC-016630](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L26), [TC-016631](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L27), [TC-016632](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L28), [TC-016633](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L29), [TC-016634](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L30), [TC-016635](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L31), [TC-016636](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L32), [TC-016637](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L33), [TC-016638](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L34), [TC-016639](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L35), [TC-016640](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L36), [TC-016641](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L37), [TC-016642](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L38), [TC-016643](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L39), [TC-016644](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L40), [TC-016645](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L41), [TC-016646](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L42), [TC-016647](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L43), [TC-016648](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L44), [TC-016650](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L45), [TC-016651](#tc-016651), [TC-016653](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L47), [TC-016654](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L48), [TC-016655](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L49), [TC-016656](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L50), [TC-016657](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L51), [TC-016659](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L52), [TC-016660](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L53), [TC-016661](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L54), [TC-016662](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L55), [TC-016663](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L56), [TC-016665](#tc-016665), [TC-016666](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L58), [TC-016667](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L59), [TC-016668](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L60), [TC-016671](#tc-016671), [TC-016672](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L62), [TC-016673](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L63), [TC-016674](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L64), [TC-016675](#tc-016675), [TC-016676](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L66), [TC-016677](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L67), [TC-016678](#tc-016678), [TC-016679](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L69), [TC-016680](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L70), [TC-016681](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L71), [TC-016682](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L72), [TC-016683](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L73), [TC-016685](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L74), [TC-016686](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L75), [TC-016687](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L76), [TC-016688](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L77), [TC-016689](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L78), [TC-016691](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L79), [TC-016692](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L80), [TC-016693](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L81), [TC-016694](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L82), [TC-016695](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L83), [TC-016697](#tc-016697), [TC-016698](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L85), [TC-016699](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L86), [TC-016700](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L87), [TC-016703](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L88), [TC-016705](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L89), [TC-016706](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L90), [TC-016707](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L91), [TC-016708](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L92), [TC-016709](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L93), [TC-016711](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L94), [TC-016712](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L95), [TC-016713](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L96), [TC-016714](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L97), [TC-016716](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L98), [TC-016718](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L99), [TC-016719](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L100), [TC-016720](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L101), [TC-016721](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L102), [TC-016724](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L103), [TC-016726](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L104), [TC-016727](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L105), [TC-016728](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L106), [TC-016729](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L107), [TC-016730](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L108), [TC-016732](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L109), [TC-016733](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L110), [TC-016734](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L111), [TC-016735](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L112), [TC-016736](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L113), [TC-016738](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L114), [TC-016739](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L115), [TC-016740](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L116), [TC-016741](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L117), [TC-016744](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L118), [TC-016746](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L119), [TC-016747](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L120), [TC-016748](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L121), [TC-016749](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L122), [TC-016750](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L123), [TC-016752](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L124), [TC-016753](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L125), [TC-016754](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L126), [TC-016755](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L127), [TC-016756](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L128), [TC-016757](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L129), [TC-016758](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L130), [TC-016759](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L131), [TC-016763](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L132), [TC-016764](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L133), [TC-016766](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L134), [TC-016767](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L135), [TC-016768](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L136), [TC-016769](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L137), [TC-016770](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L138), [TC-016772](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L139), [TC-016773](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L140), [TC-016774](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L141), [TC-016775](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L142), [TC-016776](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L143), [TC-016778](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L144), [TC-016779](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L145), [TC-016780](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L146), [TC-016781](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L147), [TC-016784](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L148), [TC-016785](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L149), [TC-016786](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L150), [TC-016787](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L151), [TC-016788](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L152), [TC-016789](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L153), [TC-016790](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L154), [TC-016791](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L155), [TC-016792](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L156), [TC-016793](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L157), [TC-016794](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L158), [TC-016795](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L159), [TC-016796](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L160), [TC-016797](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L161), [TC-016798](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L162), [TC-016799](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L163), [TC-016800](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L164), [TC-016801](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L165), [TC-016802](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L166), [TC-016803](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L167), [TC-016804](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L168), [TC-016805](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L169), [TC-016806](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L170), [TC-016807](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L171), [TC-016808](#tc-016808), [TC-016809](#tc-016809), [TC-016810](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L174), [TC-016811](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L175), [TC-016812](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L176), [TC-016816](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L178)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016671](#tc-016671) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L61)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture without Use Unique ID (Universal Unique Identifier not returned) → approved | Response / oracle check: Purchase/Capture without Table 028 Use Unique ID -> Universal Unique Identifier not returned | [TD-TC-016671.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016671.json) |
| [TC-016809](#tc-016809) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined | Required field EMV Chip Data Length omitted | [TD-TC-016809.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json) |
| [TC-016665](#tc-016665) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016665.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json), [TD-TC-016665.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json) |
| [TC-016697](#tc-016697) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016697.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json), [TD-TC-016697.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json) |
| [TC-016678](#tc-016678) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supported) -> declined | [TD-TC-016678.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016678.json) |
| [TC-016808](#tc-016808) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined | Check Data Segment (segment 110) omitted where p.244 requires it | [TD-TC-016808.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json) |
| [TC-016604](#tc-016604) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-016604.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json) |
| [TC-016619](#tc-016619) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016619.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json), [TD-TC-016619.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json) |
| [TC-016651](#tc-016651) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L46)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-016651.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016651.json) |
| [TC-016675](#tc-016675) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved | Happy path: Merchandise Return as described on p.72 (support to confirm) | [TD-TC-016675.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016675.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016671 | 1 | [TD-TC-016671.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016671.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568780988382206` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016671 | 1 | [TD-TC-016671.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016671.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27031011607560218810` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016809 | 1 | [TD-TC-016809.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533501130721345` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016809 | 1 | [TD-TC-016809.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32122019066819964710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016665 | 1 | [TD-TC-016665.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565098271394629` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016665 | 1 | [TD-TC-016665.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27071015465203149010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016697 | 1 | [TD-TC-016697.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560931173060051` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016697 | 1 | [TD-TC-016697.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27072017178246418310` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016678 | 1 | [TD-TC-016678.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016678.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560892788284504` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016678 | 1 | [TD-TC-016678.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016678.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2902` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016808 | 1 | [TD-TC-016808.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json#L14) → `Standard Message Data Segment → AccountNumber` | `5569992530530906` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016808 | 1 | [TD-TC-016808.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1032` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016604 | 1 | [TD-TC-016604.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560964278540875` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016604 | 1 | [TD-TC-016604.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27092015127333912110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016619 | 1 | [TD-TC-016619.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533370431121476` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016619 | 1 | [TD-TC-016619.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31122011016353045410` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016651 | 1 | [TD-TC-016651.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016651.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568780988382206` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016651 | 1 | [TD-TC-016651.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016651.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27031011607560218810` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016675 | 1 | [TD-TC-016675.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016675.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533698667832386` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016675 | 1 | [TD-TC-016675.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016675.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32021010064976979910` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-016671.meta.json lists AccountNumber = '5568780988382206' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568780988382206'.
- Declared stand-in: test_data_meta/TD-TC-016671.meta.json lists CardDiscretionaryBlockData = '27031011607560218810' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '27031011607560218810'.
- Declared stand-in: test_data_meta/TD-TC-016665.step1.purchase.meta.json lists AccountNumber = '5565098271394629' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5565098271394629'.
- Declared stand-in: test_data_meta/TD-TC-016665.step1.purchase.meta.json lists CardDiscretionaryBlockData = '27071015465203149010' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '27071015465203149010'.
- Declared stand-in: test_data_meta/TD-TC-016678.meta.json lists CardDiscretionaryBlockData = '2902' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2902'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-016671](#tc-016671), step 1, `TD-TC-016671.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5568780988382206",
// expected
"AccountNumber": "5568780988382206",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "27031011607560218810",
// expected
"CardDiscretionaryBlockData": "27031011607560218810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 3 shown (8 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-016619](#tc-016619), [TC-016644](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L40), [TC-016665](#tc-016665), [TC-016697](#tc-016697), [TC-016718](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L99), [TC-016738](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L114), [TC-016757](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L129), [TC-016778](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L144)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016665](#tc-016665) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016665.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json), [TD-TC-016665.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json) |
| [TC-016697](#tc-016697) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016697.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json), [TD-TC-016697.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json) |
| [TC-016619](#tc-016619) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-016619.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json), [TD-TC-016619.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016665 | 2 | [TD-TC-016665.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json#L5) → `Totals Data Segment` | `9I3ASGCK, 1PH4P1IX, MI803LQF` | The device version fields of the Totals Request are generated values |
| TC-016697 | 2 | [TD-TC-016697.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json#L5) → `Totals Data Segment` | `OAIU8UAG, SMU1CVDG, 98G8ALBP` | The device version fields of the Totals Request are generated values |
| TC-016619 | 2 | [TD-TC-016619.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json#L5) → `Totals Data Segment` | `L692CVBG, J6EXQRGV, M3JMLVG0` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-016665](#tc-016665), step 2, `TD-TC-016665.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00000000, grand total 00000000
```

<a id="d10"></a>

## Defect 10: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 1 shown (5 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 5 test cases of the run with this defect (click to expand)</summary>

[TC-016675](#tc-016675), [TC-016677](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L67), [TC-016679](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L69), [TC-016680](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L70), [TC-016682](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L72)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016675](#tc-016675) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved | Happy path: Merchandise Return as described on p.72 (support to confirm) | [TD-TC-016675.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016675.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016675 | - | test case record [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d11"></a>

## Defect 11: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 3 shown (31 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 31 test cases of the run with this defect (click to expand)</summary>

[TC-016605](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L2), [TC-016612](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L9), [TC-016613](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L10), [TC-016617](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L14), [TC-016629](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L25), [TC-016636](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L32), [TC-016637](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L33), [TC-016641](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L37), [TC-016651](#tc-016651), [TC-016659](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L52), [TC-016663](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L56), [TC-016683](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L73), [TC-016691](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L79), [TC-016695](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L83), [TC-016703](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L88), [TC-016711](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L94), [TC-016716](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L98), [TC-016724](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L103), [TC-016732](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L109), [TC-016736](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L113), [TC-016744](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L118), [TC-016752](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L124), [TC-016756](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L128), [TC-016764](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L133), [TC-016772](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L139), [TC-016776](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L143), [TC-016808](#tc-016808), [TC-016809](#tc-016809), [TC-016810](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L174), [TC-016811](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L175), [TC-016816](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L178)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016809](#tc-016809) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined | Required field EMV Chip Data Length omitted | [TD-TC-016809.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json) |
| [TC-016808](#tc-016808) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined | Check Data Segment (segment 110) omitted where p.244 requires it | [TD-TC-016808.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json) |
| [TC-016651](#tc-016651) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L46)) | `pending_sme` | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-016651.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016651.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016809 | - | test case record [test_cases.jsonl line 173](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) → `spec_basis[1]` | `spec_basis[1]` = `p.477: "EMV Chip Data Length: N max 3"` | The quote cited for p.477 is not word-for-word in ATL105 |
| TC-016808 | - | test case record [test_cases.jsonl line 172](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) → `spec_basis[0]` | `spec_basis[0]` = `p.244: "Required for Number manually keyed check data."` | The quote cited for p.244 is not word-for-word in ATL105 |
| TC-016651 | - | test case record [test_cases.jsonl line 46](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L46) → `spec_basis[8]` | `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response.".
- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "EMV Chip Data Length: N max 3" for p.477. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Element 189 EMV Chip Data Length (Chapter 13), PDF p.477 (printed 13-137): "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ([ATL105 text line 26410](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L26410))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Same request as TC-016651 (BR13_TS3_TC2) | [TC-016671](#tc-016671) | `expected 0 vs 0` | TD-TC-016671.json vs TD-TC-016651.json | Check the difference on the device / in the response; optionally use another card. No change in the test data. |
| Intended violation of a negative test (correct) | EMV Chip Data Length (Element 189) does not match the chip data | [TC-016809](#tc-016809) | `` | [TD-TC-016809.json line 53](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L53) → `EMV Request Data Segment → EMVChipDataLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `147`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-016815](#tc-016815) | `(absent)` | TD-TC-016815.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-016671"></a>

### TC-016671 (BR13_TS3_TC17) - Response / oracle check: Purchase/Capture without Table 028 Use Unique ID -> Universal Unique Identifier not returned

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture without Use Unique ID (Universal Unique Identifier not returned) → approved. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 61](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L61) · **Every field against ATL105:** [Result_MD_Folder/TC-016671.md](Result_MD_Folder/TC-016671.md) · **Step-by-step guide:** [TC-016671-Manual-Validation.md](Manual%20Validation/TC-016671-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | The file is not a Financial Transaction Request | Test data defect | `ECA/TeleCheck Service Transaction Request` | TD-TC-016671.json | Regenerate the test data file. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568780988382206` | [TD-TC-016671.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016671.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27031011607560218810` | [TD-TC-016671.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016671.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Same request as TC-016651 (BR13_TS3_TC2) | Information | `expected 0 vs 0` | TD-TC-016671.json vs TD-TC-016651.json | Check the difference on the device / in the response; optionally use another card. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-016671.json (click to expand)</summary>

```json
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5568780988382206",
      "CardDiscretionaryBlockData": "27031011607560218810",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166711",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016671.json (changed lines end with //)</summary>

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5568780988382206",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27031011607560218810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166711",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<a id="tc-016809"></a>

### TC-016809 (BR13_TS1_TC1) - Required field EMV Chip Data Length omitted

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 173](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) · **Every field against ATL105:** [Result_MD_Folder/TC-016809.md](Result_MD_Folder/TC-016809.md) · **Step-by-step guide:** [TC-016809-Manual-Validation.md](Manual%20Validation/TC-016809-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0041` | [TD-TC-016809.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| Q-03 | The quote cited for p.477 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.477: "EMV Chip Data Length: N max 3"` | test case record [test_cases.jsonl line 173](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) → `spec_basis[1]` | Quote the text exactly as it appears: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response.". |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-016809.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=39A6E97B059815FC, 9F36=06C8, 9F37=8D809EC1, 95=8000008000` | [TD-TC-016809.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016809.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533501130721345` | [TD-TC-016809.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32122019066819964710` | [TD-TC-016809.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | EMV Chip Data Length (Element 189) does not match the chip data | Intended violation of a negative test (correct) | `` | [TD-TC-016809.json line 53](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L53) → `EMV Request Data Segment → EMVChipDataLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `147`). |

<details><summary>Test data - actual, step 1: TD-TC-016809.json (click to expand)</summary>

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
      "AccountNumber": "5533501130721345",
      "CardDiscretionaryBlockData": "32122019066819964710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168091",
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
      "SegmentLength": "0201",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260839A6E97B059815FC9F2701809F3303E0F0C89F34035E03029F3501229F360206C89F37048D809EC19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016809.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5533501130721345",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32122019066819964710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168091",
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
      "SegmentLength": "0201",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "",  // N-01: different from step None ('147') on purpose - the rule this negative test breaks; keep
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260839A6E97B059815FC9F2701809F3303E0F0C89F34035E03029F3501229F360206C89F37048D809EC19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-016665"></a>

### TC-016665 (BR13_TS3_TC13) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 57](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) · **Every field against ATL105:** [Result_MD_Folder/TC-016665.md](Result_MD_Folder/TC-016665.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | The file is not a Financial Transaction Request | Test data defect | `ECA/TeleCheck Service Transaction Request` | TD-TC-016665.step1.purchase.json | Regenerate the test data file. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `CK  ` | [TD-TC-016665.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00001500` | [TD-TC-016665.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00000000, grand total 00000000 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `9I3ASGCK, 1PH4P1IX, MI803LQF` | [TD-TC-016665.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016665.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565098271394629` | [TD-TC-016665.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27071015465203149010` | [TD-TC-016665.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-016665.step1.purchase.json (click to expand)</summary>

```json
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5565098271394629",
      "CardDiscretionaryBlockData": "27071015465203149010",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166651",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "Q3DP2734AE0B4Y6UVM49IPGIGQYVAVE26KWKZF2K0SEATVC0YH",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6125271447",
      "CustomerLastName": "WV1WRDAGDUDBA6FFPEZ71OUO",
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
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "1880340947",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "8WWA0Z86WWC5YKGYPJ67Q1V8G",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016665.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5565098271394629",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27071015465203149010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166651",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "Q3DP2734AE0B4Y6UVM49IPGIGQYVAVE26KWKZF2K0SEATVC0YH",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6125271447",
      "CustomerLastName": "WV1WRDAGDUDBA6FFPEZ71OUO",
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
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "1880340947",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "8WWA0Z86WWC5YKGYPJ67Q1V8G",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-016665.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "9I3ASGCK",
      "SoftwareVersion": "1PH4P1IX",
      "FirmwareVersion": "MI803LQF",
      "SequenceNumber": "166652",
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

<details open><summary>Test data - expected, step 2: TD-TC-016665.step2.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00000000, grand total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "9I3ASGCK",
      "SoftwareVersion": "1PH4P1IX",
      "FirmwareVersion": "MI803LQF",
      "SequenceNumber": "166652",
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

<a id="tc-016697"></a>

### TC-016697 (BR13_TS4_TC12) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 84](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84) · **Every field against ATL105:** [Result_MD_Folder/TC-016697.md](Result_MD_Folder/TC-016697.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | The file is not a Financial Transaction Request | Test data defect | `ECA/TeleCheck Service Transaction Request` | TD-TC-016697.step1.purchase.json | Regenerate the test data file. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `CK  ` | [TD-TC-016697.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00001500` | [TD-TC-016697.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00000000, grand total 00000000 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `OAIU8UAG, SMU1CVDG, 98G8ALBP` | [TD-TC-016697.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016697.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560931173060051` | [TD-TC-016697.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27072017178246418310` | [TD-TC-016697.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-016697.step1.purchase.json (click to expand)</summary>

```json
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5560931173060051",
      "CardDiscretionaryBlockData": "27072017178246418310",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166971",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "NH2C6N9YHJYY06ALJ5150I1JIXDIJAOO4YY8JWRZS8CBVUB10N",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "0281402566",
      "CustomerLastName": "7LTXFFAZQ6BYJ455YIQS1V70",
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
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "0550179824",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "QTHKCADJL4FCGRW9N95X7C0S9",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016697.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5560931173060051",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27072017178246418310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166971",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "NH2C6N9YHJYY06ALJ5150I1JIXDIJAOO4YY8JWRZS8CBVUB10N",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "0281402566",
      "CustomerLastName": "7LTXFFAZQ6BYJ455YIQS1V70",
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
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "0550179824",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "QTHKCADJL4FCGRW9N95X7C0S9",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-016697.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "OAIU8UAG",
      "SoftwareVersion": "SMU1CVDG",
      "FirmwareVersion": "98G8ALBP",
      "SequenceNumber": "166972",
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

<details open><summary>Test data - expected, step 2: TD-TC-016697.step2.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00000000, grand total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "OAIU8UAG",
      "SoftwareVersion": "SMU1CVDG",
      "FirmwareVersion": "98G8ALBP",
      "SequenceNumber": "166972",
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

<a id="tc-016678"></a>

### TC-016678 (BR13_TS3_TC24) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C041` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 68](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68) · **Every field against ATL105:** [Result_MD_Folder/TC-016678.md](Result_MD_Folder/TC-016678.md) · **Step-by-step guide:** [TC-016678-Manual-Validation.md](Manual%20Validation/TC-016678-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | The file is not a Financial Transaction Request | Test data defect | `ECA/TeleCheck Service Transaction Request` | TD-TC-016678.json | Regenerate the test data file. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 68](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560892788284504` | [TD-TC-016678.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016678.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2902` | [TD-TC-016678.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016678.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-016678.json (click to expand)</summary>

```json
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "C",
        "CardType": "041"
      },
      "AccountNumber": "5560892788284504",
      "CardDiscretionaryBlockData": "2902",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166781",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016678.json (changed lines end with //)</summary>

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "C",
        "CardType": "041"
      },
      "AccountNumber": "5560892788284504",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2902",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166781",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<a id="tc-016808"></a>

### TC-016808 (BR13_TS5_TC1) - Check Data Segment (segment 110) omitted where p.244 requires it

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 172](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) · **Every field against ATL105:** [Result_MD_Folder/TC-016808.md](Result_MD_Folder/TC-016808.md) · **Step-by-step guide:** [TC-016808-Manual-Validation.md](Manual%20Validation/TC-016808-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | The file is not a Financial Transaction Request | Test data defect | `ECA/TeleCheck Service Transaction Request` | TD-TC-016808.json | Regenerate the test data file. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Check Data Segment (segment 110) omitted where p.244 requires it`; expected Response Code `1`; `spec_basis[0]` = p.244: "Required for Number manually keyed check data." | test case record [test_cases.jsonl line 172](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) → `test_objective` | Remove the test or rewrite it around a rule ATL105 states. |
| Q-03 | The quote cited for p.244 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.244: "Required for Number manually keyed check data."` | test case record [test_cases.jsonl line 172](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569992530530906` | [TD-TC-016808.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1032` | [TD-TC-016808.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-016808.json (click to expand)</summary>

```json
{
  "ECA/TeleCheck Service Transaction Request": {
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
      "AccountNumber": "5569992530530906",
      "CardDiscretionaryBlockData": "1032",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168081",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "7415024941",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "O9O3UMSHL49JADT1I172DTC4A",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016808.json (changed lines end with //)</summary>

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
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
      "AccountNumber": "5569992530530906",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1032",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168081",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "7415024941",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "O9O3UMSHL49JADT1I172DTC4A",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<a id="tc-016604"></a>

### TC-016604 (BR13_TS1_TC4) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-016604.md](Result_MD_Folder/TC-016604.md) · **Step-by-step guide:** [TC-016604-Manual-Validation.md](Manual%20Validation/TC-016604-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0041` | [TD-TC-016604.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-016604.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=C7574D8812AD6E06, 9F36=0A26, 9F37=B62F6601, 95=8000008000` | [TD-TC-016604.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016604.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560964278540875` | [TD-TC-016604.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27092015127333912110` | [TD-TC-016604.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-016604.json (click to expand)</summary>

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
      "AccountNumber": "5560964278540875",
      "CardDiscretionaryBlockData": "27092015127333912110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166041",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C7574D8812AD6E069F2701809F3303E0F0C89F34035E03029F3501229F36020A269F3704B62F66019F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016604.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560964278540875",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27092015127333912110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166041",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C7574D8812AD6E069F2701809F3303E0F0C89F34035E03029F3501229F36020A269F3704B62F66019F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-016619"></a>

### TC-016619 (BR13_TS1_TC19) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 16](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16) · **Every field against ATL105:** [Result_MD_Folder/TC-016619.md](Result_MD_Folder/TC-016619.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0041` | [TD-TC-016619.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `CK  ` | [TD-TC-016619.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-016619.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=7EE28D4D5F97D0E3, 9F36=87DC, 9F37=B5790E8A, 95=8000008000` | [TD-TC-016619.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `L692CVBG, J6EXQRGV, M3JMLVG0` | [TD-TC-016619.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016619.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533370431121476` | [TD-TC-016619.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31122011016353045410` | [TD-TC-016619.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-016619.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5533370431121476",
      "CardDiscretionaryBlockData": "31122011016353045410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166191",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087EE28D4D5F97D0E39F2701809F3303E0F0C89F34035E03029F3501229F360287DC9F3704B5790E8A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016619.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533370431121476",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31122011016353045410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166191",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087EE28D4D5F97D0E39F2701809F3303E0F0C89F34035E03029F3501229F360287DC9F3704B5790E8A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-016619.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "L692CVBG",
      "SoftwareVersion": "J6EXQRGV",
      "FirmwareVersion": "M3JMLVG0",
      "SequenceNumber": "166192",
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

<details open><summary>Test data - expected, step 2: TD-TC-016619.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "L692CVBG",
      "SoftwareVersion": "J6EXQRGV",
      "FirmwareVersion": "M3JMLVG0",
      "SequenceNumber": "166192",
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

<a id="tc-016651"></a>

### TC-016651 (BR13_TS3_TC2) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved. **What the test does:** step 1 sends `0041` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 46](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L46) · **Every field against ATL105:** [Result_MD_Folder/TC-016651.md](Result_MD_Folder/TC-016651.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | The file is not a Financial Transaction Request | Test data defect | `ECA/TeleCheck Service Transaction Request` | TD-TC-016651.json | Regenerate the test data file. |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 46](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L46) → `spec_basis[8]` | Quote the text exactly as it appears on the page. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568780988382206` | [TD-TC-016651.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016651.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27031011607560218810` | [TD-TC-016651.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016651.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-016651.json (click to expand)</summary>

```json
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5568780988382206",
      "CardDiscretionaryBlockData": "27031011607560218810",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166511",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016651.json (changed lines end with //)</summary>

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "5568780988382206",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27031011607560218810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166511",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<a id="tc-016815"></a>

### TC-016815 (BR13_TS2_TC2) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 177](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L177) · **Every field against ATL105:** [Result_MD_Folder/TC-016815.md](Result_MD_Folder/TC-016815.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-016815.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016815.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-016815.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-016815.json (click to expand)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087E439CF73A8278279F2701809F3303E0F0C89F34035E03029F3501229F360241019F37042DD9A4C69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016815.json (changed lines end with //)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087E439CF73A8278279F2701809F3303E0F0C89F34035E03029F3501229F360241019F37042DD9A4C69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-016675"></a>

### TC-016675 (BR13_TS3_TC21) - Happy path: Merchandise Return as described on p.72 (support to confirm)

**Test name:** BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved. **What the test does:** step 1 sends `7041` (Merchandise return), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65) · **Every field against ATL105:** [Result_MD_Folder/TC-016675.md](Result_MD_Folder/TC-016675.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | The file is not a Financial Transaction Request | Test data defect | `ECA/TeleCheck Service Transaction Request` | TD-TC-016675.json | Regenerate the test data file. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533698667832386` | [TD-TC-016675.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016675.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32021010064976979910` | [TD-TC-016675.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016675.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-016675.json (click to expand)</summary>

```json
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "041"
      },
      "AccountNumber": "5533698667832386",
      "CardDiscretionaryBlockData": "32021010064976979910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166751",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016675.json (changed lines end with //)</summary>

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "041"
      },
      "AccountNumber": "5533698667832386",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32021010064976979910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "166751",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Other negative tests that break a second rule besides the one under test** - open [TC-016671](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L61) and read the test name and objective, then open TD-TC-016671.json: actual `ECA/TeleCheck Service Transaction Request`; expected: Regenerate the test data file.
2. **Totals Request does not match the transactions of the flow** - open [TC-016665](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) and read the test name and objective, then open [TD-TC-016665.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00001500, grand total 00001500`; expected: Count 00001, amount 00000000, grand total 00000000
3. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-016678](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68) and read the test name and objective, then open test case record [test_cases.jsonl line 68](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-016809](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) and read the test name and objective, then open [TD-TC-016809.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-016665](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) and read the test name and objective, then open TD-TC-016665.step1.purchase.json: actual `ECA/TeleCheck Service Transaction Request`; expected: Regenerate the test data file.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-016815](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L177) and read the test name and objective, then open [TD-TC-016815.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016815.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **EMV chip data is generated, not captured from a card or simulator** - open [TC-016809](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) and read the test name and objective, then open [TD-TC-016809.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-016671](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L61) and read the test name and objective, then open [TD-TC-016671.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016671.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5568780988382206`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Totals Request device versions are generated placeholders** - open [TC-016665](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) and read the test name and objective, then open [TD-TC-016665.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json#L5) → `Totals Data Segment`: actual `9I3ASGCK, 1PH4P1IX, MI803LQF`; expected: Use the versions of the certified device that runs the test.
10. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-016675](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open test case record [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65) → `expected_response.response_code (step 1)`: actual `expected_response.response_code (step 1)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
11. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-016809](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) and read the test name and objective, then open test case record [test_cases.jsonl line 173](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) → `spec_basis[1]`: actual `spec_basis[1]` = `p.477: "EMV Chip Data Length: N max 3"`; expected: Quote the text exactly as it appears: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response.".

## Summary for BA

**11 defects in 11 of the 11 test cases; 5 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 2 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Other negative tests that break a second rule besides the one under test - 4 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 5 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 6 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (3); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (10); Totals Request device versions are generated placeholders (3); Expected Response Code not stated for a step, or several codes accepted (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (3).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 11 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 6 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 4 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 63 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 166 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 1 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 56 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 177 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 8 | - | SEG-RULE-055, SEG-RULE-056 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 5 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| Q-03 | Quote is not word-for-word | 30 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (177), 105 (8), 110 (118), 111 (178), 113 (120), 130 (57). Appendix I tables sent in Segment 111: 003 (10), 004 (1), 005 (178), 006 (8), 007 (7), 012 (8), 014 (8), 018 (8), 027 (8), 030 (74), 031 (178), 032 (16), 040 (2), 041 (8), 042 (8), 049 (15), 055 (8), 060 (8).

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
Run key `eca_telecheck_service_check:main:20261130-174118-cdc250` - 21 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:39: NEEDS_SME 9 · REJECTED 6 · COMPLIANT 3 · CONFIRMED 2 · NEW_DEFECT 1. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `56b83fd4` | **COMPLIANT** | TC-016604 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-016604.json and its sidecar. The test case is a Purchase/Capture approved (BR13_TS1_TC4), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `2379596b` | **COMPLIANT** | TC-016604 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-016604.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `bb274ed6` | **COMPLIANT** | TC-016682 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A3: Opened TD-TC-016682.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 4 | `d292bd2f` | **NEEDS_SME** | TC-016744 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A4: Opened TD-TC-016744.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 5 | `db399b2d` | **NEEDS_SME** | TC-016744 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A5: Opened TD-TC-016744.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 6 | `bf0b38da` | **NEEDS_SME** | TC-016744 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A6: Opened TD-TC-016744.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 7 | `76fe2418` | **NEEDS_SME** | TC-016744 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A7: Opened TD-TC-016744.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `3e2625a3` | **NEEDS_SME** | TC-016744 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A8: Opened TD-TC-016744.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `dcdeafc3` | **NEEDS_SME** | TC-016744 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A9: Opened TD-TC-016744.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `2af392fa` | **NEEDS_SME** | TC-016744 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A10: Opened TD-TC-016744.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `c83c4235` | **REJECTED** | TC-016671 | D-09 (MESSAGE_TYPE) | Message type (test data root) | `ECA/TeleCheck Service Transaction Request` | ECA/TeleCheck Service Transaction Request (as sent) | - | high | Worklist main C1: Opened TD-TC-016671.json. The validator accepts only 'Financial Transaction Request' or 'EMV Financial Transaction Request', but this is a test of ECA TeleCheck Service Check and Section 11.3 defines a separate ECA/TeleCheck service transaction request for it, so the message type i | copilot |
| 12 | `e290cebe` | **REJECTED** | TC-016665 | D-01 (TOTALS_FLOW_MISMATCH) | Step 2 Segment 105 -> totals | `CK count 00001, amount 00001500, grand total 00001500` | count 00001, amount 00001500, grand total 00001500 for this flow (as sent) | - | high | Worklist main C2: Opened all 2 requests and sidecars and recomputed the Section 9.2 effect (step1 type 0 purchase 1500): the file's totals (count 00001, amount 00001500, grand total 00001500) match it. The validator counts the ECA/TeleCheck Service Transaction Request as $0.00, but a Purchase/Captur | copilot |
| 13 | `7393cf83` | **REJECTED** | TC-016678 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ECA/ TeleCheck Service Check card (transaction not supp` | Keep the negative test: Mail/Phone Reversal is not a supported check transaction | - | high | Worklist main C3: Opened TD-TC-016678.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of ECA TeleCheck Service Check: the check list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 14 | `abaed23e` | **REJECTED** | TC-016604 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0041 (card type 041)` | An Appendix E-2b financial card type of the check family (041 is listed as '041 Certegy (Formerly Telecredit) Check'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-016604.json. The validator expects card type 020 (Credit) on every request, but this is a ECA TeleCheck Service Check test and Appendix E-2b lists 041 as a financial Prompt Code card type of the check family; the 'not 020' finding is a framework false positive for this | copilot |
| 15 | `90b49cdf` | **REJECTED** | TC-016815 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C5: Opened TD-TC-016815.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 16 | `f14e191a` | **NEEDS_SME** | TC-016675 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-016675.json. | copilot |
| 17 | `c2f0e84f` | **CONFIRMED** | TC-016604 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560964278540875` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-016604.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 18 | `d68ab701` | **CONFIRMED** | TC-016671 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5568780988382206` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-016671.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 19 | `497d0f9d` | **NEEDS_SME** | TC-016604 | C-05 | Segment 100 -> PromptCode -> CardType | `0041 (041 Certegy (Formerly Telecredit) Check); card type 041 in 177 of 177 test data files with a financial Prompt Code` | The Appendix E-2b card type BUYPASS uses for ECA TeleCheck Service Check (Appendix E-2b also lists 046 ECA/TeleCheck® Service) | - | medium | Additional review (not in the worklist): opened TD-TC-016604.json and counted the card types of the network's test data. This is the ECA TeleCheck Service Check business requirement (Appendix C authorizer 09 ECA/TeleCheck® Service Check), but its requests use the card type that Appendix E-2b assigns | copilot |
| 20 | `2cec9606` | **REJECTED** | TC-016619 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'CK'` | 'CK' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P7 (FIELD_105_13, not in the worklist): opened TD-TC-016619.step1.purchase.json, TD-TC-016619.step2.totals.json. The totals request (line 20) uses the 'CK' category and check transactions, which Section 9.2 groups under 'CK'. The validator expects the CC bucket of | copilot |
| 21 | `91029688` | **NEW_DEFECT** | TC-016665 | NEW | Step 2 Segment 105 -> CardLabel | `'CK  '` | 'ECA ' for the ECA TeleCheck Service Check transactions of this flow | - | high | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-016665.step1.purchase.json, TD-TC-016665.step2.totals.json. The financial steps are ECA TeleCheck Serv | copilot |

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
- **ATL105 2026-3, PDF p.173** [result 11]: "The ECA/ TeleCheck® Service Transaction Request contains three data sections"
- **ATL105 2026-3, PDF p.70** [result 12]: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total."
- **ATL105 2026-3, PDF p.130** [result 13]: "The following transaction is supported for check processing:"
- **compendium p.274** [result 14]: "041 Certegy (Formerly Telecredit) Check"
- **compendium p.274** [result 19]: "041 Certegy (Formerly Telecredit) Check"
- **ATL105 2026-3, PDF p.69** [result 20]: "CK Check"
- **ATL105 2026-3, PDF p.69** [result 21]: "ECA ECA/ TeleCheck® service"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 443 files with their SHA-256; 443 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl) | `3ca0113621250550…` | yes |
| [test_data/TD-TC-016671.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016671.json) | `b2f0f9bc176e268a…` | yes |
| [test_data/TD-TC-016809.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json) | `45a37710b544dad2…` | yes |
| [test_data/TD-TC-016665.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json) | `b437422b01b221b3…` | yes |
| [test_data/TD-TC-016665.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json) | `62ab6d7072aa7bf7…` | yes |
| [test_data/TD-TC-016697.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json) | `edc3fb9cafc8c822…` | yes |
| [test_data/TD-TC-016697.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json) | `073053368a8a25a6…` | yes |
| [test_data/TD-TC-016678.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016678.json) | `e2bc4689f0f2df79…` | yes |
| [test_data/TD-TC-016808.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json) | `7175795b0857cd00…` | yes |
| [test_data/TD-TC-016604.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json) | `4e5713b7d736df10…` | yes |
| [test_data/TD-TC-016619.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json) | `97d7cbb86870c8c0…` | yes |
| [test_data/TD-TC-016619.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json) | `6d5243d4d7b998f5…` | yes |
| [test_data/TD-TC-016651.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016651.json) | `073a66dca9b6308f…` | yes |
| [test_data/TD-TC-016815.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016815.json) | `78607e4e74ce8a99…` | yes |
| [test_data/TD-TC-016675.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016675.json) | `4ed66f6fe86fbd8e…` | yes |

The other 172 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-016671.md](Result_MD_Folder/TC-016671.md) | BR13_TS3_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016809.md](Result_MD_Folder/TC-016809.md) | BR13_TS1_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016665.md](Result_MD_Folder/TC-016665.md) | BR13_TS3_TC13: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016697.md](Result_MD_Folder/TC-016697.md) | BR13_TS4_TC12: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016678.md](Result_MD_Folder/TC-016678.md) | BR13_TS3_TC24: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016808.md](Result_MD_Folder/TC-016808.md) | BR13_TS5_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016604.md](Result_MD_Folder/TC-016604.md) | BR13_TS1_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016619.md](Result_MD_Folder/TC-016619.md) | BR13_TS1_TC19: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016651.md](Result_MD_Folder/TC-016651.md) | BR13_TS3_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016815.md](Result_MD_Folder/TC-016815.md) | BR13_TS2_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016675.md](Result_MD_Folder/TC-016675.md) | BR13_TS3_TC21: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-016671-Manual-Validation.md](Manual%20Validation/TC-016671-Manual-Validation.md) | BR13_TS3_TC17: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-016809-Manual-Validation.md](Manual%20Validation/TC-016809-Manual-Validation.md) | BR13_TS1_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-016678-Manual-Validation.md](Manual%20Validation/TC-016678-Manual-Validation.md) | BR13_TS3_TC24: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-016808-Manual-Validation.md](Manual%20Validation/TC-016808-Manual-Validation.md) | BR13_TS5_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-016604-Manual-Validation.md](Manual%20Validation/TC-016604-Manual-Validation.md) | BR13_TS1_TC4: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\eca_telecheck_service_check --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\eca_telecheck_service_check" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc --sheet ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md`. The validator ran on all 178 test cases of the run; this sheet covers the test cases above.

