# Run 27-11, terminal & host operations part - defects explained simply

This is the easy-read version of [Terminal_Host_Operations_Defect_Sheet.md](Terminal_Host_Operations_Defect_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `mastercard_Credit_27_11_24`, terminal and host operations part, 213 test cases · run key `mastercard_Credit_27_11_24:terminal_and_host_operations:20261127-170637-783596` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

## How to check a defect yourself

1. Open the example's **test data** file at the line given (the link opens it) and find the field named in **Where is the issue**. Its value is the **Actual**; the **Expected** says what it should be.
2. Open the ATL105 specification [BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf) at the **PDF page** given - the page number your PDF viewer shows; the page number printed in the footer is in brackets - and read the quoted sentence or the field definition. Every quoted sentence was found word for word on that page by the tool.
3. Open the [compendium](../../ATL105_Reference_Compendium.pdf) at the page given and read the rule.
4. If the example is right, the other test cases listed under it have the same defect.

Page numbers: the **Check it by hand** lines give pages of the 2026-3 PDF. The validator reads the 2026-4 release, so page numbers inside its own texts (Actual, Expected, What is the issue) are pages of the 2026-4 PDF and are marked '2026-4 PDF p.N'; the printed page in the footer is usually the same in both.

<details><summary>Words used in this sheet (click to open)</summary>

| Word | Meaning |
|---|---|
| Test case (TC) | What a test does and what it expects - one line of `test_cases/test_cases.jsonl`. |
| Test data (TD) | The message a test sends to the BUYPASS host, one file per step in `test_data/`. |
| Step | A test can send several messages: step 1 is usually the original transaction (for example a purchase), step 2 a follow-on (for example the reversal that cancels it). |
| Segment | A block of the message. Segment 100 (Standard Message Data Segment) is in every request; Segment 111 (Variable Information Data Segment) carries numbered information tables. |
| Element / field | One value of the message, numbered and described in ATL105 Chapter 13 (for example Element 12, Card Discretionary Block Data). |
| Table | A numbered piece of information inside Segment 111, described in ATL105 Appendix I (for example Table 005, Point-of-Service Entry Mode: how the card was read). |
| Response Code | The host's answer to a request (approved, declined, ...), Element 83. |
| Reversal / void | A follow-on message that cancels an earlier transaction; it must repeat the original's data. |
| MMYY / YYMM | A card expiry date written month-year (0928 = September 2028) or year-month (2809). |
| Totals Request | A message with the count and amount of the terminal's transactions, per card type. |
| Placeholder / stand-in | A made-up value the generator uses until the client supplies the real one. |
| Validator / AI review | The validator is the automatic ATL105 checker; the AI review is Copilot re-checking the validator's findings against the ATL105 compendium. |

</details>

## Defects at a glance

**5 defects** in 40 test cases of the 213 test cases of this part · priority High 2 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Negative tests that break a second rule besides the one under test](#p1) | High | TC-010726 | 1 | not reviewed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-010722 | 1 | not reviewed |
| 3 | [Expected Response Code not stated for a step, or several codes accepted](#p3) | Medium | TC-010722 | 23 | not reviewed |
| 4 | [The quote cited for p.330 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p4) | Low | TC-010557 | 11 | not reviewed |
| 5 | [The quote cited for p.161 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p5) | Low | TC-010546 | 6 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Negative tests that break a second rule besides the one under test

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TOTALS_FLOW_MISMATCH · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 1](Terminal_Host_Operations_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-010726** (BROP_TS2_TC11) - Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined ([test case line 181](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181)) |
| **Test data** | step 1: [TD-TC-010726.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step1.totals.json) · **step 2: [TD-TC-010726.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-010726.step2.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Leave out the CC bucket and send Grand Total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: . The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. |

**The test data lines - actual, then expected** (`TD-TC-010726.step2.totals.json`):

```jsonc
// line 5 - actual
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // D-09: Leave out the CC bucket and send Grand Total 00000000
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232)

Only this test case has this defect.

<a id="p2"></a>

### 2. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 2](Terminal_Host_Operations_Defect_Sheet.md#d2)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-010722** (BROP_TS2_TC7) - Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response ([test case line 177](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177)) |
| **Test data** | step 1: [TD-TC-010722.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step1.totals.json) · **step 2: [TD-TC-010722.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-010722.step2.totals.json line 5](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Leave out the CC bucket and send Grand Total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: . The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. |

**The test data lines - actual, then expected** (`TD-TC-010722.step2.totals.json`):

```jsonc
// line 5 - actual
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // D-01: Leave out the CC bucket and send Grand Total 00000000
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232)
- **CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)
- **SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)

Only this test case has this defect.

<a id="p3"></a>

### 3. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 23 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 6](Terminal_Host_Operations_Defect_Sheet.md#d6)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-010722** (BROP_TS2_TC7) - Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response ([test case line 177](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177)) |
| **Test data** | step 1: [TD-TC-010722.step1.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step1.totals.json) · step 2: [TD-TC-010722.step2.totals.json](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 177](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L177)) → `step 1 expected_response` |
| **Actual** | `step 1 expected_response` = `null` |
| **Expected** | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

<details><summary>The other 22 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-010723](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L178) | BROP_TS2_TC8 | Totals Request: Totals for a date before the third most recent date with activity → declined |
| [TC-010724](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L179) | BROP_TS2_TC9 | Totals Request: Totals with an end-of-day password that does not match the merchant profile → declined |
| [TC-010726](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) | BROP_TS2_TC11 | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined |
| [TC-010727](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L182) | BROP_TS3_TC1 | Totals with Proprietary Data Load Request: Totals with the device's card table version and host discount data |
| [TC-010729](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L184) | BROP_TS4_TC1 | Electronic Mail Request: Retrieve nonproprietary electronic mail |
| [TC-010730](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L185) | BROP_TS4_TC2 | Electronic Mail Request: Retrieve proprietary electronic mail |
| [TC-010731](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L186) | BROP_TS4_TC3 | Electronic Mail Request: Reset the electronic mail status flag |
| [TC-010732](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L187) | BROP_TS4_TC4 | Electronic Mail Request: Submit electronic mail |
| [TC-010737](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L192) | BROP_TS5_TC1 | Proprietary Data Load Request: Retrieve custom receipt text |
| [TC-010738](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L193) | BROP_TS5_TC2 | Proprietary Data Load Request: Retrieve the dynamic card table |
| [TC-010739](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L194) | BROP_TS5_TC3 | Proprietary Data Load Request: Submit site configuration data |
| [TC-010740](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L195) | BROP_TS5_TC4 | Proprietary Data Load Request: Retrieve host discount data after a Totals Response with proprietary data pending |
| [TC-010741](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L196) | BROP_TS5_TC5 | Proprietary Data Load Request: Submit fuel volume data |
| [TC-010747](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L202) | BROP_TS6_TC1 | TransArmor Key Load Request: TransArmor key load |
| [TC-010749](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L204) | BROP_TS7_TC1 | CA Public Key File Load Request: CA public key file load |
| [TC-010752](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L207) | BROP_TS9_TC1 | Downloads (Downline Load Request): Partial Table Load |
| [TC-010753](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L208) | BROP_TS9_TC2 | Downloads (Downline Load Request): Phone Load |
| [TC-010754](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L209) | BROP_TS9_TC3 | Downloads (Downline Load Request): Date and Time Load |
| [TC-010755](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L210) | BROP_TS9_TC4 | Downloads (Downline Load Request): Software Load |
| [TC-010756](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L211) | BROP_TS9_TC5 | Downloads (Downline Load Request): Moneris Key Load |
| [TC-010757](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L212) | BROP_TS9_TC6 | Downloads (Downline Load Request): Table Load with the merchant profile load flag not set → error message block only |
| [TC-010758](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L213) | BROP_TS9_TC7 | Downloads (Downline Load Request): Transaction response requests a download → device sends a Partial Table Load |

</details>

<a id="p4"></a>

### 4. The quote cited for p.330 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 11 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 8](Terminal_Host_Operations_Defect_Sheet.md#d8)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-010557** (BROP_TS1_TC14) - Device & terminal behaviour: Soft constraint: Device behaviour - Pause Indicator - ATL105 ([test case line 12](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L12)) |
| **Test data** | no test data file (the test case has no request) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 12](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L12)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = p.330: "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." for p.330. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 10 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-010567](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L22) | BROP_TS1_TC22 | Device & terminal behaviour: Ordering: Ordering check: Expiration Date |
| [TC-010588](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L43) | BROP_TS1_TC43 | Device & terminal behaviour: Device checkpoint: Device behaviour - 12 checks - ATL105 [about 'BUYPASS Card Type appears when Prompt Code 904'] |
| [TC-010594](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L49) | BROP_TS1_TC49 | Device & terminal behaviour: Device checkpoint: Device behaviour - 2 checks - ATL105 [in General Retail · attended POS] |
| [TC-010613](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L68) | BROP_TS1_TC68 | Device & terminal behaviour: Device checkpoint: Device behaviour - 7 checks - ATL105 |
| [TC-010615](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L70) | BROP_TS1_TC70 | Device & terminal behaviour: Device checkpoint: Device behaviour - CA Public Key File Block - ATL105 |
| [TC-010625](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L80) | BROP_TS1_TC80 | Device & terminal behaviour: Device checkpoint: Device behaviour - Terminal Display /Printer Message - ATL105 |
| [TC-010638](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L93) | BROP_TS1_TC93 | Device & terminal behaviour: Device checkpoint: Terminal / device certification - 10 checks - ATL105 |
| [TC-010671](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L126) | BROP_TS1_TC126 | Device & terminal behaviour: Device checkpoint: Terminal / device certification - 2 checks - ATL105 [about 'Terminal Capability values must be populated'] |
| [TC-010707](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L162) | BROP_TS1_TC162 | Device & terminal behaviour: Device checkpoint: Terminal / device certification - Terminal Display Communications Message - ATL105 |
| [TC-010710](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L165) | BROP_TS1_TC165 | Device & terminal behaviour: Device checkpoint: Terminal / device certification - 'For TA-VE, EDATA is processor code, colon, Encrypted' - ATL105 |

</details>

<a id="p5"></a>

### 5. The quote cited for p.161 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 6 · **Priority:** Low · **Defect id:** Q-02 / QUOTE_PAGE_DRIFT · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 8](Terminal_Host_Operations_Defect_Sheet.md#d8)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-010546** (BROP_TS1_TC1) - Device & terminal behaviour: Store and Forward blocking window → no off-line approval inside the window ([test case line 1](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L1)) |
| **Test data** | no test data file (the test case has no request) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 1](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L1)) → `spec_basis[5]` |
| **Actual** | `spec_basis[5]` = p.161: "The following credit cards are supported for EMV processing: ... MasterCard" |
| **Expected** | Cite p.160 instead of p.161. |
| **What is the issue** | The test case quotes "The following credit cards are supported for EMV processing: ... MasterCard" for p.161. Found on a neighbouring page, not the cited one (p.160). |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 5 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-010547](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L2) | BROP_TS1_TC2 | Device & terminal behaviour: Return/Refund disabled → not offered at the device |
| [TC-010548](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L3) | BROP_TS1_TC3 | Device & terminal behaviour: Void/Reversal disabled → not offered at the device |
| [TC-010550](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L5) | BROP_TS1_TC4 | Device & terminal behaviour: Preauthorization disabled → not offered at the device |
| [TC-010560](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L15) | BROP_TS1_TC5 | Device & terminal behaviour: Before the first successful Table Load every transaction except downline loads is refused at the device |
| [TC-010561](../../mastercard_Credit_27_11_24/terminal_and_host_operations/test_cases/test_cases.jsonl#L16) | BROP_TS1_TC6 | Device & terminal behaviour: Local totals grouped by Card Label; Authorization only and stored value buckets kept out of the grand total |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `mastercard_Credit_27_11_24:terminal_and_host_operations:20261127-170637-783596` (validated 2026-11-27T17:07, status `recorded`).
- Only defects are listed. Not listed here: 1 point to confirm with BUYPASS / SME (13 test cases), 4 kinds of value awaited from the client or at run time (12 test cases), 32 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Terminal_Host_Operations_Defect_Sheet.md](Terminal_Host_Operations_Defect_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key mastercard_Credit_27_11_24:terminal_and_host_operations:20261127-170637-783596`
