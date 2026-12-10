# MasterCard Credit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [MasterCard_Credit_Defect_Sheet_Easy_Read.md](MasterCard_Credit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `mastercard_credit` (main run, 839 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [mastercard_credit](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-942cca839b` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-009723](#tc-009723), [TC-009729](#tc-009729), [TC-009730](#tc-009730), [TC-009226](#tc-009226), [TC-009250](#tc-009250), [TC-009135](#tc-009135), [TC-009227](#tc-009227), [TC-009719](#tc-009719), [TC-009388](#tc-009388), [TC-008874](#tc-008874), [TC-009434](#tc-009434) |
| AI result | FAIL 7 · BLOCKED 3 · REVIEW 1 |
| Readiness | 5 `needs_client_input`, 5 `requires_review`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `mastercard_credit:main:20261130-165005-eff5e6`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | no D-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | no C-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 27-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 27-11 (839 TCs) | this run (839 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 28 | same |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 3 | same |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 11 | same |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 4 | same |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 299 | same |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 1 | same |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 44 | same |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 51 | same |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 838 | same |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 243 | same |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 74 | same |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 102 | same |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 49 | same |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 95 | same |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 10 | same |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 86 | same |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: none. Gone: none.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 215 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 190 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 25 |

## Defects in this sheet

**In the run** = test cases of the whole run (839) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 3 | 3 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Card read from the chip or stripe, but the card data is only an MMYY expiry](#d2) | 4 | 2 | Test data defect | D-13 (also in 27-11 (4 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 28 | 3 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 838 | 10 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 11 | 2 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 49 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed](#d7) | 10 | 1 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (10 test cases)) | Medium |
| [8. EMV chip data is generated, not captured from a card or simulator](#d8) | 243 | 7 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [9. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d9) | 102 | 1 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [10. Other points to confirm](#d10) | 76 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [11. Totals Request device versions are generated placeholders](#d11) | 74 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [12. Totals: Authorization Only (AO) bucket after the flow](#d12) | 10 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [13. Expiry format for stored credentials (entry mode 10) not stated](#d13) | 95 | 1 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [14. Expected Response Code not stated for a step, or several codes accepted](#d14) | 299 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [15. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d15) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [16. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d16) | 95 | 3 | Citation issue | Q-03, Q-02 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (3 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 3 test cases of the run with this defect (click to expand)</summary>

[TC-009723](#tc-009723), [TC-009729](#tc-009729), [TC-009730](#tc-009730)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009723](#tc-009723) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831)) | `needs_client_input` | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-009723.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json) |
| [TC-009729](#tc-009729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836)) | `needs_client_input` | EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined | Variable Information one byte over its documented maximum length (982) | [TD-TC-009729.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json) |
| [TC-009730](#tc-009730) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837)) | `needs_client_input` | EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | Variable Information Indicator value not in its documented valid values | [TD-TC-009730.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009723 | 1 | [TD-TC-009723.json line 35](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L35) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-009729 | 1 | [TD-TC-009729.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | `` | Table 005 length is wrong |
| TC-009730 | 1 | [TD-TC-009730.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L27) → `Variable Information Data Segment → Table 005 and Table 031` | `Table 005 = 328, Table 031 = 12` | The terminal is described two different ways in the same message |

### Expected behavior

- 021
- Keep Table 005 = 328 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.

### Why this is a defect

- '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).
- '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA' is 983 characters long.
- Table 005 '328' says: 32 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12.

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))
- Section 12.10 Variable Information Data Segment, PDF p.246 (printed 12-29): "Identifies the length of Variable Information (Element No. 113)." ([ATL105 text line 14251](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L14251))
- Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031), PDF p.569 (printed Appendix I-20): "12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities" ([ATL105 text line 30435](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30435))
- Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031), PDF p.569 (printed Appendix I-20): "07 = Contactless magnetic stripe read capability (no contact or contactless chip capability)" ([ATL105 text line 30432](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30432))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "If a Contactless MSR is attached to the POS device and it has no chip capability, then all transactions will use Terminal PIN Entry Capability Mode code 8" ([ATL105 text line 34811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "8 Contactless Magnetic Stripe Read Capability" ([ATL105 text line 34808](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34808))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "For EMV Contact and Contactless the valid PIN Entry Capability Mode code is 1 and not 8." ([ATL105 text line 34813](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34813))
- Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031), PDF p.569 (printed Appendix I-20): "Once certified, the respective terminal capability values do not change regardless of the POS Entry Mode." ([ATL105 text line 30422](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30422))

<a id="d2"></a>

## Defect 2: Card read from the chip or stripe, but the card data is only an MMYY expiry

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (4 in the run) · **Defect id:** D-13 (also in 27-11 (4 test cases))

<details><summary>All 4 test cases of the run with this defect (click to expand)</summary>

[TC-009723](#tc-009723), [TC-009724](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L832), [TC-009730](#tc-009730), [TC-009731](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L838)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009723](#tc-009723) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831)) | `needs_client_input` | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-009723.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json) |
| [TC-009730](#tc-009730) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837)) | `needs_client_input` | EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | Variable Information Indicator value not in its documented valid values | [TD-TC-009730.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009723 | 1 | [TD-TC-009723.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1030` | Card Discretionary Block Data is not valid |
| TC-009730 | 1 | [TD-TC-009730.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0928` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.

### Why this is a defect

- '1030' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.

**BA explanation:** "Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself."

### Acceptance criteria

- A read card sends its Track 2 (equivalent) data after the '=' in Card Discretionary Block Data, or the test uses a keyed entry mode when only the expiry is known.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ([ATL105 text line 21710](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21710))

**Test data excerpt - [TC-009723](#tc-009723), step 1, `TD-TC-009723.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "070",
// expected
"SegmentLength": "070",  // D-13/I-01: recalculate: 053 + length of the track data + length of the real Terminal Identifier
// actual - line 12
"CardDiscretionaryBlockData": "1030",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 3010 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3010 (YYMM), service code, discretionary data - from the client's test card
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (28 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 28 test cases of the run with this defect (click to expand)</summary>

[TC-009226](#tc-009226), [TC-009227](#tc-009227), [TC-009250](#tc-009250), [TC-009251](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L360), [TC-009276](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L385), [TC-009277](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L386), [TC-009297](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L406), [TC-009298](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L407), [TC-009318](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L427), [TC-009319](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L428), [TC-009339](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L448), [TC-009340](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L449), [TC-009360](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L469), [TC-009361](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L470), [TC-009381](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L490), [TC-009382](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L491), [TC-009395](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L504), [TC-009396](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L505), [TC-009424](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L533), [TC-009425](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L534), [TC-009433](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L542), [TC-009442](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L551), [TC-009451](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L560), [TC-009461](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L570), [TC-009469](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L578), [TC-009477](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L586), [TC-009485](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L594), [TC-009493](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L602)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009226](#tc-009226) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009226.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json), [TD-TC-009226.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json), [TD-TC-009226.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json) |
| [TC-009250](#tc-009250) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009250.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json), [TD-TC-009250.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json), [TD-TC-009250.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json) |
| [TC-009227](#tc-009227) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-009227.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json), [TD-TC-009227.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009226 | 3 | [TD-TC-009226.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-009250 | 3 | [TD-TC-009250.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-009227 | 2 | [TD-TC-009227.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-009226](#tc-009226), step 3, `TD-TC-009226.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 10 shown (838 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 838 test cases of the run with this defect (click to expand)</summary>

[TC-008853](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L1), [TC-008854](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L2), [TC-008855](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L3), [TC-008856](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L4), [TC-008857](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L5), [TC-008858](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L6), [TC-008859](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L7), [TC-008860](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L8), [TC-008861](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L9), [TC-008862](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L10), [TC-008863](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L11), [TC-008864](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L12), [TC-008865](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L13), [TC-008866](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L14), [TC-008867](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L15), [TC-008868](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L16), [TC-008869](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L17), [TC-008870](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L18), [TC-008871](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L19), [TC-008872](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L20), [TC-008873](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L21), [TC-008874](#tc-008874), [TC-008875](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L23), [TC-008876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L24), [TC-008877](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L25), [TC-008878](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L26), [TC-008879](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L27), [TC-008880](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L28), [TC-008881](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L29), [TC-008882](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L30), [TC-008883](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L31), [TC-008884](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L32), [TC-008885](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L33), [TC-008886](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L34), [TC-008887](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L35), [TC-008888](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L36), [TC-008889](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L37), [TC-008890](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L38), [TC-008891](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L39), [TC-008892](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L40), [TC-008893](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L41), [TC-008894](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L42), [TC-008895](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L43), [TC-008896](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L44), [TC-008897](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L45), [TC-008898](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L46), [TC-008899](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L47), [TC-008900](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L48), [TC-008901](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L49), [TC-008902](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L50), [TC-008903](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L51), [TC-008904](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L52), [TC-008905](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L53), [TC-008906](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L54), [TC-008907](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L55), [TC-008908](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L56), [TC-008909](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L57), [TC-008910](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L58), [TC-008911](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L59), [TC-008912](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L60), [TC-008913](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L61), [TC-008914](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L62), [TC-008915](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L63), [TC-008916](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L64), [TC-008917](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L65), [TC-008918](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L66), [TC-008919](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L67), [TC-008920](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L68), [TC-008921](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L69), [TC-008922](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L70), [TC-008923](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L71), [TC-008924](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L72), [TC-008925](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L73), [TC-008926](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L74), [TC-008927](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L75), [TC-008928](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L76), [TC-008929](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L77), [TC-008930](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L78), [TC-008931](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L79), [TC-008932](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L80), [TC-008933](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L81), [TC-008934](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L82), [TC-008935](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L83), [TC-008936](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L84), [TC-008937](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L85), [TC-008938](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L86), [TC-008939](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L87), [TC-008940](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L88), [TC-008942](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L89), [TC-008943](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L90), [TC-008944](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L91), [TC-008946](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L92), [TC-008947](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L93), [TC-008948](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L94), [TC-008949](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L95), [TC-008953](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L96), [TC-008954](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L97), [TC-008955](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L98), [TC-008956](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L99), [TC-008957](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L100), [TC-008959](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L101), [TC-008960](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L102), [TC-008961](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L103), [TC-008962](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L104), [TC-008963](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L105), [TC-008964](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L106), [TC-008965](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L107), [TC-008966](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L108), [TC-008967](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L109), [TC-008968](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L110), [TC-008969](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L111), [TC-008970](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L112), [TC-008971](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L113), [TC-008972](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L114), [TC-008973](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L115), [TC-008974](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L116), [TC-008975](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L117), [TC-008976](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L118), [TC-008977](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L119), [TC-008978](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L120), [TC-008979](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L121), [TC-008980](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L122), [TC-008982](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L123), [TC-008983](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L124), [TC-008984](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L125), [TC-008986](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L126), [TC-008987](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L127), [TC-008988](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L128), [TC-008989](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L129), [TC-008993](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L130), [TC-008994](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L131), [TC-008995](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L132), [TC-008996](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L133), [TC-008997](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L134), [TC-008999](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L135), [TC-009000](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L136), [TC-009001](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L137), [TC-009002](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L138), [TC-009003](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L139), [TC-009004](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L140), [TC-009005](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L141), [TC-009006](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L142), [TC-009007](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L143), [TC-009008](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L144), [TC-009009](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L145), [TC-009010](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L146), [TC-009011](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L147), [TC-009012](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L148), [TC-009013](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L149), [TC-009014](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L150), [TC-009015](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L151), [TC-009016](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L152), [TC-009017](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L153), [TC-009018](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L154), [TC-009019](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L155), [TC-009021](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L156), [TC-009022](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L157), [TC-009023](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L158), [TC-009025](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L159), [TC-009026](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L160), [TC-009027](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L161), [TC-009028](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L162), [TC-009032](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L163), [TC-009033](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L164), [TC-009034](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L165), [TC-009035](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L166), [TC-009036](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L167), [TC-009038](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L168), [TC-009040](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L169), [TC-009041](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L170), [TC-009042](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L171), [TC-009043](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L172), [TC-009044](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L173), [TC-009045](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L174), [TC-009046](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L175), [TC-009047](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L176), [TC-009048](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L177), [TC-009049](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L178), [TC-009050](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L179), [TC-009051](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L180), [TC-009052](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L181), [TC-009053](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L182), [TC-009054](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L183), [TC-009055](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L184), [TC-009056](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L185), [TC-009057](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L186), [TC-009059](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L187), [TC-009061](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L188), [TC-009062](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L189), [TC-009063](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L190), [TC-009065](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L191), [TC-009066](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L192), [TC-009067](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L193), [TC-009068](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L194), [TC-009072](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L195), [TC-009073](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L196), [TC-009074](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L197), [TC-009075](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L198), [TC-009076](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L199), [TC-009078](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L200), [TC-009079](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L201), [TC-009080](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L202), [TC-009081](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L203), [TC-009082](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L204), [TC-009083](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L205), [TC-009084](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L206), [TC-009085](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L207), [TC-009086](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L208), [TC-009087](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L209), [TC-009088](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L210), [TC-009089](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L211), [TC-009090](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L212), [TC-009091](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L213), [TC-009092](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L214), [TC-009093](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L215), [TC-009094](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L216), [TC-009095](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L217), [TC-009096](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L218), [TC-009098](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L219), [TC-009099](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L220), [TC-009101](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L221), [TC-009102](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L222), [TC-009103](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L223), [TC-009105](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L224), [TC-009106](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L225), [TC-009107](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L226), [TC-009108](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L227), [TC-009112](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L228), [TC-009113](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L229), [TC-009114](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L230), [TC-009115](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L231), [TC-009116](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L232), [TC-009117](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L233), [TC-009118](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L234), [TC-009119](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L235), [TC-009120](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L236), [TC-009121](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L237), [TC-009122](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L238), [TC-009123](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L239), [TC-009124](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L240), [TC-009125](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L241), [TC-009126](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L242), [TC-009127](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L243), [TC-009128](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L244), [TC-009129](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L245), [TC-009130](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L246), [TC-009131](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L247), [TC-009132](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L248), [TC-009134](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L249), [TC-009135](#tc-009135) and 588 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009723](#tc-009723) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831)) | `needs_client_input` | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-009723.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json) |
| [TC-009729](#tc-009729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836)) | `needs_client_input` | EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined | Variable Information one byte over its documented maximum length (982) | [TD-TC-009729.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json) |
| [TC-009730](#tc-009730) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837)) | `needs_client_input` | EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | Variable Information Indicator value not in its documented valid values | [TD-TC-009730.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json) |
| [TC-009226](#tc-009226) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009226.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json), [TD-TC-009226.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json), [TD-TC-009226.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json) |
| [TC-009250](#tc-009250) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009250.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json), [TD-TC-009250.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json), [TD-TC-009250.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json) |
| [TC-009135](#tc-009135) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L250)) | `needs_client_input` | Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned | [TD-TC-009135.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json) |
| [TC-009227](#tc-009227) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-009227.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json), [TD-TC-009227.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json) |
| [TC-009388](#tc-009388) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L497)) | `requires_review` | Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-009388.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step1.moto-auth-only.json), [TD-TC-009388.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json) |
| [TC-008874](#tc-008874) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L22)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-008874.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step1.purchase.json), [TD-TC-008874.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step2.reversal.json) |
| [TC-009434](#tc-009434) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L543)) | `requires_review` | EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-009434.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json), [TD-TC-009434.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009723 | - | [TD-TC-009723.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `VZ15598162001` | The Terminal Identifier is a placeholder |
| TC-009729 | - | [TD-TC-009729.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009730 | - | [TD-TC-009730.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009226 | - | [TD-TC-009226.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json#L9), [TD-TC-009226.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009250 | - | [TD-TC-009250.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json#L9), [TD-TC-009250.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009135 | - | [TD-TC-009135.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009227 | - | [TD-TC-009227.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009388 | - | [TD-TC-009388.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step1.moto-auth-only.json#L9), [TD-TC-009388.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-008874 | - | [TD-TC-008874.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step1.purchase.json#L9), [TD-TC-008874.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009434 | - | [TD-TC-009434.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

### Expected behavior

- Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.

### Why it matters

- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'VZ15598162001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '15' = Hawaii (HI), United States.
- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

**BA explanation:** "Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."

### Acceptance criteria

- Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.
- A test case with a placeholder terminal has a status other than 'ready'.
- A regression check flags 'ready' test cases whose merchant is a placeholder.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." ([ATL105 text line 23816](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23816))
- Appendix D. Valid State Codes, PDF p.514 (printed Appendix D-1): "Hawaii HI 15" ([ATL105 text line 28203](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28203))
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41" ([ATL105 text line 28244](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28244))

**Test data excerpt - [TC-009723](#tc-009723), step 1, `TD-TC-009723.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "070",
// expected
"SegmentLength": "070",  // D-13/I-01: recalculate: 053 + length of the track data + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "VZ15598162001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d5"></a>

## Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (11 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 11 test cases of the run with this defect (click to expand)</summary>

[TC-009135](#tc-009135), [TC-009227](#tc-009227), [TC-009251](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L360), [TC-009277](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L386), [TC-009298](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L407), [TC-009319](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L428), [TC-009340](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L449), [TC-009361](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L470), [TC-009382](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L491), [TC-009396](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L505), [TC-009425](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L534)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009135](#tc-009135) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L250)) | `needs_client_input` | Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned | [TD-TC-009135.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json) |
| [TC-009227](#tc-009227) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-009227.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json), [TD-TC-009227.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009135 | 1 | [TD-TC-009135.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049, 056` | The Credential on File indicators are missing |
| TC-009227 | 2 | [TD-TC-009227.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `AO  ` | Card Label (Totals) is not valid |

### Expected behavior

- Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.

### Why this is a defect

- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
- 'AO  ' is not the CC bucket of a MasterCard Credit card.

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-009135](#tc-009135), step 1, `TD-TC-009135.json` (selected fields, actual then expected):**

```jsonc
// actual - line 27
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-11: Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (49 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 49 test cases of the run with this defect (click to expand)</summary>

[TC-008868](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L16), [TC-008870](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L18), [TC-008911](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L59), [TC-008913](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L61), [TC-008954](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L97), [TC-008956](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L99), [TC-008994](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L131), [TC-008996](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L133), [TC-009033](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L164), [TC-009035](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L166), [TC-009073](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L196), [TC-009075](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L198), [TC-009113](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L229), [TC-009115](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L231), [TC-009153](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L263), [TC-009155](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L265), [TC-009181](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L290), [TC-009183](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L292), [TC-009195](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L304), [TC-009197](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L306), [TC-009210](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L319), [TC-009212](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L321), [TC-009234](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L343), [TC-009236](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L345), [TC-009262](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L371), [TC-009264](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L373), [TC-009283](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L392), [TC-009285](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L394), [TC-009304](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L413), [TC-009306](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L415), [TC-009325](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L434), [TC-009327](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L436), [TC-009346](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L455), [TC-009348](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L457), [TC-009367](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L476), [TC-009369](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L478), [TC-009387](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L496), [TC-009389](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L498), [TC-009416](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L525), [TC-009418](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L527), [TC-009430](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L539), [TC-009439](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L548), [TC-009448](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L557), [TC-009458](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L567), [TC-009466](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L575), [TC-009474](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L583), [TC-009482](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L591), [TC-009490](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L599), [TC-009719](#tc-009719)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009719](#tc-009719) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L828)) | `ready` | EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-009719.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009719.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009719 | 1 | [TD-TC-009719.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009719.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

## Defect 7: Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (10 in the run) · **Defect id:** S-05 (also in 27-11 (10 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-009388](#tc-009388), [TC-009389](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L498), [TC-009391](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L500), [TC-009395](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L504), [TC-009397](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L506), [TC-009417](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L526), [TC-009418](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L527), [TC-009420](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L529), [TC-009424](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L533), [TC-009426](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L535)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009388](#tc-009388) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L497)) | `requires_review` | Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-009388.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step1.moto-auth-only.json), [TD-TC-009388.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009388 | 2 | [TD-TC-009388.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `6020` | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm |

### Expected behavior

- Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.

### Why it matters

- Step 2 completes the Mail/Phone Authorization Only (Transaction Type B) of step 1 with Prompt Code '6020' (Transaction Type 6 = Mail/Phone Purchase) and the Approval Number. Appendix G names a completion code only for POS (0 = point-of-sale purchase/preauthorized completion) and customer-activated (4) purchases; Element 5 says a Purchase Request carrying an Approval Number is preauthorized. ATL105 does not say which Transaction Type completes a Mail/Phone Authorization Only.

**BA explanation:** "The completion of a Mail/Phone Authorization Only is sent as a Mail/Phone Purchase (6) with the Approval Number. ATL105 names completion codes only for POS (0) and customer-activated (4) purchases, so BUYPASS must confirm the code before these tests can be trusted."

### Acceptance criteria

- BUYPASS confirms the Transaction Type that completes a Mail/Phone Authorization Only, and the tests use it.

**Specification reference (ATL105, word for word):**

- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

**Test data excerpt - [TC-009388](#tc-009388), step 2, `TD-TC-009388.step2.completion.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
```

<a id="d8"></a>

## Defect 8: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 7 shown (243 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 243 test cases of the run with this defect (click to expand)</summary>

[TC-008853](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L1), [TC-008854](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L2), [TC-008855](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L3), [TC-008856](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L4), [TC-008857](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L5), [TC-008858](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L6), [TC-008859](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L7), [TC-008860](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L8), [TC-008861](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L9), [TC-008862](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L10), [TC-008863](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L11), [TC-008864](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L12), [TC-008865](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L13), [TC-008866](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L14), [TC-008867](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L15), [TC-008868](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L16), [TC-008869](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L17), [TC-008870](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L18), [TC-008871](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L19), [TC-008872](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L20), [TC-008873](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L21), [TC-008874](#tc-008874), [TC-008875](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L23), [TC-008876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L24), [TC-008877](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L25), [TC-008878](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L26), [TC-008879](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L27), [TC-008880](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L28), [TC-008881](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L29), [TC-008882](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L30), [TC-008883](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L31), [TC-008884](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L32), [TC-008885](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L33), [TC-008886](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L34), [TC-008887](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L35), [TC-008888](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L36), [TC-008889](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L37), [TC-008890](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L38), [TC-008891](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L39), [TC-008892](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L40), [TC-008893](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L41), [TC-008894](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L42), [TC-008895](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L43), [TC-008896](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L44), [TC-008897](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L45), [TC-008898](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L46), [TC-008899](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L47), [TC-008900](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L48), [TC-008901](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L49), [TC-008902](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L50), [TC-008903](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L51), [TC-008904](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L52), [TC-008905](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L53), [TC-008906](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L54), [TC-008907](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L55), [TC-008908](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L56), [TC-008909](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L57), [TC-008910](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L58), [TC-008911](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L59), [TC-008912](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L60), [TC-008913](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L61), [TC-008914](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L62), [TC-008915](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L63), [TC-008916](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L64), [TC-008917](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L65), [TC-008918](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L66), [TC-008919](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L67), [TC-008920](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L68), [TC-008921](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L69), [TC-008922](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L70), [TC-008923](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L71), [TC-008924](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L72), [TC-008925](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L73), [TC-008926](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L74), [TC-008927](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L75), [TC-008928](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L76), [TC-008929](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L77), [TC-008930](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L78), [TC-008931](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L79), [TC-008932](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L80), [TC-008933](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L81), [TC-008934](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L82), [TC-008935](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L83), [TC-008936](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L84), [TC-008937](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L85), [TC-009207](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L316), [TC-009208](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L317), [TC-009209](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L318), [TC-009210](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L319), [TC-009211](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L320), [TC-009212](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L321), [TC-009213](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L322), [TC-009214](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L323), [TC-009215](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L324), [TC-009216](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L325), [TC-009217](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L326), [TC-009218](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L327), [TC-009219](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L328), [TC-009220](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L329), [TC-009221](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L330), [TC-009222](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L331), [TC-009223](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L332), [TC-009224](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L333), [TC-009225](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L334), [TC-009226](#tc-009226), [TC-009227](#tc-009227), [TC-009228](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L337), [TC-009229](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L338), [TC-009230](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L339), [TC-009231](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L340), [TC-009232](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L341), [TC-009233](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L342), [TC-009234](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L343), [TC-009235](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L344), [TC-009236](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L345), [TC-009237](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L346), [TC-009238](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L347), [TC-009239](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L348), [TC-009240](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L349), [TC-009241](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L350), [TC-009242](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L351), [TC-009243](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L352), [TC-009244](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L353), [TC-009245](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L354), [TC-009246](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L355), [TC-009247](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L356), [TC-009248](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L357), [TC-009249](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L358), [TC-009250](#tc-009250), [TC-009251](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L360), [TC-009252](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L361), [TC-009253](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L362), [TC-009254](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L363), [TC-009428](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L537), [TC-009429](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L538), [TC-009430](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L539), [TC-009431](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L540), [TC-009432](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L541), [TC-009433](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L542), [TC-009434](#tc-009434), [TC-009435](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L544), [TC-009436](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L545), [TC-009437](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L546), [TC-009438](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L547), [TC-009439](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L548), [TC-009440](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L549), [TC-009441](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L550), [TC-009442](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L551), [TC-009443](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L552), [TC-009444](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L553), [TC-009445](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L554), [TC-009496](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L605), [TC-009497](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L606), [TC-009498](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L607), [TC-009499](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L608), [TC-009500](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L609), [TC-009501](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L610), [TC-009502](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L611), [TC-009503](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L612), [TC-009522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L631), [TC-009523](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L632), [TC-009524](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L633), [TC-009525](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L634), [TC-009536](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L645), [TC-009537](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L646), [TC-009538](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L647), [TC-009539](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L648), [TC-009550](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L659), [TC-009551](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L660), [TC-009552](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L661), [TC-009553](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L662), [TC-009554](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L663), [TC-009555](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L664), [TC-009556](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L665), [TC-009557](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L666), [TC-009573](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L682), [TC-009574](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L683), [TC-009575](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L684), [TC-009576](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L685), [TC-009587](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L696), [TC-009588](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L697), [TC-009594](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L703), [TC-009595](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L704), [TC-009596](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L705), [TC-009597](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L706), [TC-009598](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L707), [TC-009599](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L708), [TC-009600](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L709), [TC-009601](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L710), [TC-009602](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L711), [TC-009603](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L712), [TC-009604](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L713), [TC-009605](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L714), [TC-009621](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L730), [TC-009622](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L731), [TC-009623](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L732), [TC-009624](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L733), [TC-009625](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L734), [TC-009626](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L735), [TC-009627](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L736), [TC-009628](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L737), [TC-009629](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L738), [TC-009630](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L739), [TC-009631](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L740), [TC-009632](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L741), [TC-009633](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L742), [TC-009634](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L743), [TC-009635](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L744), [TC-009636](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L745), [TC-009637](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L746), [TC-009638](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L747), [TC-009639](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L748), [TC-009640](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L749), [TC-009641](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L750), [TC-009642](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L751), [TC-009643](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L752), [TC-009644](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L753), [TC-009679](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L788), [TC-009680](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L789), [TC-009681](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L790), [TC-009682](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L791), [TC-009683](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L792), [TC-009684](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L793), [TC-009685](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L794), [TC-009686](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L795), [TC-009687](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L796), [TC-009688](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L797), [TC-009689](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L798), [TC-009690](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L799), [TC-009703](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L812), [TC-009704](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L813), [TC-009710](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L819), [TC-009711](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L820), [TC-009718](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L827), [TC-009720](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L829), [TC-009722](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L830), [TC-009724](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L832), [TC-009726](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L833), [TC-009728](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L835), [TC-009729](#tc-009729), [TC-009730](#tc-009730), [TC-009731](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L838), [TC-009732](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L839)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009729](#tc-009729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836)) | `needs_client_input` | EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined | Variable Information one byte over its documented maximum length (982) | [TD-TC-009729.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json) |
| [TC-009730](#tc-009730) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837)) | `needs_client_input` | EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | Variable Information Indicator value not in its documented valid values | [TD-TC-009730.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json) |
| [TC-009226](#tc-009226) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009226.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json), [TD-TC-009226.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json), [TD-TC-009226.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json) |
| [TC-009250](#tc-009250) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009250.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json), [TD-TC-009250.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json), [TD-TC-009250.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json) |
| [TC-009227](#tc-009227) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-009227.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json), [TD-TC-009227.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json) |
| [TC-008874](#tc-008874) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L22)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-008874.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step1.purchase.json), [TD-TC-008874.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step2.reversal.json) |
| [TC-009434](#tc-009434) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L543)) | `requires_review` | EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-009434.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json), [TD-TC-009434.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009729 | - | [TD-TC-009729.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009729 | - | [TD-TC-009729.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=6FBCE8D39791EB91, 9F36=D876, 9F37=DEF660FD, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009730 | - | [TD-TC-009730.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009730 | - | [TD-TC-009730.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L59) → `EMV Request Data Segment → EMVChipData` | `9F26=67EEF54B5FB561F6, 9F36=127D, 9F37=C69B2783, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009226 | - | [TD-TC-009226.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009226 | - | [TD-TC-009226.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=FD5CD1B0D2B9C851, 9F36=1E97, 9F37=1DEE3613, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009250 | - | [TD-TC-009250.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009250 | - | [TD-TC-009250.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=9C226D62D54D309C, 9F36=C644, 9F37=FB0C1D1F, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009250 | - | [TD-TC-009250.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-009227 | - | [TD-TC-009227.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009227 | - | [TD-TC-009227.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=B194A703F3683982, 9F36=99AE, 9F37=41E27C24, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-008874 | - | [TD-TC-008874.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-008874 | - | [TD-TC-008874.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=77726B575A18B366, 9F36=5365, 9F37=503D4858, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009434 | - | [TD-TC-009434.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009434 | - | [TD-TC-009434.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=A1412E1A904CD03C, 9F36=4CA5, 9F37=9403166C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (102 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 102 test cases of the run with this defect (click to expand)</summary>

[TC-008886](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L34), [TC-008892](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L40), [TC-008916](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L64), [TC-008934](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L82), [TC-008973](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L115), [TC-008976](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L118), [TC-009013](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L149), [TC-009016](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L152), [TC-009052](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L181), [TC-009055](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L184), [TC-009091](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L213), [TC-009094](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L216), [TC-009134](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L249), [TC-009171](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L280), [TC-009174](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L283), [TC-009192](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L301), [TC-009206](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L315), [TC-009229](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L338), [TC-009230](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L339), [TC-009253](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L362), [TC-009254](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L363), [TC-009278](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L387), [TC-009279](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L388), [TC-009299](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L408), [TC-009300](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L409), [TC-009320](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L429), [TC-009321](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L430), [TC-009341](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L450), [TC-009342](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L451), [TC-009362](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L471), [TC-009363](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L472), [TC-009383](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L492), [TC-009384](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L493), [TC-009397](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L506), [TC-009398](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L507), [TC-009399](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L508), [TC-009400](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L509), [TC-009401](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L510), [TC-009402](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L511), [TC-009403](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L512), [TC-009404](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L513), [TC-009405](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L514), [TC-009406](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L515), [TC-009407](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L516), [TC-009426](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L535), [TC-009427](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L536), [TC-009436](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L545), [TC-009445](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L554), [TC-009453](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L562), [TC-009463](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L572), [TC-009471](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L580), [TC-009479](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L588), [TC-009487](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L596), [TC-009495](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L604), [TC-009499](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L608), [TC-009503](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L612), [TC-009506](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L615), [TC-009509](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L618), [TC-009512](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L621), [TC-009515](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L624), [TC-009518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L627), [TC-009521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L630), [TC-009523](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L632), [TC-009525](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L634), [TC-009527](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L636), [TC-009529](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L638), [TC-009531](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L640), [TC-009533](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L642), [TC-009535](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L644), [TC-009537](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L646), [TC-009539](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L648), [TC-009541](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L650), [TC-009543](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L652), [TC-009545](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L654), [TC-009547](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L656), [TC-009549](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L658), [TC-009553](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L662), [TC-009557](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L666), [TC-009560](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L669), [TC-009563](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L672), [TC-009566](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L675), [TC-009569](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L678), [TC-009572](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L681), [TC-009574](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L683), [TC-009576](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L685), [TC-009578](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L687), [TC-009580](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L689), [TC-009582](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L691), [TC-009584](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L693), [TC-009586](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L695), [TC-009599](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L708), [TC-009605](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L714), [TC-009610](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L719), [TC-009615](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L724), [TC-009620](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L729), [TC-009632](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L741), [TC-009644](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L753), [TC-009658](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L767), [TC-009668](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L777), [TC-009678](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L787), [TC-009723](#tc-009723), [TC-009724](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L832)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009723](#tc-009723) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831)) | `needs_client_input` | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-009723.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009723 | 1 | [TD-TC-009723.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L11) → `Standard Message Data Segment → AccountNumber` | `5187745894117864` | Declared stand-in (awaiting_client_value): Account Number |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-009723.meta.json lists AccountNumber = '5187745894117864' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5187745894117864'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-009723](#tc-009723), step 1, `TD-TC-009723.json` (selected fields, actual then expected):**

```jsonc
// actual - line 11
"AccountNumber": "5187745894117864",
// expected
"AccountNumber": "5187745894117864",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d10"></a>

## Defect 10: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (76 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 76 test cases of the run with this defect (click to expand)</summary>

[TC-008876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L24), [TC-008877](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L25), [TC-008920](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L68), [TC-008921](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L69), [TC-008963](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L105), [TC-008964](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L106), [TC-009003](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L139), [TC-009004](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L140), [TC-009042](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L171), [TC-009043](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L172), [TC-009081](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L203), [TC-009082](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L204), [TC-009121](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L237), [TC-009122](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L238), [TC-009161](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L270), [TC-009162](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L271), [TC-009211](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L320), [TC-009212](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L321), [TC-009214](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L323), [TC-009215](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L324), [TC-009216](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L325), [TC-009217](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L326), [TC-009218](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L327), [TC-009219](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L328), [TC-009220](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L329), [TC-009221](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L330), [TC-009222](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L331), [TC-009226](#tc-009226), [TC-009229](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L338), [TC-009235](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L344), [TC-009236](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L345), [TC-009238](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L347), [TC-009239](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L348), [TC-009240](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L349), [TC-009241](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L350), [TC-009242](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L351), [TC-009243](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L352), [TC-009244](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L353), [TC-009245](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L354), [TC-009246](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L355), [TC-009250](#tc-009250), [TC-009253](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L362), [TC-009271](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L380), [TC-009272](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L381), [TC-009292](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L401), [TC-009293](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L402), [TC-009313](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L422), [TC-009314](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L423), [TC-009334](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L443), [TC-009335](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L444), [TC-009355](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L464), [TC-009356](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L465), [TC-009376](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L485), [TC-009377](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L486), [TC-009623](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L732), [TC-009624](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L733), [TC-009625](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L734), [TC-009626](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L735), [TC-009627](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L736), [TC-009628](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L737), [TC-009629](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L738), [TC-009630](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L739), [TC-009635](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L744), [TC-009636](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L745), [TC-009637](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L746), [TC-009638](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L747), [TC-009639](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L748), [TC-009640](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L749), [TC-009641](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L750), [TC-009642](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L751), [TC-009655](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L764), [TC-009656](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L765), [TC-009665](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L774), [TC-009666](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L775), [TC-009675](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L784), [TC-009676](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L785)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009226](#tc-009226) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009226.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json), [TD-TC-009226.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json), [TD-TC-009226.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json) |
| [TC-009250](#tc-009250) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009250.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json), [TD-TC-009250.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json), [TD-TC-009250.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009226 | 2 | TD-TC-009226.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-009250 | 2 | TD-TC-009250.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (74 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 74 test cases of the run with this defect (click to expand)</summary>

[TC-008884](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L32), [TC-008885](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L33), [TC-008928](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L76), [TC-008929](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L77), [TC-008971](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L113), [TC-008972](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L114), [TC-009011](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L147), [TC-009012](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L148), [TC-009050](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L179), [TC-009051](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L180), [TC-009089](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L211), [TC-009090](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L212), [TC-009129](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L245), [TC-009130](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L246), [TC-009169](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L278), [TC-009170](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L279), [TC-009190](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L299), [TC-009191](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L300), [TC-009204](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L313), [TC-009205](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L314), [TC-009225](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L334), [TC-009226](#tc-009226), [TC-009227](#tc-009227), [TC-009249](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L358), [TC-009250](#tc-009250), [TC-009251](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L360), [TC-009275](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L384), [TC-009276](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L385), [TC-009277](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L386), [TC-009296](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L405), [TC-009297](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L406), [TC-009298](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L407), [TC-009317](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L426), [TC-009318](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L427), [TC-009319](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L428), [TC-009338](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L447), [TC-009339](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L448), [TC-009340](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L449), [TC-009359](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L468), [TC-009360](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L469), [TC-009361](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L470), [TC-009380](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L489), [TC-009381](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L490), [TC-009382](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L491), [TC-009394](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L503), [TC-009395](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L504), [TC-009396](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L505), [TC-009423](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L532), [TC-009424](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L533), [TC-009425](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L534), [TC-009433](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L542), [TC-009434](#tc-009434), [TC-009442](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L551), [TC-009443](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L552), [TC-009451](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L560), [TC-009452](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L561), [TC-009461](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L570), [TC-009462](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L571), [TC-009469](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L578), [TC-009470](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L579), [TC-009477](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L586), [TC-009478](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L587), [TC-009485](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L594), [TC-009486](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L595), [TC-009493](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L602), [TC-009494](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L603), [TC-009497](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L606), [TC-009501](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L610), [TC-009505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L614), [TC-009508](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L617), [TC-009511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L620), [TC-009514](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L623), [TC-009517](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L626), [TC-009520](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L629)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009226](#tc-009226) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009226.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json), [TD-TC-009226.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json), [TD-TC-009226.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json) |
| [TC-009250](#tc-009250) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009250.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json), [TD-TC-009250.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json), [TD-TC-009250.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json) |
| [TC-009227](#tc-009227) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-009227.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json), [TD-TC-009227.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json) |
| [TC-009434](#tc-009434) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L543)) | `requires_review` | EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-009434.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json), [TD-TC-009434.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009226 | 3 | [TD-TC-009226.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5) → `Totals Data Segment` | `MZ3AAYCX, QQND0U7W, TTHXJWLT` | The device version fields of the Totals Request are generated values |
| TC-009250 | 3 | [TD-TC-009250.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json#L5) → `Totals Data Segment` | `X48LR0B3, QGVEXCAB, PHPIJIKC` | The device version fields of the Totals Request are generated values |
| TC-009227 | 2 | [TD-TC-009227.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json#L5) → `Totals Data Segment` | `V4D52HRH, 4PYV238Z, SETJSZHM` | The device version fields of the Totals Request are generated values |
| TC-009434 | 2 | [TD-TC-009434.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json#L5) → `Totals Data Segment` | `EC1AYF6Q, ICIUZVQS, 73FB5C66` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-009226](#tc-009226), step 3, `TD-TC-009226.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d12"></a>

## Defect 12: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (10 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-009226](#tc-009226), [TC-009250](#tc-009250), [TC-009276](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L385), [TC-009297](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L406), [TC-009318](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L427), [TC-009339](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L448), [TC-009360](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L469), [TC-009381](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L490), [TC-009395](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L504), [TC-009424](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L533)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009226](#tc-009226) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009226.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json), [TD-TC-009226.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json), [TD-TC-009226.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json) |
| [TC-009250](#tc-009250) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-009250.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json), [TD-TC-009250.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json), [TD-TC-009250.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009226 | 3 | [TD-TC-009226.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |
| TC-009250 | 3 | [TD-TC-009250.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the CC bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-009226](#tc-009226), step 3, `TD-TC-009226.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d13"></a>

## Defect 13: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (95 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 95 test cases of the run with this defect (click to expand)</summary>

[TC-009098](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L219), [TC-009099](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L220), [TC-009101](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L221), [TC-009102](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L222), [TC-009103](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L223), [TC-009105](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L224), [TC-009106](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L225), [TC-009107](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L226), [TC-009108](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L227), [TC-009112](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L228), [TC-009113](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L229), [TC-009114](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L230), [TC-009115](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L231), [TC-009116](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L232), [TC-009117](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L233), [TC-009118](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L234), [TC-009119](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L235), [TC-009120](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L236), [TC-009121](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L237), [TC-009122](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L238), [TC-009123](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L239), [TC-009124](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L240), [TC-009125](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L241), [TC-009126](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L242), [TC-009127](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L243), [TC-009128](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L244), [TC-009129](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L245), [TC-009130](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L246), [TC-009131](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L247), [TC-009132](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L248), [TC-009134](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L249), [TC-009135](#tc-009135), [TC-009136](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L251), [TC-009137](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L252), [TC-009138](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L253), [TC-009193](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L302), [TC-009194](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L303), [TC-009195](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L304), [TC-009196](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L305), [TC-009197](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L306), [TC-009198](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L307), [TC-009199](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L308), [TC-009200](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L309), [TC-009201](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L310), [TC-009202](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L311), [TC-009203](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L312), [TC-009204](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L313), [TC-009205](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L314), [TC-009206](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L315), [TC-009343](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L452), [TC-009344](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L453), [TC-009345](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L454), [TC-009346](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L455), [TC-009347](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L456), [TC-009348](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L457), [TC-009349](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L458), [TC-009350](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L459), [TC-009351](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L460), [TC-009352](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L461), [TC-009353](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L462), [TC-009354](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L463), [TC-009355](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L464), [TC-009356](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L465), [TC-009357](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L466), [TC-009358](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L467), [TC-009359](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L468), [TC-009360](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L469), [TC-009361](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L470), [TC-009362](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L471), [TC-009363](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L472), [TC-009414](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L523), [TC-009415](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L524), [TC-009416](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L525), [TC-009417](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L526), [TC-009418](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L527), [TC-009419](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L528), [TC-009420](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L529), [TC-009421](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L530), [TC-009422](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L531), [TC-009423](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L532), [TC-009424](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L533), [TC-009425](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L534), [TC-009426](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L535), [TC-009427](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L536), [TC-009480](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L589), [TC-009481](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L590), [TC-009482](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L591), [TC-009483](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L592), [TC-009484](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L593), [TC-009485](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L594), [TC-009486](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L595), [TC-009487](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L596), [TC-009516](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L625), [TC-009517](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L626), [TC-009518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L627)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009135](#tc-009135) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L250)) | `needs_client_input` | Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned | [TD-TC-009135.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009135 | - | Card Discretionary Block Data (entry mode 10 steps) | `0929` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d14"></a>

## Defect 14: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (299 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 299 test cases of the run with this defect (click to expand)</summary>

[TC-008874](#tc-008874), [TC-008875](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L23), [TC-008876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L24), [TC-008878](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L26), [TC-008880](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L28), [TC-008881](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L29), [TC-008882](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L30), [TC-008883](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L31), [TC-008884](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L32), [TC-008918](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L66), [TC-008919](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L67), [TC-008920](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L68), [TC-008922](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L70), [TC-008924](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L72), [TC-008925](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L73), [TC-008926](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L74), [TC-008927](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L75), [TC-008928](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L76), [TC-008938](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L86), [TC-008939](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L87), [TC-008961](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L103), [TC-008962](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L104), [TC-008963](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L105), [TC-008965](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L107), [TC-008967](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L109), [TC-008968](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L110), [TC-008969](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L111), [TC-008970](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L112), [TC-008971](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L113), [TC-008979](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L121), [TC-009001](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L137), [TC-009002](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L138), [TC-009003](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L139), [TC-009005](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L141), [TC-009007](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L143), [TC-009008](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L144), [TC-009009](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L145), [TC-009010](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L146), [TC-009011](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L147), [TC-009040](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L169), [TC-009041](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L170), [TC-009042](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L171), [TC-009044](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L173), [TC-009046](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L175), [TC-009047](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L176), [TC-009048](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L177), [TC-009049](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L178), [TC-009050](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L179), [TC-009079](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L201), [TC-009080](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L202), [TC-009081](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L203), [TC-009083](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L205), [TC-009085](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L207), [TC-009086](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L208), [TC-009087](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L209), [TC-009088](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L210), [TC-009089](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L211), [TC-009098](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L219), [TC-009119](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L235), [TC-009120](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L236), [TC-009121](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L237), [TC-009123](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L239), [TC-009125](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L241), [TC-009126](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L242), [TC-009127](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L243), [TC-009128](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L244), [TC-009129](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L245), [TC-009159](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L268), [TC-009160](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L269), [TC-009161](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L270), [TC-009163](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L272), [TC-009165](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L274), [TC-009166](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L275), [TC-009167](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L276), [TC-009168](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L277), [TC-009169](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L278), [TC-009177](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L286), [TC-009178](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L287), [TC-009185](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L294), [TC-009186](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L295), [TC-009187](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L296), [TC-009188](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L297), [TC-009189](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L298), [TC-009190](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L299), [TC-009199](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L308), [TC-009200](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L309), [TC-009201](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L310), [TC-009202](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L311), [TC-009203](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L312), [TC-009204](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L313), [TC-009213](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L322), [TC-009215](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L324), [TC-009216](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L325), [TC-009219](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L328), [TC-009223](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L332), [TC-009224](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L333), [TC-009225](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L334), [TC-009237](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L346), [TC-009239](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L348), [TC-009240](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L349), [TC-009243](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L352), [TC-009247](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L356), [TC-009248](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L357), [TC-009249](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L358), [TC-009255](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L364), [TC-009257](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L366), [TC-009265](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L374), [TC-009267](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L376), [TC-009268](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L377), [TC-009271](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L380), [TC-009273](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L382), [TC-009274](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L383), [TC-009275](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L384), [TC-009286](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L395), [TC-009288](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L397), [TC-009289](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L398), [TC-009292](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L401), [TC-009294](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L403), [TC-009295](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L404), [TC-009296](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L405), [TC-009307](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L416), [TC-009309](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L418), [TC-009310](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L419), [TC-009313](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L422), [TC-009315](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L424), [TC-009316](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L425), [TC-009317](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L426), [TC-009328](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L437), [TC-009330](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L439), [TC-009331](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L440), [TC-009334](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L443), [TC-009336](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L445), [TC-009337](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L446), [TC-009338](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L447), [TC-009349](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L458), [TC-009351](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L460), [TC-009352](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L461), [TC-009355](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L464), [TC-009357](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L466), [TC-009358](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L467), [TC-009359](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L468), [TC-009370](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L479), [TC-009372](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L481), [TC-009373](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L482), [TC-009376](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L485), [TC-009378](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L487), [TC-009379](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L488), [TC-009380](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L489), [TC-009390](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L499), [TC-009392](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L501), [TC-009393](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L502), [TC-009394](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L503), [TC-009399](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L508), [TC-009400](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L509), [TC-009401](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L510), [TC-009402](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L511), [TC-009403](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L512), [TC-009404](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L513), [TC-009405](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L514), [TC-009406](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L515), [TC-009407](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L516), [TC-009419](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L528), [TC-009421](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L530), [TC-009422](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L531), [TC-009423](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L532), [TC-009428](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L537), [TC-009429](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L538), [TC-009430](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L539), [TC-009431](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L540), [TC-009432](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L541), [TC-009433](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L542), [TC-009434](#tc-009434), [TC-009435](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L544), [TC-009437](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L546), [TC-009438](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L547), [TC-009439](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L548), [TC-009440](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L549), [TC-009441](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L550), [TC-009442](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L551), [TC-009443](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L552), [TC-009444](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L553), [TC-009446](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L555), [TC-009447](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L556), [TC-009448](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L557), [TC-009449](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L558), [TC-009450](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L559), [TC-009451](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L560), [TC-009452](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L561), [TC-009454](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L563), [TC-009455](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L564), [TC-009456](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L565), [TC-009457](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L566), [TC-009458](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L567), [TC-009459](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L568), [TC-009460](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L569), [TC-009461](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L570), [TC-009462](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L571), [TC-009464](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L573), [TC-009465](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L574), [TC-009466](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L575), [TC-009467](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L576), [TC-009468](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L577), [TC-009469](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L578), [TC-009470](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L579), [TC-009472](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L581), [TC-009473](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L582), [TC-009474](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L583), [TC-009475](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L584), [TC-009476](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L585), [TC-009477](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L586), [TC-009478](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L587), [TC-009480](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L589), [TC-009481](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L590), [TC-009482](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L591), [TC-009483](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L592), [TC-009484](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L593), [TC-009485](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L594), [TC-009486](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L595), [TC-009488](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L597), [TC-009489](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L598), [TC-009490](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L599), [TC-009491](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L600), [TC-009492](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L601), [TC-009493](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L602), [TC-009494](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L603), [TC-009496](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L605), [TC-009497](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L606), [TC-009498](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L607), [TC-009500](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L609), [TC-009501](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L610), [TC-009502](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L611), [TC-009504](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L613), [TC-009505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L614), [TC-009507](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L616), [TC-009508](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L617), [TC-009510](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L619), [TC-009511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L620), [TC-009513](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L622), [TC-009514](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L623), [TC-009516](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L625), [TC-009517](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L626), [TC-009519](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L628), [TC-009520](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L629), [TC-009551](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L660), [TC-009555](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L664), [TC-009559](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L668), [TC-009562](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L671), [TC-009565](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L674), [TC-009568](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L677), [TC-009571](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L680) and 49 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-008874](#tc-008874) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L22)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-008874.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step1.purchase.json), [TD-TC-008874.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step2.reversal.json) |
| [TC-009434](#tc-009434) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L543)) | `requires_review` | EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-009434.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json), [TD-TC-009434.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-008874 | - | test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L22) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-009434 | - | test case record [test_cases.jsonl line 543](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L543) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

<a id="d15"></a>

## Defect 15: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-009434](#tc-009434), [TC-009443](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L552), [TC-009452](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L561), [TC-009462](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L571), [TC-009470](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L579), [TC-009478](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L587), [TC-009486](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L595), [TC-009494](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L603)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009434](#tc-009434) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L543)) | `requires_review` | EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-009434.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json), [TD-TC-009434.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009434 | 2 | [TD-TC-009434.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-009434](#tc-009434), step 2, `TD-TC-009434.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d16"></a>

## Defect 16: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 3 shown (95 in the run) · **Defect id:** Q-02, Q-03 (also in 27-11 (95 test cases))

<details><summary>All 95 test cases of the run with this defect (click to expand)</summary>

[TC-008854](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L2), [TC-008860](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L8), [TC-008861](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L9), [TC-008866](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L14), [TC-008876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L24), [TC-008877](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L25), [TC-008881](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L29), [TC-008897](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L45), [TC-008903](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L51), [TC-008904](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L52), [TC-008909](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L57), [TC-008920](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L68), [TC-008921](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L69), [TC-008925](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L73), [TC-008940](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L88), [TC-008947](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L93), [TC-008963](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L105), [TC-008964](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L106), [TC-008968](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L110), [TC-008980](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L122), [TC-008987](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L127), [TC-009003](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L139), [TC-009004](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L140), [TC-009008](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L144), [TC-009019](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L155), [TC-009026](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L160), [TC-009042](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L171), [TC-009043](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L172), [TC-009047](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L176), [TC-009059](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L187), [TC-009066](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L192), [TC-009081](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L203), [TC-009082](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L204), [TC-009086](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L208), [TC-009098](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L219), [TC-009099](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L220), [TC-009106](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L225), [TC-009121](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L237), [TC-009122](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L238), [TC-009126](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L242), [TC-009139](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L254), [TC-009146](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L259), [TC-009161](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L270), [TC-009162](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L271), [TC-009166](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L275), [TC-009219](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L328), [TC-009220](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L329), [TC-009243](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L352), [TC-009244](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L353), [TC-009271](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L380), [TC-009272](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L381), [TC-009292](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L401), [TC-009293](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L402), [TC-009313](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L422), [TC-009314](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L423), [TC-009334](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L443), [TC-009335](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L444), [TC-009355](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L464), [TC-009356](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L465), [TC-009376](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L485), [TC-009377](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L486), [TC-009399](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L508), [TC-009400](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L509), [TC-009401](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L510), [TC-009402](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L511), [TC-009403](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L512), [TC-009404](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L513), [TC-009405](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L514), [TC-009406](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L515), [TC-009407](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L516), [TC-009627](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L736), [TC-009628](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L737), [TC-009639](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L748), [TC-009640](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L749), [TC-009655](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L764), [TC-009656](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L765), [TC-009665](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L774), [TC-009666](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L775), [TC-009675](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L784), [TC-009676](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L785), [TC-009680](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L789), [TC-009686](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L795), [TC-009717](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L826), [TC-009718](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L827), [TC-009720](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L829), [TC-009722](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L830), [TC-009723](#tc-009723), [TC-009724](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L832), [TC-009726](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L833), [TC-009727](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L834), [TC-009728](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L835), [TC-009729](#tc-009729), [TC-009730](#tc-009730), [TC-009731](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L838), [TC-009732](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L839)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009723](#tc-009723) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831)) | `needs_client_input` | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-009723.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json) |
| [TC-009729](#tc-009729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836)) | `needs_client_input` | EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined | Variable Information one byte over its documented maximum length (982) | [TD-TC-009729.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json) |
| [TC-009730](#tc-009730) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837)) | `needs_client_input` | EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | Variable Information Indicator value not in its documented valid values | [TD-TC-009730.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009723 | - | test case record [test_cases.jsonl line 831](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831) → `spec_basis[2]` | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | The quote cited for p.400 is not word-for-word in ATL105 |
| TC-009729 | - | test case record [test_cases.jsonl line 836](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step` | `request -> Variable Information Data Segment -> Variable Information (source_page), every step` = `null` | Outdated page cited for the POS Entry Mode table (Table 005) |
| TC-009729 | - | test case record [test_cases.jsonl line 836](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836) → `spec_basis[1]` | `spec_basis[1]` = p.148: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." | The quote cited for p.148 is not word-for-word in ATL105 |
| TC-009729 | - | test case record [test_cases.jsonl line 836](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836) → `spec_basis[2]` | `spec_basis[2]` = p.152: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.152 is not word-for-word in ATL105 |
| TC-009729 | - | test case record [test_cases.jsonl line 836](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836) → `spec_basis[4]` | `spec_basis[4]` = `p.426: "Variable Information: AN max 982"` | The quote cited for p.426 is not word-for-word in ATL105 |
| TC-009730 | - | test case record [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) → `spec_basis[0]` | `spec_basis[0]` = p.149: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." | The quote cited for p.149 is not word-for-word in ATL105 |
| TC-009730 | - | test case record [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) → `spec_basis[3]` | `spec_basis[3]` = p.154: "Transaction Transaction Attributes Sequence o SIC Information should be MCC/SIC code of third-party payment provider underlying retailer (Data Element 111, Table ID 007) o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.154 is not word-for-word in ATL105 |
| TC-009730 | - | test case record [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) → `spec_basis[4]` | `spec_basis[4]` = p.152: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.152 is not word-for-word in ATL105 |
| TC-009730 | - | test case record [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) → `spec_basis[5]` | `spec_basis[5]` = p.156: "Transaction Transaction Attributes Sequence Additional Data (Elelment 111, Table ID 56, Sub Table ID 01 to 08) if cards are issued in India and amount is above $52. o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | The quote cited for p.156 is not word-for-word in ATL105 |
| TC-009730 | - | test case record [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) → `spec_basis[6]` | `spec_basis[6]` = `p.422: "Variable Information Indicator: AN max 3"` | The quote cited for p.422 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).".
- Change the cited page from 246 to 555. The data values are not affected.
- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "Prompt Code: AN max 4" for p.400. Not word-for-word: all its words are on the cited page, but not in this form.
- The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, PDF p.246 (printed 12-29) does not contain it; it is on PDF p.555 (printed Appendix I-6).

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Element 113 Variable Information (Chapter 13), PDF p.426 (printed 13-86): "When Element No. 111 (Variable Information Indicator) has a value of 003 (AVS indicator), address information (street name, ZIP Code™/ZIP+4®) is included here." ([ATL105 text line 24187](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L24187))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Intended violation of a negative test (correct) | Prompt Code is empty | [TC-009723](#tc-009723) | `(empty)` | [TD-TC-009723.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |
| Intended violation of a negative test (correct) | Segment 111 length is wrong | [TC-009729](#tc-009729) | `1019` | [TD-TC-009729.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L7) → `Variable Information Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `1019`). |
| Intended violation of a negative test (correct) | Table 005 value is not valid | [TC-009729](#tc-009729), [TC-009730](#tc-009730) | `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-009729.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA`). |
| Intended violation of a negative test (correct) | Variable Information Indicator 'AAA' is not an ATL105 table ID | [TC-009730](#tc-009730) | `AAA` | [TD-TC-009730.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |
| Information | Join Account Number and expiry with '=' in the wire message | [TC-009226](#tc-009226), [TC-009250](#tc-009250), [TC-009388](#tc-009388), [TC-008874](#tc-008874) | `5196663933849620 / 3202` | [TD-TC-009226.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json#L14), [TD-TC-009226.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5196663933849620=3202. No change in the test data. |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-009719](#tc-009719) | `(absent)` | TD-TC-009719.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-009388](#tc-009388) | `000002` | [TD-TC-009388.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `093881`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-009723"></a>

### TC-009723 (BR3_TS175_TC1) - Required field Prompt Code omitted

**Test name:** SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 831](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831) · **Every field against ATL105:** [Result_MD_Folder/TC-009723.md](Result_MD_Folder/TC-009723.md) · **Step-by-step guide:** [TC-009723-Manual-Validation.md](Manual%20Validation/TC-009723-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `1030` | [TD-TC-009723.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-009723.json line 35](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L35) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 831](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831) → `spec_basis[2]` | Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `VZ15598162001` | [TD-TC-009723.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5187745894117864` | [TD-TC-009723.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-009723.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |

<details><summary>Test data - actual, step 1: TD-TC-009723.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "070",
      "InformationByte": "0",
      "TerminalIdentifier": "VZ15598162001",
      "PromptCode": "",
      "AccountNumber": "5187745894117864",
      "CardDiscretionaryBlockData": "1030",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097231",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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
          "VariableInformation": "00"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009723.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "070",  // D-13/I-01: recalculate: 053 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": "",  // N-01: different from step None ('Populate Prompt Code.') on purpose - the rule this negative test breaks; keep
      "AccountNumber": "5187745894117864",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3010 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3010 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097231",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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
          "VariableInformation": "00"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-009729"></a>

### TC-009729 (BR3_TS1_TC1) - Variable Information one byte over its documented maximum length (982)

**Test name:** EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 836](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836) · **Every field against ATL105:** [Result_MD_Folder/TC-009729.md](Result_MD_Folder/TC-009729.md) · **Step-by-step guide:** [TC-009729-Manual-Validation.md](Manual%20Validation/TC-009729-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Table 005 length is wrong | Test data defect | `` | [TD-TC-009729.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | 983 |
| Q-02 | Outdated page cited for the POS Entry Mode table (Table 005) | Citation issue | `request -> Variable Information Data Segment -> Variable Information (source_page), every step` = `null` | test case record [test_cases.jsonl line 836](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step` | Change the cited page from 246 to 555. The data values are not affected. |
| Q-03 | The quote cited for p.148 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = p.148: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." | test case record [test_cases.jsonl line 836](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.152 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = p.152: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 836](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836) → `spec_basis[2]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.426 is not word-for-word in ATL105 | Citation issue | `spec_basis[4]` = `p.426: "Variable Information: AN max 982"` | test case record [test_cases.jsonl line 836](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836) → `spec_basis[4]` | Quote the text exactly as it appears: "When Element No. 111 (Variable Information Indicator) has a value of 003 (AVS indicator), address information (street name, ZIP Code™/ZIP+4®) is included here.". |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009729.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=6FBCE8D39791EB91, 9F36=D876, 9F37=DEF660FD, 95=8000008000` | [TD-TC-009729.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009729.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Segment 111 length is wrong | Intended violation of a negative test (correct) | `1019` | [TD-TC-009729.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L7) → `Variable Information Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `1019`). |
| N-01 | Table 005 value is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-009729.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA`). |

<details><summary>Test data - actual, step 1: TD-TC-009729.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5194112665756134",
      "CardDiscretionaryBlockData": "300520194983167",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097291",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "1019",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "",
          "VariableInformation": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086FBCE8D39791EB919F2701809F3303E0F0C89F34035E03029F3501229F3602D8769F3704DEF660FD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009729.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // N-01: different from step None ('1019') on purpose - the rule this negative test breaks; keep; I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5194112665756134",
      "CardDiscretionaryBlockData": "300520194983167",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097291",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "1019",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "",
          "VariableInformation": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086FBCE8D39791EB919F2701809F3303E0F0C89F34035E03029F3501229F3602D8769F3704DEF660FD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009730"></a>

### TC-009730 (BR3_TS11_TC3) - Variable Information Indicator value not in its documented valid values

**Test name:** EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) · **Every field against ATL105:** [Result_MD_Folder/TC-009730.md](Result_MD_Folder/TC-009730.md) · **Step-by-step guide:** [TC-009730-Manual-Validation.md](Manual%20Validation/TC-009730-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0928` | [TD-TC-009730.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-09 | The terminal is described two different ways in the same message | Test data defect | `Table 005 = 328, Table 031 = 12` | [TD-TC-009730.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L27) → `Variable Information Data Segment → Table 005 and Table 031` | Keep Table 005 = 328 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases. |
| Q-03 | The quote cited for p.149 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = p.149: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." | test case record [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.154 is not word-for-word in ATL105 | Citation issue | `spec_basis[3]` = p.154: "Transaction Transaction Attributes Sequence o SIC Information should be MCC/SIC code of third-party payment provider underlying retailer (Data Element 111, Table ID 007) o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) → `spec_basis[3]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.152 is not word-for-word in ATL105 | Citation issue | `spec_basis[4]` = p.152: "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) → `spec_basis[4]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.156 is not word-for-word in ATL105 | Citation issue | `spec_basis[5]` = p.156: "Transaction Transaction Attributes Sequence Additional Data (Elelment 111, Table ID 56, Sub Table ID 01 to 08) if cards are issued in India and amount is above $52. o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." | test case record [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) → `spec_basis[5]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.422 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = `p.422: "Variable Information Indicator: AN max 3"` | test case record [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L837) → `spec_basis[6]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009730.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=67EEF54B5FB561F6, 9F36=127D, 9F37=C69B2783, 95=8000008000` | [TD-TC-009730.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L59) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009730.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Table 005 value is not valid | Intended violation of a negative test (correct) | `328` | [TD-TC-009730.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L27) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| N-01 | Variable Information Indicator 'AAA' is not an ATL105 table ID | Intended violation of a negative test (correct) | `AAA` | [TD-TC-009730.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |

<details><summary>Test data - actual, step 1: TD-TC-009730.json (click to expand)</summary>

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
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5174901109543833",
      "CardDiscretionaryBlockData": "0928",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097301",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "051",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "AAA",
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
          "VariableInformation": "328"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260867EEF54B5FB561F69F2701809F3303E0F0C89F34035E03029F3501229F3602127D9F3704C69B27839F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009730.json (changed lines end with //)</summary>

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
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5174901109543833",
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2809 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2809 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097301",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "051",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "AAA",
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
          "VariableInformation": "328"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260867EEF54B5FB561F69F2701809F3303E0F0C89F34035E03029F3501229F3602127D9F3704C69B27839F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009226"></a>

### TC-009226 (BR3_TS11_TC23) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 335](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335) · **Every field against ATL105:** [Result_MD_Folder/TC-009226.md](Result_MD_Folder/TC-009226.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-009226.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009226.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=FD5CD1B0D2B9C851, 9F36=1E97, 9F37=1DEE3613, 95=8000008000` | [TD-TC-009226.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `MZ3AAYCX, QQND0U7W, TTHXJWLT` | [TD-TC-009226.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009226.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json#L9), [TD-TC-009226.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-009226.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-009226.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5196663933849620 / 3202` | [TD-TC-009226.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json#L14), [TD-TC-009226.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5196663933849620=3202. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-009226.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5196663933849620",
      "CardDiscretionaryBlockData": "320220148087727",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "092261",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FD5CD1B0D2B9C8519F2701809F3303E0F0C89F34035E03029F3501229F36021E979F37041DEE36139F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009226.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5196663933849620",
      "CardDiscretionaryBlockData": "320220148087727",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "092261",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FD5CD1B0D2B9C8519F2701809F3303E0F0C89F34035E03029F3501229F36021E979F37041DEE36139F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-009226.step2.completion.json (click to expand)</summary>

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
        "CardType": "020"
      },
      "AccountNumber": "5196663933849620",
      "CardDiscretionaryBlockData": "3202",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "092261",
      "ApprovalNumber": "UYQ1F2",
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

<details open><summary>Test data - expected, step 2: TD-TC-009226.step2.completion.json (changed lines end with //)</summary>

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
        "CardType": "020"
      },
      "AccountNumber": "5196663933849620",
      "CardDiscretionaryBlockData": "3202",  // INFO: the wire message sends AccountNumber '=' this value: 5196663933849620=3202
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "092261",
      "ApprovalNumber": "UYQ1F2",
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

<details><summary>Test data - actual, step 3: TD-TC-009226.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "MZ3AAYCX",
      "SoftwareVersion": "QQND0U7W",
      "FirmwareVersion": "TTHXJWLT",
      "SequenceNumber": "092262",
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

<details open><summary>Test data - expected, step 3: TD-TC-009226.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "MZ3AAYCX",
      "SoftwareVersion": "QQND0U7W",
      "FirmwareVersion": "TTHXJWLT",
      "SequenceNumber": "092262",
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

<a id="tc-009250"></a>

### TC-009250 (BR3_TS12_TC20) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 359](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L359) · **Every field against ATL105:** [Result_MD_Folder/TC-009250.md](Result_MD_Folder/TC-009250.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-009250.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009250.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=9C226D62D54D309C, 9F36=C644, 9F37=FB0C1D1F, 95=8000008000` | [TD-TC-009250.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-009250.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `X48LR0B3, QGVEXCAB, PHPIJIKC` | [TD-TC-009250.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009250.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json#L9), [TD-TC-009250.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-009250.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-009250.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5146178907925372 / 2811` | [TD-TC-009250.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json#L14), [TD-TC-009250.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5146178907925372=2811. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-009250.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5146178907925372",
      "CardDiscretionaryBlockData": "281120123601710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "092501",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089C226D62D54D309C9F2701809F3303E0F0C89F34035E03029F3501229F3602C6449F3704FB0C1D1F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009250.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5146178907925372",
      "CardDiscretionaryBlockData": "281120123601710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "092501",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089C226D62D54D309C9F2701809F3303E0F0C89F34035E03029F3501229F3602C6449F3704FB0C1D1F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-009250.step2.completion.json (click to expand)</summary>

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
        "CardType": "020"
      },
      "AccountNumber": "5146178907925372",
      "CardDiscretionaryBlockData": "2811",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "092501",
      "ApprovalNumber": "6VUWET",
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

<details open><summary>Test data - expected, step 2: TD-TC-009250.step2.completion.json (changed lines end with //)</summary>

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
        "CardType": "020"
      },
      "AccountNumber": "5146178907925372",
      "CardDiscretionaryBlockData": "2811",  // INFO: the wire message sends AccountNumber '=' this value: 5146178907925372=2811
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "092501",
      "ApprovalNumber": "6VUWET",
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

<details><summary>Test data - actual, step 3: TD-TC-009250.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "X48LR0B3",
      "SoftwareVersion": "QGVEXCAB",
      "FirmwareVersion": "PHPIJIKC",
      "SequenceNumber": "092502",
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

<details open><summary>Test data - expected, step 3: TD-TC-009250.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "X48LR0B3",
      "SoftwareVersion": "QGVEXCAB",
      "FirmwareVersion": "PHPIJIKC",
      "SequenceNumber": "092502",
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

<a id="tc-009135"></a>

### TC-009135 (BR3_TS7_TC32) - Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned

**Test name:** Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 250](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L250) · **Every field against ATL105:** [Result_MD_Folder/TC-009135.md](Result_MD_Folder/TC-009135.md) · **Step-by-step guide:** [TC-009135-Manual-Validation.md](Manual%20Validation/TC-009135-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049, 056` | [TD-TC-009135.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json#L27) → `Variable Information Data Segment` | Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009135.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0929` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-009135.json (click to expand)</summary>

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
      "AccountNumber": "5161527891760486",
      "CardDiscretionaryBlockData": "0929",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "091351",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-009135.json (changed lines end with //)</summary>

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
      "AccountNumber": "5161527891760486",
      "CardDiscretionaryBlockData": "0929",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "091351",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<a id="tc-009227"></a>

### TC-009227 (BR3_TS11_TC24) - Running total / state: Authorization Only approved -> Totals Request

**Test name:** EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 336](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L336) · **Every field against ATL105:** [Result_MD_Folder/TC-009227.md](Result_MD_Folder/TC-009227.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Card Label (Totals) is not valid | Test data defect | `AO  ` | [TD-TC-009227.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00000000` | [TD-TC-009227.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json#L5) → `Totals Data Segment` | Leave out the AO bucket and send Grand Total 00000000 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009227.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=B194A703F3683982, 9F36=99AE, 9F37=41E27C24, 95=8000008000` | [TD-TC-009227.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `V4D52HRH, 4PYV238Z, SETJSZHM` | [TD-TC-009227.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009227.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-009227.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5184181462205852",
      "CardDiscretionaryBlockData": "310720115388681",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "092271",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601289C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B194A703F36839829F2701809F3303E0F0C89F34035E03029F3501229F360299AE9F370441E27C249F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009227.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5184181462205852",
      "CardDiscretionaryBlockData": "310720115388681",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "092271",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601289C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B194A703F36839829F2701809F3303E0F0C89F34035E03029F3501229F360299AE9F370441E27C249F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-009227.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "V4D52HRH",
      "SoftwareVersion": "4PYV238Z",
      "FirmwareVersion": "SETJSZHM",
      "SequenceNumber": "092272",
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

<details open><summary>Test data - expected, step 2: TD-TC-009227.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "V4D52HRH",
      "SoftwareVersion": "4PYV238Z",
      "FirmwareVersion": "SETJSZHM",
      "SequenceNumber": "092272",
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

<a id="tc-009719"></a>

### TC-009719 (BR3_TS29_TC1) - required segment 100 Standard Message Data Segment omitted

**Test name:** EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 828](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L828) · **Every field against ATL105:** [Result_MD_Folder/TC-009719.md](Result_MD_Folder/TC-009719.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-009719.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009719.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-009719.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-009719.json (click to expand)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083B42EF29C49FF8E39F2701809F3303E0F0C89F34035E03029F3501229F36020C7A9F37045826F5469F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009719.json (changed lines end with //)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083B42EF29C49FF8E39F2701809F3303E0F0C89F34035E03029F3501229F36020C7A9F37045826F5469F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009388"></a>

### TC-009388 (BR3_TS19_TC4) - Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined

**Test name:** Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `B020` (Mail/Phone Authorization Only), expected Response Code `2`; step 2 sends `6020` (Mail/Phone Purchase), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 497](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L497) · **Every field against ATL105:** [Result_MD_Folder/TC-009388.md](Result_MD_Folder/TC-009388.md) · **Step-by-step guide:** [TC-009388-Manual-Validation.md](Manual%20Validation/TC-009388-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009388.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step1.moto-auth-only.json#L9), [TD-TC-009388.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm | To confirm with BUYPASS / SME | `6020` | [TD-TC-009388.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-009388.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `093881`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5155255787735853 / 3006` | [TD-TC-009388.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json#L14), [TD-TC-009388.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5155255787735853=3006. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-009388.step1.moto-auth-only.json (click to expand)</summary>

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
        "TransactionType": "B",
        "CardType": "020"
      },
      "AccountNumber": "5155255787735853",
      "CardDiscretionaryBlockData": "0630",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "093881",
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

<details open><summary>Test data - expected, step 1: TD-TC-009388.step1.moto-auth-only.json (changed lines end with //)</summary>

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
        "TransactionType": "B",
        "CardType": "020"
      },
      "AccountNumber": "5155255787735853",
      "CardDiscretionaryBlockData": "0630",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "093881",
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

<details><summary>Test data - actual, step 2: TD-TC-009388.step2.completion.json (click to expand)</summary>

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
        "TransactionType": "6",
        "CardType": "020"
      },
      "AccountNumber": "5155255787735853",
      "CardDiscretionaryBlockData": "3006",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "ODWCD3",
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

<details open><summary>Test data - expected, step 2: TD-TC-009388.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
        "TransactionType": "6",
        "CardType": "020"
      },
      "AccountNumber": "5155255787735853",
      "CardDiscretionaryBlockData": "3006",  // INFO: the wire message sends AccountNumber '=' this value: 5155255787735853=3006
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('093881') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "ODWCD3",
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

<a id="tc-008874"></a>

### TC-008874 (BR3_TS1_TC25) - Valid flow: Purchase/Capture -> Purchase Reversal

**Test name:** EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L22) · **Every field against ATL105:** [Result_MD_Folder/TC-008874.md](Result_MD_Folder/TC-008874.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L22) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-008874.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=77726B575A18B366, 9F36=5365, 9F37=503D4858, 95=8000008000` | [TD-TC-008874.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-008874.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step1.purchase.json#L9), [TD-TC-008874.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5187067145061902 / 2901` | [TD-TC-008874.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step2.reversal.json#L14), [TD-TC-008874.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5187067145061902=2901. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-008874.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5187067145061902",
      "CardDiscretionaryBlockData": "290120151952004",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "088741",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260877726B575A18B3669F2701809F3303E0F0C89F34035E03029F3501229F360253659F3704503D48589F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-008874.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5187067145061902",
      "CardDiscretionaryBlockData": "290120151952004",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "088741",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260877726B575A18B3669F2701809F3303E0F0C89F34035E03029F3501229F360253659F3704503D48589F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-008874.step2.reversal.json (click to expand)</summary>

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
        "CardType": "020"
      },
      "AccountNumber": "5187067145061902",
      "CardDiscretionaryBlockData": "2901",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "088741",
      "ApprovalNumber": "AHHAA0",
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

<details open><summary>Test data - expected, step 2: TD-TC-008874.step2.reversal.json (changed lines end with //)</summary>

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
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5187067145061902",
      "CardDiscretionaryBlockData": "2901",  // INFO: the wire message sends AccountNumber '=' this value: 5187067145061902=2901
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "088741",
      "ApprovalNumber": "AHHAA0",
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

<a id="tc-009434"></a>

### TC-009434 (BR3_TS21_TC8) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7020` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 543](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L543) · **Every field against ATL105:** [Result_MD_Folder/TC-009434.md](Result_MD_Folder/TC-009434.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 543](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L543) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009434.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=A1412E1A904CD03C, 9F36=4CA5, 9F37=9403166C, 95=8000008000` | [TD-TC-009434.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `EC1AYF6Q, ICIUZVQS, 73FB5C66` | [TD-TC-009434.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009434.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-009434.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-009434.step1.return.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "5171099068413032",
      "CardDiscretionaryBlockData": "280820130561838",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "094341",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601079C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A1412E1A904CD03C9F2701809F3303E0F0C89F34035E03029F3501229F36024CA59F37049403166C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009434.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "5171099068413032",
      "CardDiscretionaryBlockData": "280820130561838",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "094341",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601079C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A1412E1A904CD03C9F2701809F3303E0F0C89F34035E03029F3501229F36024CA59F37049403166C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-009434.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "EC1AYF6Q",
      "SoftwareVersion": "ICIUZVQS",
      "FirmwareVersion": "73FB5C66",
      "SequenceNumber": "094342",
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

<details open><summary>Test data - expected, step 2: TD-TC-009434.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "EC1AYF6Q",
      "SoftwareVersion": "ICIUZVQS",
      "FirmwareVersion": "73FB5C66",
      "SequenceNumber": "094342",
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

1. **Other negative tests that break a second rule besides the one under test** - open [TC-009723](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831) and read the test name and objective, then open [TD-TC-009723.json line 35](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L35) → `Variable Information Data Segment → VariableInformationSection[0]`: actual `021`; expected: 021
2. **Card read from the chip or stripe, but the card data is only an MMYY expiry** - open [TC-009723](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831) and read the test name and objective, then open [TD-TC-009723.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `1030`; expected: `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.
3. **Totals Request does not match the transactions of the flow** - open [TC-009226](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335) and read the test name and objective, then open [TD-TC-009226.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-009723](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831) and read the test name and objective, then open [TD-TC-009723.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `VZ15598162001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-009135](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L250) and read the test name and objective, then open [TD-TC-009135.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json#L27) → `Variable Information Data Segment`: actual `tables sent: 005, 031, 030, 032, 049, 056`; expected: Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-009719](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L828) and read the test name and objective, then open [TD-TC-009719.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009719.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed** - open [TC-009388](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L497) and read the test name and objective, then open [TD-TC-009388.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode`: actual `6020`; expected: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
8. **EMV chip data is generated, not captured from a card or simulator** - open [TC-009729](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L836) and read the test name and objective, then open [TD-TC-009729.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
9. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-009723](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831) and read the test name and objective, then open [TD-TC-009723.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json#L11) → `Standard Message Data Segment → AccountNumber`: actual `5187745894117864`; expected: Client to supply the value; recalculate the segment length when it is filled in.
10. **Other points to confirm** - open [TC-009226](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335) and read the test name and objective, then open TD-TC-009226.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
11. **Totals Request device versions are generated placeholders** - open [TC-009226](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335) and read the test name and objective, then open [TD-TC-009226.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5) → `Totals Data Segment`: actual `MZ3AAYCX, QQND0U7W, TTHXJWLT`; expected: Use the versions of the certified device that runs the test.
12. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-009226](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L335) and read the test name and objective, then open [TD-TC-009226.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json#L5) → `Totals Data Segment`: actual `CC  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
13. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-009135](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L250) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0929`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
14. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-008874](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L22) and read the test name and objective, then open test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L22) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
15. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-009434](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L543) and read the test name and objective, then open [TD-TC-009434.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
16. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-009723](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831) and read the test name and objective, then open test case record [test_cases.jsonl line 831](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl#L831) → `spec_basis[2]`: actual `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"`; expected: Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).".

## Summary for BA

**16 defects in 11 of the 11 test cases; 5 of them are high priority.**

High priority:

- Other negative tests that break a second rule besides the one under test - 3 test case(s) (also in 27-11 (3 test cases)).
- Card read from the chip or stripe, but the card data is only an MMYY expiry - 2 test case(s) (also in 27-11 (4 test cases)).
- Totals Request does not match the transactions of the flow - 3 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 10 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 2 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (1); EMV chip data is generated, not captured from a card or simulator (7); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (1); Other points to confirm (2); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expiry format for stored credentials (entry mode 10) not stated (1); Expected Response Code not stated for a step, or several codes accepted (2); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (3).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 3 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | 4 | ELEM-A-RULE-010, ELEM-A-RULE-036 | VARINFO-RULE-013, ELEM-A-RULE-012 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 28 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| I-01 | Terminal Identifier is a generated placeholder | 838 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 11 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 49 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| S-05 | Other points to confirm | 86 | - | - | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 243 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 299 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 74 | - | SEG-RULE-055, SEG-RULE-056 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 102 | - | SEG-RULE-073, SEG-RULE-002 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 95 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 10 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 8 | - | CODE-RULE-052 | - |
| Q-02 | Quote is on a different page than cited | 1 | - | - | - |
| Q-03 | Quote is not word-for-word | 44 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 51 | - | - | - |

Basis rules, word for word from the compendium:

- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"
- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (1,365), 102 (211), 105 (74), 111 (1,366), 130 (250). Appendix I tables sent in Segment 111: 003 (19), 004 (2), 005 (1,366), 006 (8), 007 (58), 013 (2), 014 (8), 017 (1), 018 (8), 028 (7), 029 (7), 030 (421), 031 (1,366), 032 (172), 039 (8), 040 (12), 041 (8), 042 (8), 049 (178), 056 (172), 060 (8), 072 (7), 073 (8), 082 (10).

12 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [new in v2026-5]: "Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81" - about segment 102
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [updated in v2026-5]: "Visa Fleet EMV 2.0 or MasterCard Enhanced Fleet EMV + I-049/18 = 2/3 + network returns → Table 034 (≤32); I-049/18 = 0/1 or absent → not returned (updated v2026-5) pK-26" - about info table I-049
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [updated in v2026-5]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent (updated v2026-5) pK-31" - about info table I-049
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-057** (compendium p.264; spec pK-30, pI-78–pI-79) [new in v2026-5]: "Table 038 received → merchant retains TLID and sends it in I-072 on subsequent MasterCard/Maestro txns (new v2026-5) pK-30, pI-78–pI-79" - about info table I-072
- **VARINFO-RULE-184** (compendium p.262; spec pI-78–pI-79) [new in v2026-5]: "Subsequent MasterCard/Maestro txn whose original response contained K-038 → Table 072 carries the retained TLID (ans, ≤22, special characters allowed) (new v2026-5) pI-78–pI-79" - about info table I-072

Also new or updated, but about other card brands or networks only (not checked for a MasterCard Credit run): VARINFO-RULE-195, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `mastercard_credit:main:20261130-165005-eff5e6` - 26 result(s) recorded by the AI / SME review between 2026-11-30T18:08 and 2026-11-30T18:24: NEEDS_SME 13 · COMPLIANT 7 · CONFIRMED 4 · REJECTED 2. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `9eda2ad2` | **COMPLIANT** | TC-008853 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-008853.json and its sidecar. The test case is a Purchase/Capture approved (BR3_TS1_TC4), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `2e9f12e2` | **COMPLIANT** | TC-008853 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-008853.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `38942345` | **COMPLIANT** | TC-009594 | NONE | Segment 111 -> Table 078 | `(absent); ProductCode=400` | Table 078 constraints apply when Table 078 is sent | VARINFO-RULE-188 | high | Worklist main A3: Opened TD-TC-009594.json and its sidecar; tables sent: 005, 031, 030, not 078. The rule constrains Table 078 when it is sent and does not require inventing it for this request. | copilot |
| 4 | `2381868e` | **COMPLIANT** | TC-008871 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A4: Opened TD-TC-008871.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 5 | `10fcb85a` | **NEEDS_SME** | TC-008873 | NONE | Segment 111 -> Table 082 | `0318; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A5: Opened TD-TC-008873.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 6 | `a052123d` | **COMPLIANT** | TC-008873 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 0318` | Optional for MasterCard Credit; presence or absence alone is not a defect | VARINFO-RULE-197 | high | Worklist main A6: Opened TD-TC-008873.json and its sidecar. This verdict checks the optionality of Table 082 for MasterCard Credit only, not the execution-time uniqueness of an awaited transaction number. | copilot |
| 7 | `94f3fe0f` | **NEEDS_SME** | TC-008893 | NONE | Request I-049/18; response K-034 | `I-049=071Y; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A7: Opened TD-TC-008893.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `8e5b4cdd` | **NEEDS_SME** | TC-008893 | NONE | Request I-049/22; response K-038 | `I-049=071Y; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A8: Opened TD-TC-008893.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `946b74f7` | **NEEDS_SME** | TC-008893 | NONE | Request I-049/26; response K-039 | `I-049=071Y; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A9: Opened TD-TC-008893.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `8bd8776d` | **NEEDS_SME** | TC-008893 | NONE | Request I-049/27; response K-045 | `I-049=071Y; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A10: Opened TD-TC-008893.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `eba53cde` | **COMPLIANT** | TC-008938 | NONE | Step 2 Segment 111 -> Table 072 | `5GTJF7MQILJ4UAOJ3HYJ5E (22 characters); runtime_link to the step 1 response` | Retain the original response TLID in the subsequent request | ADDINFO-RULE-057 | high | Worklist main A11: Opened TD-TC-008938.step1.purchase.json and TD-TC-008938.step2.reversal.json with both sidecars. Step 1 requests I-049/22=Y; step 2 carries a 22-character Table 072 and the sidecar links it to the step 1 response. This checks the declared wiring, not an executed host response. | copilot |
| 12 | `bd175552` | **COMPLIANT** | TC-008938 | NONE | Step 2 Segment 111 -> Table 072 | `5GTJF7MQILJ4UAOJ3HYJ5E (22 characters); runtime_link to the step 1 response` | Retain the original response TLID in the subsequent request | VARINFO-RULE-184 | high | Worklist main A12: Opened TD-TC-008938.step1.purchase.json and TD-TC-008938.step2.reversal.json with both sidecars. Step 1 requests I-049/22=Y; step 2 carries a 22-character Table 072 and the sidecar links it to the step 1 response. This checks the declared wiring, not an executed host response. | copilot |
| 13 | `0a0f023e` | **NEEDS_SME** | TC-009723 | D-09 (TABLE_005) | Segment 111 -> Table 005 | `021` | Resolve whether this scenario requires full rather than partial track data | VARINFO-RULE-013 | medium | Worklist main C1: Opened TD-TC-009723.json. The negative objective is 'Required field Prompt Code omitted'. Appendix J lists 02 as magnetic stripe with partial track data and 90 as full track; the finding assumes a magnetic-stripe test always means 90, which the evidence does not establish, so this  | copilot |
| 14 | `47dfe73e` | **NEEDS_SME** | TC-009723 | D-13 (FIELD_12) | Step 1 Segment 100 -> CardDiscretionaryBlockData | `1030; Table 005=021` | Resolve the card-data layout against the actual source card data | ELEM-A-RULE-010 | medium | Worklist main C2: Opened TD-TC-009723.json (line 12) and the sidecar. The request uses partial magnetic-stripe entry mode 02. The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. | copilot |
| 15 | `efada6d3` | **CONFIRMED** | TC-009226 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `CC count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 16 | `b54c4d52` | **CONFIRMED** | TC-009135 | D-11 (COF_INDICATORS_MISSING) | Segment 111 -> Table 049 sub-table 02 | `Table 005=101, 032=08001C, 049=071Y; 049/02 absent` | Table 049 sub-table 02 present with M or C | VARINFO-RULE-098 | high | Worklist main C4: Opened TD-TC-009135.json and its sidecar. Entry mode 10 and Table 032/08=C identify a subsequent credential-on-file transaction; Table 049 does not carry the required Transaction Initiation Indicator. | copilot |
| 17 | `06b1c444` | **REJECTED** | TC-009719 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C5: Opened TD-TC-009719.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 18 | `0d0a3446` | **NEEDS_SME** | TC-009388 | S-05 (X_MOTO_COMPLETION_CODE) | Step 2 Segment 100 -> PromptCode | `6020` | BUYPASS-confirmed Mail/Phone completion Transaction Type | - | medium | Worklist main C6: Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-009388.step1.moto-auth-only.json | copilot |
| 19 | `016f1330` | **NEEDS_SME** | TC-008874 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-008874.step1.purchase. | copilot |
| 20 | `774c858a` | **NEEDS_SME** | TC-009226 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C8: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-009226.step1.auth-only.json, TD-TC-009226.step2.completi | copilot |
| 21 | `201442c8` | **NEEDS_SME** | TC-009135 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0929` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C9: Opened TD-TC-009135.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 22 | `0911cc23` | **NEEDS_SME** | TC-009226 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `CC  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C10: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-009226.step1.au | copilot |
| 23 | `cb7c2825` | **NEEDS_SME** | TC-009434 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C11: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-009434.step1.return.json, TD-TC-009434.step2.totals.json. | copilot |
| 24 | `a639a901` | **CONFIRMED** | TC-008892 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5117992295665209` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-008892.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 25 | `aae0dec4` | **CONFIRMED** | TC-008886 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> EncryptedPINBlockData | `8DE031224F2F4AD4D7750E7B474D42F0270B` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-008886.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 26 | `fc8ba37f` | **REJECTED** | TC-009227 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'AO'` | 'AO' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P6 (FIELD_105_13, not in the worklist): opened TD-TC-009227.step1.auth-only.json, TD-TC-009227.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The valida | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 2]: "carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14"
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [result 3]: "every product code in 078 also present in Product Code Data Segment 102"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 4]: "Table 032 sub-table 11 → Reserved"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 5]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 6]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 7]: "I-049/18 = 0/1 or absent → not returned"
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [result 8]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 9]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 10]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ADDINFO-RULE-057** (compendium p.264; spec pK-30, pI-78–pI-79) [result 11]: "merchant retains TLID and sends it in I-072 on subsequent MasterCard/Maestro txns"
- **VARINFO-RULE-184** (compendium p.262; spec pI-78–pI-79) [result 12]: "Table 072 carries the retained TLID (ans, ≤22, special characters allowed)"
- **VARINFO-RULE-013** (compendium p.257; spec pI-6) [result 13]: "Table 005 POS Entry Mode populated, 3 digits (Appendix J)"
- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31) [result 14]: "Track 2 swipe → data between sentinels split at ="
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 15]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **VARINFO-RULE-098** (compendium p.260; spec pI-40) [result 16]: "All subsequent COF txns → 049/02 present (M or C)"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 21]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 22]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 23]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.69** [result 26]: "AO Authorization only"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 2,954 files with their SHA-256; 2,954 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_cases/test_cases.jsonl) | `26e3e9f9966755f1…` | yes |
| [test_data/TD-TC-009723.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009723.json) | `dc403bc96d2df393…` | yes |
| [test_data/TD-TC-009729.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009729.json) | `872c259d80307033…` | yes |
| [test_data/TD-TC-009730.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009730.json) | `5d9e6658ad84d993…` | yes |
| [test_data/TD-TC-009226.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step1.auth-only.json) | `fe0a0859589a28ff…` | yes |
| [test_data/TD-TC-009226.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step2.completion.json) | `b24373f71c7615ba…` | yes |
| [test_data/TD-TC-009226.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009226.step3.totals.json) | `041e5632824478df…` | yes |
| [test_data/TD-TC-009250.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step1.auth-only.json) | `8bcb7d740a28dad5…` | yes |
| [test_data/TD-TC-009250.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step2.completion.json) | `ce4fe61bc303cf11…` | yes |
| [test_data/TD-TC-009250.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009250.step3.totals.json) | `3d938bc225e553ac…` | yes |
| [test_data/TD-TC-009135.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009135.json) | `330e595ba2610b74…` | yes |
| [test_data/TD-TC-009227.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step1.auth-only.json) | `8fdca51a82818f48…` | yes |
| [test_data/TD-TC-009227.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009227.step2.totals.json) | `5199b54b92f2b919…` | yes |
| [test_data/TD-TC-009719.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009719.json) | `26e4f4dd4dd17663…` | yes |
| [test_data/TD-TC-009388.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step1.moto-auth-only.json) | `1bf72c671b8ebe30…` | yes |
| [test_data/TD-TC-009388.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009388.step2.completion.json) | `03b0fe2e7c54894c…` | yes |
| [test_data/TD-TC-008874.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step1.purchase.json) | `419deb25c60b8f28…` | yes |
| [test_data/TD-TC-008874.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-008874.step2.reversal.json) | `467f3ad3ae262195…` | yes |
| [test_data/TD-TC-009434.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step1.return.json) | `7c7958fc6b76a56c…` | yes |
| [test_data/TD-TC-009434.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_credit/test_data/TD-TC-009434.step2.totals.json) | `9c20d9e35c3e30c4…` | yes |

The other 1,421 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-009723.md](Result_MD_Folder/TC-009723.md) | BR3_TS175_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009729.md](Result_MD_Folder/TC-009729.md) | BR3_TS1_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009730.md](Result_MD_Folder/TC-009730.md) | BR3_TS11_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009226.md](Result_MD_Folder/TC-009226.md) | BR3_TS11_TC23: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009250.md](Result_MD_Folder/TC-009250.md) | BR3_TS12_TC20: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009135.md](Result_MD_Folder/TC-009135.md) | BR3_TS7_TC32: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009227.md](Result_MD_Folder/TC-009227.md) | BR3_TS11_TC24: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009719.md](Result_MD_Folder/TC-009719.md) | BR3_TS29_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009388.md](Result_MD_Folder/TC-009388.md) | BR3_TS19_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-008874.md](Result_MD_Folder/TC-008874.md) | BR3_TS1_TC25: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009434.md](Result_MD_Folder/TC-009434.md) | BR3_TS21_TC8: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-009723-Manual-Validation.md](Manual%20Validation/TC-009723-Manual-Validation.md) | BR3_TS175_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-009729-Manual-Validation.md](Manual%20Validation/TC-009729-Manual-Validation.md) | BR3_TS1_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-009730-Manual-Validation.md](Manual%20Validation/TC-009730-Manual-Validation.md) | BR3_TS11_TC3: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-009135-Manual-Validation.md](Manual%20Validation/TC-009135-Manual-Validation.md) | BR3_TS7_TC32: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-009388-Manual-Validation.md](Manual%20Validation/TC-009388-Manual-Validation.md) | BR3_TS19_TC4: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\mastercard_credit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\mastercard_credit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 839 test cases of the run; this sheet covers the test cases above.

