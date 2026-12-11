# Run 27-11, terminal & host operations part: defect sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Terminal_Host_Operations_Defect_Sheet_Easy_Read.md](Terminal_Host_Operations_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

Terminal & host operations part of the run set `mastercard_Credit_27_11_24`. The sheet shows every defect the validator finds in this part, with all affected test cases, and the actual and expected test data of representative test cases.

| Item | Value |
|---|---|
| Run | [terminal_and_host_operations](../../mastercard_Credit_27_11_24/terminal_and_host_operations/) - MasterCard Credit run of 27 Nov 2026, build `mastercard-credit-generated-0cdd09bc67` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-5 (November 06, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 (1).pdf` |
| Test cases | [TC-010726](#tc-010726), [TC-010722](#tc-010722), [TC-010758](#tc-010758), [TC-010728](#tc-010728), [TC-010547](#tc-010547) |
| AI result | FAIL 2 · BLOCKED 1 · REVIEW 1 · DEVICE 1 |
| Readiness | 2 `blocked_verification`, 2 `needs_client_input`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 24-11 run

The same validator (same ATL105 rules) was run on the 24-11 run (`run_set_24_11_mastercard`, 207 test cases, 46 test data files: FAIL 2 · BLOCKED 10 · REVIEW 30 · DEVICE 164 · NOT CHECKED 1) and on this run (213 test cases, 46 test data files: FAIL 2 · BLOCKED 10 · REVIEW 30 · DEVICE 170 · NOT CHECKED 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `run_set_24_11_mastercard:terminal_and_host_operations:20261125-183353-e77f1d` and `mastercard_Credit_27_11_24:terminal_and_host_operations:20261127-171107-62a3bc`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Every defect kind - 24-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 24-11 (207 TCs) | this run (213 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 1 | 1 | same |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 1 | 1 | same |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 23 | 23 | same |
| Q-02 | Quote is on a different page than cited | Citation issue | 6 | 6 | same |
| Q-03 | Quote is not word-for-word | Citation issue | 9 | 11 | more |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 12 | 12 | same |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 1 | 1 | same |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 11 | 11 | same |
| C-08 | Same request as another test case (difference only on the device / response side) | To confirm with BUYPASS / SME | 13 | 13 | same |

New in this run: none. Gone: none.

### Not checked field by field

32 of the 213 test cases of this part send request types the validator has no trained ATL105 rules for: Proprietary Data Load Request (10), Electronic Mail Request (8), Table Load Request (3), Totals with Proprietary Data Load Request (2), TransArmor Key Load Request (2), CA Public Key File Load Request (2), Communications Test Request (1), Phone Load Request (1), Date and Time Load Request (1), Software Load Request (1), Moneris Key Load Request (1). For these only the test case level was checked (status, expected response, citations, identical requests); their test data must be reviewed against their Chapter 11 / 12 layouts by hand.

## Defects in this sheet

**In the run** = test cases of the whole run (213) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Negative tests that break a second rule besides the one under test](#d1) | 1 | 1 | Test data defect | D-09 (also in 24-11 (1 test cases)) | High |
| [2. Totals Request does not match the transactions of the flow](#d2) | 1 | 1 | Test data defect | D-01 (also in 24-11 (1 test cases)) | High |
| [3. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d3) | 12 | 3 | Awaiting client input / run-time value | I-01 (also in 24-11 (12 test cases)) | High |
| [4. EMV chip data is generated, not captured from a card or simulator](#d4) | 1 | 1 | Awaiting client input / run-time value | I-04 (also in 24-11 (1 test cases)) | Medium |
| [5. Totals Request device versions are generated placeholders](#d5) | 11 | 2 | Awaiting client input / run-time value | I-05 (also in 24-11 (11 test cases)) | Medium |
| [6. Expected Response Code not stated for a step, or several codes accepted](#d6) | 23 | 3 | Test case issue to correct | C-04 (also in 24-11 (23 test cases)) | Medium |
| [7. Same request as another test case (difference only on the device / response side)](#d7) | 13 | 1 | To confirm with BUYPASS / SME | C-08 (also in 24-11 (13 test cases)) | Medium |
| [8. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d8) | 17 | 1 | Citation issue | Q-02 (also in 24-11 (15 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** D-09 (also in 24-11 (1 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-010726](#tc-010726)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010726](#tc-010726) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181)) | `blocked_verification` | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined | Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined | [TD-TC-010726.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step1.totals.json), [TD-TC-010726.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010726 | 2 | [TD-TC-010726.step2.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Leave out the CC bucket and send Grand Total 00000000

### Why this is a defect

- Section 9.2 counts each approved transaction into its card bucket: . The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3729](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3729))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3731](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3731))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-010726](#tc-010726), step 2, `TD-TC-010726.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // D-09: Leave out the CC bucket and send Grand Total 00000000
```

<a id="d2"></a>

## Defect 2: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** D-01 (also in 24-11 (1 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-010722](#tc-010722)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010722](#tc-010722) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177)) | `blocked_verification` | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response | Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response | [TD-TC-010722.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step1.totals.json), [TD-TC-010722.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010722 | 2 | [TD-TC-010722.step2.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Leave out the CC bucket and send Grand Total 00000000

### Why this is a defect

- Section 9.2 counts each approved transaction into its card bucket: . The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.

**BA explanation:** "The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason."

### Acceptance criteria

- Card bucket count/amount and Grand Total are computed from the approved steps of the flow; an Authorization Only goes to the AO bucket; a bucket with net count 0 is not sent.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3729](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3729))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3731](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3731))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-010722](#tc-010722), step 2, `TD-TC-010722.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // D-01: Leave out the CC bucket and send Grand Total 00000000
```

<a id="d3"></a>

## Defect 3: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 3 shown (12 in the run) · **Defect id:** I-01 (also in 24-11 (12 test cases))

<details><summary>All 12 test cases of the run with this defect (click to expand)</summary>

[TC-010716](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L171), [TC-010717](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L172), [TC-010718](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L173), [TC-010719](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L174), [TC-010720](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L175), [TC-010721](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L176), [TC-010722](#tc-010722), [TC-010723](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L178), [TC-010724](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L179), [TC-010725](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L180), [TC-010726](#tc-010726), [TC-010758](#tc-010758)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010726](#tc-010726) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181)) | `blocked_verification` | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined | Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined | [TD-TC-010726.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step1.totals.json), [TD-TC-010726.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json) |
| [TC-010722](#tc-010722) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177)) | `blocked_verification` | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response | Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response | [TD-TC-010722.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step1.totals.json), [TD-TC-010722.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json) |
| [TC-010758](#tc-010758) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L213)) | `needs_client_input` | Downloads (Downline Load Request): Transaction response requests a download → device sends a Partial Table Load | Transaction response requests a download -> device sends a Partial Table Load | [TD-TC-010758.step1.purchase.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json), [TD-TC-010758.step2.table-load.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step2.table-load.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010726 | - |  → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-010722 | - |  → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-010758 | - | [TD-TC-010758.step1.purchase.json line 9](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-010758](#tc-010758), step 1, `TD-TC-010758.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "083",
// expected
"SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d4"></a>

## Defect 4: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (1 in the run) · **Defect id:** I-04 (also in 24-11 (1 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-010758](#tc-010758)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010758](#tc-010758) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L213)) | `needs_client_input` | Downloads (Downline Load Request): Transaction response requests a download → device sends a Partial Table Load | Transaction response requests a download -> device sends a Partial Table Load | [TD-TC-010758.step1.purchase.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json), [TD-TC-010758.step2.table-load.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step2.table-load.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010758 | - | [TD-TC-010758.step1.purchase.json line 51](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-010758 | - | [TD-TC-010758.step1.purchase.json line 54](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=22F91638A4535D60, 9F36=8609, 9F37=C507316F, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

<a id="d5"></a>

## Defect 5: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 2 shown (11 in the run) · **Defect id:** I-05 (also in 24-11 (11 test cases))

<details><summary>All 11 test cases of the run with this defect (click to expand)</summary>

[TC-010716](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L171), [TC-010717](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L172), [TC-010718](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L173), [TC-010719](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L174), [TC-010720](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L175), [TC-010721](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L176), [TC-010722](#tc-010722), [TC-010723](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L178), [TC-010724](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L179), [TC-010725](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L180), [TC-010726](#tc-010726)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010726](#tc-010726) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181)) | `blocked_verification` | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined | Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined | [TD-TC-010726.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step1.totals.json), [TD-TC-010726.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json) |
| [TC-010722](#tc-010722) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177)) | `blocked_verification` | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response | Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response | [TD-TC-010722.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step1.totals.json), [TD-TC-010722.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010726 | 1 | [TD-TC-010726.step1.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step1.totals.json#L5) → `Totals Data Segment` | `WD3WZHJ3, ICWD8AIO, MCE811NK` | The device version fields of the Totals Request are generated values |
| TC-010722 | 1 | [TD-TC-010722.step1.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step1.totals.json#L5) → `Totals Data Segment` | `SG6BCVLJ, CPHAXO35, A4171VBF` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-010726](#tc-010726), step 1, `TD-TC-010726.step1.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
```

<a id="d6"></a>

## Defect 6: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 3 shown (23 in the run) · **Defect id:** C-04 (also in 24-11 (23 test cases))

<details><summary>All 23 test cases of the run with this defect (click to expand)</summary>

[TC-010722](#tc-010722), [TC-010723](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L178), [TC-010724](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L179), [TC-010726](#tc-010726), [TC-010727](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L182), [TC-010729](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L184), [TC-010730](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L185), [TC-010731](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L186), [TC-010732](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L187), [TC-010737](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L192), [TC-010738](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L193), [TC-010739](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L194), [TC-010740](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L195), [TC-010741](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L196), [TC-010747](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L202), [TC-010749](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L204), [TC-010752](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L207), [TC-010753](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L208), [TC-010754](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L209), [TC-010755](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L210), [TC-010756](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L211), [TC-010757](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L212), [TC-010758](#tc-010758)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010726](#tc-010726) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181)) | `blocked_verification` | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined | Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined | [TD-TC-010726.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step1.totals.json), [TD-TC-010726.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json) |
| [TC-010722](#tc-010722) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177)) | `blocked_verification` | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response | Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response | [TD-TC-010722.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step1.totals.json), [TD-TC-010722.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json) |
| [TC-010758](#tc-010758) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L213)) | `needs_client_input` | Downloads (Downline Load Request): Transaction response requests a download → device sends a Partial Table Load | Transaction response requests a download -> device sends a Partial Table Load | [TD-TC-010758.step1.purchase.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json), [TD-TC-010758.step2.table-load.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step2.table-load.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010726 | - | test case record [test_cases.jsonl line 181](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-010722 | - | test case record [test_cases.jsonl line 177](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-010758 | - | test case record [test_cases.jsonl line 213](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L213) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |

### Expected behavior

- State the expected Response Code for this transaction type (from BUYPASS or a reference run).
- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.
- The test case accepts any of K = see Element 83; L = see Element 83; M = see Element 83; O = see Element 83; T = see Element 83; Y = see Element 83 for the table load step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d7"></a>

## Defect 7: Same request as another test case (difference only on the device / response side)

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (13 in the run) · **Defect id:** C-08 (also in 24-11 (13 test cases))

<details><summary>All 13 test cases of the run with this defect (click to expand)</summary>

[TC-010728](#tc-010728), [TC-010733](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L188), [TC-010734](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L189), [TC-010735](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L190), [TC-010736](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L191), [TC-010742](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L197), [TC-010743](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L198), [TC-010744](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L199), [TC-010745](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L200), [TC-010746](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L201), [TC-010748](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L203), [TC-010750](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L205), [TC-010757](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L212)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010728](#tc-010728) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L183)) | `needs_client_input` | Totals with Proprietary Data Load Request: Totals with the device's card table version and host discount data declined | Totals with the device's card table version and host discount data (333333) declined | [TD-TC-010728.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010728.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010728 | 1 | TD-TC-010728.json vs TD-TC-010727.json | `expected 1 vs 5/6/B/D/N/W` | Same request as TC-010727 (BROP_TS3_TC1) |

### Expected behavior

- Check the difference on the device / in the response; optionally use another card.

### Why it matters

- Apart from the Sequence Number the message is identical to TC-010727 (all segments compared). TC-010727 expects 5/6/B/D/N/W; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS.

### Acceptance criteria

- Check the difference on the device or in the response; optionally use another card.

<a id="d8"></a>

## Defect 8: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 1 shown (17 in the run) · **Defect id:** Q-02 (also in 24-11 (15 test cases))

<details><summary>All 17 test cases of the run with this defect (click to expand)</summary>

[TC-010546](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L1), [TC-010547](#tc-010547), [TC-010548](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L3), [TC-010550](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L5), [TC-010557](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L12), [TC-010560](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L15), [TC-010561](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L16), [TC-010567](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L22), [TC-010588](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L43), [TC-010594](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L49), [TC-010613](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L68), [TC-010615](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L70), [TC-010625](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L80), [TC-010638](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L93), [TC-010671](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L126), [TC-010707](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L162), [TC-010710](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L165)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010547](#tc-010547) ([definition](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L2)) | `ready` | Device & terminal behaviour: Return/Refund disabled → not offered at the device | Return/Refund disabled (card type 166) -> not offered at the device |  |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010547 | - | test case record [test_cases.jsonl line 2](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L2) → `spec_basis[3]` | `spec_basis[3]` = p.161: "The following credit cards are supported for EMV processing: ... MasterCard" | The quote cited for p.161 is on the neighbouring page |

### Expected behavior

- Cite p.160 instead of p.161.

### Why it matters

- The test case quotes "The following credit cards are supported for EMV processing: ... MasterCard" for p.161. Found on a neighbouring page, not the cited one (p.160).

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-010726"></a>

### TC-010726 (BROP_TS2_TC11) - Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined

**Test name:** Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined. **What the test does:** step 1 sends `` (?), expected Response Code 7/C/E/M/V; step 2 sends `` (?), expected Response Code `1`.

**Status:** `blocked_verification` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 181](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) · **Every field against ATL105:** [Result_MD_Folder/TC-010726.md](Result_MD_Folder/TC-010726.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-010726.step2.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 181](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `WD3WZHJ3, ICWD8AIO, MCE811NK` | [TD-TC-010726.step1.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step1.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` |  → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-010726.step1.totals.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "084",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "333333",
      "HardwareVersion": "WD3WZHJ3",
      "SoftwareVersion": "ICWD8AIO",
      "FirmwareVersion": "MCE811NK",
      "SequenceNumber": "107261",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-010726.step1.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
      "SegmentType": "105",
      "SegmentLength": "084",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "333333",
      "HardwareVersion": "WD3WZHJ3",
      "SoftwareVersion": "ICWD8AIO",
      "FirmwareVersion": "MCE811NK",
      "SequenceNumber": "107261",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-010726.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "4V9ZGR7E",
      "SoftwareVersion": "MXC70WLY",
      "FirmwareVersion": "IYIE11MG",
      "SequenceNumber": "107262",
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

<details open><summary>Test data - expected, step 2: TD-TC-010726.step2.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // D-09: Leave out the CC bucket and send Grand Total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "4V9ZGR7E",
      "SoftwareVersion": "MXC70WLY",
      "FirmwareVersion": "IYIE11MG",
      "SequenceNumber": "107262",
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

<a id="tc-010722"></a>

### TC-010722 (BROP_TS2_TC7) - Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response

**Test name:** Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response. **What the test does:** step 1 sends `` (?), expected Response Code 5/6/B/D/N/W; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `blocked_verification` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 177](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177) · **Every field against ATL105:** [Result_MD_Folder/TC-010722.md](Result_MD_Folder/TC-010722.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-010722.step2.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 177](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `SG6BCVLJ, CPHAXO35, A4171VBF` | [TD-TC-010722.step1.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step1.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` |  → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-010722.step1.totals.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "084",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "333333",
      "HardwareVersion": "SG6BCVLJ",
      "SoftwareVersion": "CPHAXO35",
      "FirmwareVersion": "A4171VBF",
      "SequenceNumber": "107221",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-010722.step1.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
      "SegmentType": "105",
      "SegmentLength": "084",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "333333",
      "HardwareVersion": "SG6BCVLJ",
      "SoftwareVersion": "CPHAXO35",
      "FirmwareVersion": "A4171VBF",
      "SequenceNumber": "107221",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-010722.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "8C9NFJFH",
      "SoftwareVersion": "BAABH28D",
      "FirmwareVersion": "LW534WKF",
      "SequenceNumber": "107222",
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

<details open><summary>Test data - expected, step 2: TD-TC-010722.step2.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // D-01: Leave out the CC bucket and send Grand Total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "8C9NFJFH",
      "SoftwareVersion": "BAABH28D",
      "FirmwareVersion": "LW534WKF",
      "SequenceNumber": "107222",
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

<a id="tc-010758"></a>

### TC-010758 (BROP_TS9_TC7) - Transaction response requests a download -> device sends a Partial Table Load

**Test name:** Downloads (Downline Load Request): Transaction response requests a download → device sends a Partial Table Load. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code K/L/M/O/T/Y.

**Status:** `needs_client_input` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 213](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L213) · **Every field against ATL105:** [Result_MD_Folder/TC-010758.md](Result_MD_Folder/TC-010758.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 213](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L213) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-010758.step1.purchase.json line 51](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=22F91638A4535D60, 9F36=8609, 9F37=C507316F, 95=8000008000` | [TD-TC-010758.step1.purchase.json line 54](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-010758.step1.purchase.json line 9](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| SCOPE | Table Load Request: not checked field by field | Not checked - request type outside the validator's trained ATL105 rules | `Table Load Request` | TD-TC-010758.step2.table-load.json | Check the request against its Chapter 11 layout by hand. |

<details><summary>Test data - actual, step 1: TD-TC-010758.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5142153881702612",
      "CardDiscretionaryBlockData": "270920182778036",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107581",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260822F91638A4535D609F2701809F3303E0F0C89F34035E03029F3501229F360286099F3704C507316F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-010758.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5142153881702612",
      "CardDiscretionaryBlockData": "270920182778036",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107581",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260822F91638A4535D609F2701809F3303E0F0C89F34035E03029F3501229F360286099F3704C507316F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-010758.step2.table-load.json (click to expand)</summary>

```json
{
  "Table Load Request": {
    "Table Load Request fields": {
      "InformationByte": "?",
      "TerminalIdentifier": "JX41894821001",
      "LoadType": "P",
      "HardwareVersion": "E6GA18UM",
      "SoftwareVersion": "M0151IE4",
      "FirmwareVersion": "IRM9U0XS"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-010758.step2.table-load.json (changed lines end with //)</summary>

```jsonc
{
  "Table Load Request": {
    "Table Load Request fields": {
      "InformationByte": "?",
      "TerminalIdentifier": "JX41894821001",
      "LoadType": "P",
      "HardwareVersion": "E6GA18UM",
      "SoftwareVersion": "M0151IE4",
      "FirmwareVersion": "IRM9U0XS"
    }
  }
}
```

</details>

<a id="tc-010728"></a>

### TC-010728 (BROP_TS3_TC2) - Totals with the device's card table version and host discount data (333333) declined

**Test name:** Totals with Proprietary Data Load Request: Totals with the device's card table version and host discount data declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 183](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L183) · **Every field against ATL105:** [Result_MD_Folder/TC-010728.md](Result_MD_Folder/TC-010728.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-08 | Same request as TC-010727 (BROP_TS3_TC1) | To confirm with BUYPASS / SME | `expected 1 vs 5/6/B/D/N/W` | TD-TC-010728.json vs TD-TC-010727.json | Check the difference on the device / in the response; optionally use another card. |
| SCOPE | Totals with Proprietary Data Load Request: not checked field by field | Not checked - request type outside the validator's trained ATL105 rules | `Totals with Proprietary Data Load Request` | TD-TC-010728.json | Check the request against its Chapter 11 layout by hand. |

<details><summary>Test data - actual, step 1: TD-TC-010728.json (click to expand)</summary>

```json
{
  "Totals with Proprietary Data Load Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals with Proprietary Data Load Data Segment": {
      "SegmentType": "119",
      "SegmentLength": "153",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "333333",
      "HardwareVersion": "7016L2XX",
      "SoftwareVersion": "4GUHK3VA",
      "FirmwareVersion": "6Y77VE22",
      "SequenceNumber": "000001",
      "DeviceCardTableVersion": "58147230599259049266834321020259701",
      "HostDiscountTimestamp": "202506151430",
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

<details open><summary>Test data - expected, step 1: TD-TC-010728.json (changed lines end with //)</summary>

```jsonc
{
  "Totals with Proprietary Data Load Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals with Proprietary Data Load Data Segment": {
      "SegmentType": "119",
      "SegmentLength": "153",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "333333",
      "HardwareVersion": "7016L2XX",
      "SoftwareVersion": "4GUHK3VA",
      "FirmwareVersion": "6Y77VE22",
      "SequenceNumber": "000001",
      "DeviceCardTableVersion": "58147230599259049266834321020259701",
      "HostDiscountTimestamp": "202506151430",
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

<a id="tc-010547"></a>

### TC-010547 (BROP_TS1_TC2) - Return/Refund disabled (card type 166) -> not offered at the device

**Test name:** Device & terminal behaviour: Return/Refund disabled → not offered at the device. **What the test does:** .

**Status:** `ready` · **AI result:** DEVICE - Device-only test: run it on the terminal (no message to BUYPASS) · **Test case record:** [test_cases.jsonl line 2](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L2) · **Every field against ATL105:** [Result_MD_Folder/TC-010547.md](Result_MD_Folder/TC-010547.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| Q-02 | The quote cited for p.161 is on the neighbouring page | Citation issue | `spec_basis[3]` = p.161: "The following credit cards are supported for EMV processing: ... MasterCard" | test case record [test_cases.jsonl line 2](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L2) → `spec_basis[3]` | Cite p.160 instead of p.161. |

## How to demonstrate the defects during the BA discussion

1. **Negative tests that break a second rule besides the one under test** - open [TC-010726](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) and read the test name and objective, then open [TD-TC-010726.step2.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Leave out the CC bucket and send Grand Total 00000000
2. **Totals Request does not match the transactions of the flow** - open [TC-010722](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177) and read the test name and objective, then open [TD-TC-010722.step2.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Leave out the CC bucket and send Grand Total 00000000
3. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-010726](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) and read the test name and objective, then open  → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
4. **EMV chip data is generated, not captured from a card or simulator** - open [TC-010758](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L213) and read the test name and objective, then open [TD-TC-010758.step1.purchase.json line 51](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
5. **Totals Request device versions are generated placeholders** - open [TC-010726](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) and read the test name and objective, then open [TD-TC-010726.step1.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step1.totals.json#L5) → `Totals Data Segment`: actual `WD3WZHJ3, ICWD8AIO, MCE811NK`; expected: Use the versions of the certified device that runs the test.
6. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-010726](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) and read the test name and objective, then open test case record [test_cases.jsonl line 181](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) → `step 1 expected_response`: actual `step 1 expected_response` = `null`; expected: State the expected Response Code for this transaction type (from BUYPASS or a reference run).
7. **Same request as another test case (difference only on the device / response side)** - open [TC-010728](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L183) and read the test name and objective, then open TD-TC-010728.json vs TD-TC-010727.json: actual `expected 1 vs 5/6/B/D/N/W`; expected: Check the difference on the device / in the response; optionally use another card.
8. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-010547](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L2) and read the test name and objective, then open test case record [test_cases.jsonl line 2](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L2) → `spec_basis[3]`: actual `spec_basis[3]` = p.161: "The following credit cards are supported for EMV processing: ... MasterCard"; expected: Cite p.160 instead of p.161.

## Summary for BA

**8 defects in 5 of the 5 test cases; 3 of them are high priority.**

High priority:

- Negative tests that break a second rule besides the one under test - 1 test case(s) (also in 24-11 (1 test cases)).
- Totals Request does not match the transactions of the flow - 1 test case(s) (also in 24-11 (1 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 3 test case(s) (also in 24-11 (12 test cases)).

Medium and low priority: EMV chip data is generated, not captured from a card or simulator (1); Totals Request device versions are generated placeholders (2); Expected Response Code not stated for a step, or several codes accepted (3); Same request as another test case (difference only on the device / response side) (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (1).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-5 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-5 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 1 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 1 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| I-01 | Terminal Identifier is a generated placeholder | 12 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 1 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-05 | Totals Request device versions are generated placeholders | 11 | - | SEG-RULE-055, SEG-RULE-056 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 23 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| C-08 | Same request as another test case (difference only on the device / response side) | 13 | - | - | - |
| Q-02 | Quote is on a different page than cited | 6 | - | - | - |
| Q-03 | Quote is not word-for-word | 11 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (1), 105 (13), 109 (8), 111 (1), 116 (2), 118 (10), 119 (2), 130 (1), 132 (2). Appendix I tables sent in Segment 111: 005 (1), 030 (1), 031 (1).

2 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `mastercard_Credit_27_11_24:terminal_and_host_operations:20261127-171107-62a3bc` - 4 result(s) recorded by the AI / SME review between 2026-11-27T17:16 and 2026-11-27T17:17: NEEDS_SME 3 · REJECTED 1. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `9ca3033d` | **NEEDS_SME** | TC-010726 | D-09 (TOTALS_FLOW_MISMATCH) | Step 2 Segment 105 -> totals | `CC count 00001; amount/grand total 00000000` | Use the known device/settlement opening balance to judge totals | CODE-RULE-052, SEG-RULE-058 | medium | Worklist TH C1: Opened both Totals Request legs and sidecars. Neither leg creates a financial transaction; totals are awaited for a settlement date and no starting balance is stated. Assuming an empty CC bucket from no financial legs is not justified, so the extra-violation label needs SME. | copilot |
| 2 | `8562859c` | **NEEDS_SME** | TC-010722 | D-01 (TOTALS_FLOW_MISMATCH) | Step 2 Segment 105 -> totals | `CC count 00001; amount/grand total 00000000` | Judge against the device's known starting totals for the requested date | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | medium | Worklist TH C2: Opened both totals requests and sidecars. They retrieve totals rather than add purchases, and the sidecar awaits device totals; the evidence gives no opening balance. The rules do not establish the validator's assumed zero-count bucket. | copilot |
| 3 | `d6ff500a` | **NEEDS_SME** | TC-010722 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `Tier FLAG with explicit acceptable totals codes` | Specify host pending-data state to select a single response code | - | medium | Worklist TH C3: Opened the definition, both requests and sidecars. The definition does include an outcome class and acceptable codes even though the finding prints ? (FLAG); without host state a single exact code is unresolved, not safely a confirmed missing-code defect. | copilot |
| 4 | `e95365d0` | **REJECTED** | TC-010728 | C-08 (X_SAME_REQUEST) | Request identity versus TC-010727 and host execution precondition | `Identical request; TC-010728 explicitly sets host/simulator to decline` | Keep the documented host setup distinguishing positive and negative operation tests | - | high | Worklist TH C4: Opened both definitions, requests and sidecars. Although the requests match, TC-010728 explicitly declares the host/simulator decline setup while TC-010727 expects approval; the distinction is already documented on the execution side, so an identical request is not a defect to fix. | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 1]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 2]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 120 files with their SHA-256; 120 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl) | `5389ab5139400008…` | yes |
| [test_data/TD-TC-010726.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step1.totals.json) | `c1ab02222c30643f…` | yes |
| [test_data/TD-TC-010726.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json) | `1b9b70f187068da1…` | yes |
| [test_data/TD-TC-010722.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step1.totals.json) | `43aec9b193334d37…` | yes |
| [test_data/TD-TC-010722.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json) | `db5b6196e7427020…` | yes |
| [test_data/TD-TC-010758.step1.purchase.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json) | `a2d4eae30c77bc02…` | yes |
| [test_data/TD-TC-010758.step2.table-load.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010758.step2.table-load.json) | `317a097b4070f075…` | yes |
| [test_data/TD-TC-010728.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010728.json) | `2c9414f33d45caeb…` | yes |

The other 39 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-010726.md](Result_MD_Folder/TC-010726.md) | BROP_TS2_TC11: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010722.md](Result_MD_Folder/TC-010722.md) | BROP_TS2_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010758.md](Result_MD_Folder/TC-010758.md) | BROP_TS9_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010728.md](Result_MD_Folder/TC-010728.md) | BROP_TS3_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010547.md](Result_MD_Folder/TC-010547.md) | BROP_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run mastercard_Credit_27_11_24 --out mc2711_review2 --compare-to run_set_24_11_mastercard:main:20261125-183353-e77f1d`. The validator ran on all 213 test cases of the run; this sheet covers the test cases above.

