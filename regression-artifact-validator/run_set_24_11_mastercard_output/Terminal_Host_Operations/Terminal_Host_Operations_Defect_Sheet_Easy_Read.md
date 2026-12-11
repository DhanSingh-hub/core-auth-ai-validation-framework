# Run 24-11, terminal & host operations part - defects explained simply

This is the easy-read version of [Terminal_Host_Operations_Defect_Sheet.md](Terminal_Host_Operations_Defect_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `run_set_24_11_mastercard`, terminal and host operations part, 207 test cases · run key `run_set_24_11_mastercard:terminal_and_host_operations:20261125-183353-e77f1d` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

## How to check a defect yourself

1. Open the example's **test data** file at the line given (the link opens it) and find the field named in **Where is the issue**. Its value is the **Actual**; the **Expected** says what it should be.
2. Open the ATL105 specification [BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf) at the **PDF page** given - the page number your PDF viewer shows; the page number printed in the footer is in brackets - and read the quoted sentence or the field definition. Every quoted sentence was found word for word on that page by the tool.
3. Open the [compendium](../../ATL105_Reference_Compendium.pdf) at the page given and read the rule.
4. If the example is right, the other test cases listed under it have the same defect.

Page numbers: the **Check it by hand** lines give pages of the 2026-3 PDF. The validator reads the 2026-5 release, so page numbers inside its own texts (Actual, Expected, What is the issue) are pages of the 2026-5 PDF and are marked '2026-5 PDF p.N'; the printed page in the footer is usually the same in both.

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

**6 defects** in 39 test cases of the 207 test cases of this part · priority High 2 · Medium 2 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Negative tests that break a second rule besides the one under test](#p1) | High | TC-001961 | 1 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-001957 | 1 | confirmed |
| 3 | [Same request as another test case (difference only on the device / response side)](#p3) | Medium | TC-001963 | 1 | confirmed |
| 4 | [Expected Response Code not stated for a step, or several codes accepted](#p4) | Medium | TC-001958 | 22 | not reviewed - the same finding was rejected on TC-001957 |
| 5 | [The quote cited for p.330 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p5) | Low | TC-001803 | 9 | not reviewed |
| 6 | [The quote cited for p.161 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p6) | Low | TC-001787 | 6 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Negative tests that break a second rule besides the one under test

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TOTALS_FLOW_MISMATCH · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 1](Terminal_Host_Operations_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001961** (BROP_TS2_TC11) - Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined ([test case line 175](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L175)) |
| **Test data** | step 1: [TD-TC-001961.step1.totals.json](../../run_set_24_11_mastercard/terminal_and_host_operations/test_data/TD-TC-001961.step1.totals.json) · **step 2: [TD-TC-001961.step2.totals.json](../../run_set_24_11_mastercard/terminal_and_host_operations/test_data/TD-TC-001961.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-001961.step2.totals.json line 5](../../run_set_24_11_mastercard/terminal_and_host_operations/test_data/TD-TC-001961.step2.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Leave out the CC bucket and send Grand Total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: . The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. |
| **AI review** | **CONFIRMED** (medium): The flow has only two Totals Requests and step 1 reports no card bucket; step 2 asks for the totals of the settlement date returned by step 1, so a CC bucket with one transaction is not derived from the flow and is a second deviation in this decline test (G-06: a stand-in that breaks a content rule stands). |

**The test data lines - actual, then expected** (`TD-TC-001961.step2.totals.json`):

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
- **SEG-RULE-058** (compendium p.39) [AI review]: "card type with no data -> its category total is not sent" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)
- **SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)

Only this test case has this defect.

<a id="p2"></a>

### 2. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 2](Terminal_Host_Operations_Defect_Sheet.md#d2)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-001957** (BROP_TS2_TC7) - Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response ([test case line 171](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L171)) |
| **Test data** | step 1: [TD-TC-001957.step1.totals.json](../../run_set_24_11_mastercard/terminal_and_host_operations/test_data/TD-TC-001957.step1.totals.json) · **step 2: [TD-TC-001957.step2.totals.json](../../run_set_24_11_mastercard/terminal_and_host_operations/test_data/TD-TC-001957.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-001957.step2.totals.json line 5](../../run_set_24_11_mastercard/terminal_and_host_operations/test_data/TD-TC-001957.step2.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Leave out the CC bucket and send Grand Total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: . The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. |
| **AI review** | **CONFIRMED** (medium): No financial transaction happens in the flow and step 1 sends no card bucket for the batch, so the totals of the same settlement date cannot hold a CC transaction; the stand-in values contradict the flow (G-06). |

**The test data lines - actual, then expected** (`TD-TC-001957.step2.totals.json`):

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
- **SEG-RULE-058** (compendium p.39) [AI review]: "card type with no data -> its category total is not sent" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)
- **SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)
- **CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)

Only this test case has this defect.

<a id="p3"></a>

### 3. Same request as another test case (difference only on the device / response side)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** Medium · **Defect id:** C-08 / X_SAME_REQUEST · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 7](Terminal_Host_Operations_Defect_Sheet.md#d7)

**In simple words:** Two test cases send exactly the same request (only the Sequence Number differs). Any difference between them can only come from the device or the response side.

| Example | |
|---|---|
| **Test case** | **TC-001963** (BROP_TS3_TC2) - Totals with Proprietary Data Load Request: Totals with the device's card table version and host discount data declined ([test case line 177](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L177)) |
| **Test data** | **step 1: [TD-TC-001963.json](../../run_set_24_11_mastercard/terminal_and_host_operations/test_data/TD-TC-001963.json)** |
| **Where is the issue** | TD-TC-001963.json vs TD-TC-001962.json |
| **Actual** | `expected 1 vs 5/6/B/D/N/W` |
| **Expected** | Check the difference on the device / in the response; optionally use another card. |
| **What is the issue** | Apart from the Sequence Number the message is identical to TC-001962 (all segments compared). TC-001962 expects 5/6/B/D/N/W; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS. |
| **AI review** | **CONFIRMED** (high): The two messages are identical, so the decline can only come from the host or simulator trigger listed in TC-001963's open items; the point stays to confirm with BUYPASS. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

The validator reports the same finding for 12 more test cases; they were not reviewed one by one, so they are points to confirm with BUYPASS / SME in the technical sheet.

<a id="p4"></a>

### 4. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 22 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 6](Terminal_Host_Operations_Defect_Sheet.md#d6)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-001958** (BROP_TS2_TC8) - Totals Request: Totals for a date before the third most recent date with activity → declined ([test case line 172](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L172)) |
| **Test data** | step 1: [TD-TC-001958.json](../../run_set_24_11_mastercard/terminal_and_host_operations/test_data/TD-TC-001958.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 172](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L172)) → `expected_response.response_code (step 1)` |
| **Actual** | `expected_response.response_code (step 1)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 7 = see Element 83; C = see Element 83; E = see Element 83; M = see Element 83; V = see Element 83 for the totals step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

**Note:** the AI review checked this same validator finding on TC-001957 and rejected it (medium confidence): Step 1 states the approved outcome with the approved-totals codes, so a run can pass or fail on the Response Code; the finding's statement that the expected response is left open does not match the test case. Whether one code should be named is the separate point recorded for DE TC-001069. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 21 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001959](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L173) | BROP_TS2_TC9 | Totals Request: Totals with an end-of-day password that does not match the merchant profile → declined |
| [TC-001961](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L175) | BROP_TS2_TC11 | Totals Request: Totals for a specified settlement date (MMDDYY) returned by a prior Totals Response declined |
| [TC-001962](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L176) | BROP_TS3_TC1 | Totals with Proprietary Data Load Request: Totals with the device's card table version and host discount data |
| [TC-001964](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L178) | BROP_TS4_TC1 | Electronic Mail Request: Retrieve nonproprietary electronic mail |
| [TC-001965](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L179) | BROP_TS4_TC2 | Electronic Mail Request: Retrieve proprietary electronic mail |
| [TC-001966](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L180) | BROP_TS4_TC3 | Electronic Mail Request: Reset the electronic mail status flag |
| [TC-001967](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L181) | BROP_TS4_TC4 | Electronic Mail Request: Submit electronic mail |
| [TC-001972](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L186) | BROP_TS5_TC1 | Proprietary Data Load Request: Retrieve custom receipt text |
| [TC-001973](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L187) | BROP_TS5_TC2 | Proprietary Data Load Request: Retrieve the dynamic card table |
| [TC-001974](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L188) | BROP_TS5_TC3 | Proprietary Data Load Request: Submit site configuration data |
| [TC-001975](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L189) | BROP_TS5_TC4 | Proprietary Data Load Request: Retrieve host discount data after a Totals Response with proprietary data pending |
| [TC-001976](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L190) | BROP_TS5_TC5 | Proprietary Data Load Request: Submit fuel volume data |
| [TC-001982](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L196) | BROP_TS6_TC1 | TransArmor Key Load Request: TransArmor key load |
| [TC-001984](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L198) | BROP_TS7_TC1 | CA Public Key File Load Request: CA public key file load |
| [TC-001987](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L201) | BROP_TS9_TC1 | Downloads (Downline Load Request): Partial Table Load |
| [TC-001988](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L202) | BROP_TS9_TC2 | Downloads (Downline Load Request): Phone Load |
| [TC-001989](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L203) | BROP_TS9_TC3 | Downloads (Downline Load Request): Date and Time Load |
| [TC-001990](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L204) | BROP_TS9_TC4 | Downloads (Downline Load Request): Software Load |
| [TC-001991](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L205) | BROP_TS9_TC5 | Downloads (Downline Load Request): Moneris Key Load |
| [TC-001992](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L206) | BROP_TS9_TC6 | Downloads (Downline Load Request): Table Load with the merchant profile load flag not set → error message block only |
| [TC-001993](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L207) | BROP_TS9_TC7 | Downloads (Downline Load Request): Transaction response requests a download → device sends a Partial Table Load |

</details>

<a id="p5"></a>

### 5. The quote cited for p.330 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 9 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 8](Terminal_Host_Operations_Defect_Sheet.md#d8)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-001803** (BROP_TS1_TC17) - Device & terminal behaviour: Soft constraint: Device behaviour - Pause Indicator - ATL105 ([test case line 17](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L17)) |
| **Test data** | no test data file (the test case has no request) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 17](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L17)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = p.330: "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "Host 5 66 Pause 1 C Indicates that the device should pause Indicator approximately one second before proceeding." for p.330. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 8 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001817](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L31) | BROP_TS1_TC31 | Device & terminal behaviour: Ordering: Ordering check: Expiration Date |
| [TC-001820](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L34) | BROP_TS1_TC34 | Device & terminal behaviour: Ordering: Ordering check: 'For TA-VE, EDATA is processor code, colon, Encrypted' |
| [TC-001844](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L58) | BROP_TS1_TC58 | Device & terminal behaviour: Device checkpoint: Device behaviour - 12 checks - ATL105 [about 'BUYPASS Card Type appears when Prompt Code 904'] |
| [TC-001857](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L71) | BROP_TS1_TC71 | Device & terminal behaviour: Device checkpoint: Device behaviour - 2 checks - ATL105 [about 'Element No'] |
| [TC-001881](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L95) | BROP_TS1_TC95 | Device & terminal behaviour: Device checkpoint: Device behaviour - 7 checks - ATL105 |
| [TC-001885](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L99) | BROP_TS1_TC99 | Device & terminal behaviour: Device checkpoint: Device behaviour - CA Public Key File Block - ATL105 |
| [TC-001897](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L111) | BROP_TS1_TC111 | Device & terminal behaviour: Device checkpoint: Device behaviour - Terminal Display /Printer Message - ATL105 |
| [TC-001900](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L114) | BROP_TS1_TC114 | Device & terminal behaviour: Device checkpoint: Device behaviour - Terminal Display Communications Message - ATL105 [about 'Terminal Display Communications Message is conditional, displaying COMM_TEST_PASSED'] |

</details>

<a id="p6"></a>

### 6. The quote cited for p.161 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 6 · **Priority:** Low · **Defect id:** Q-02 / QUOTE_PAGE_DRIFT · technical details: [Terminal_Host_Operations_Defect_Sheet.md - Defect 8](Terminal_Host_Operations_Defect_Sheet.md#d8)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-001787** (BROP_TS1_TC1) - Device & terminal behaviour: Store and Forward blocking window → no off-line approval inside the window ([test case line 1](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L1)) |
| **Test data** | no test data file (the test case has no request) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 1](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L1)) → `spec_basis[5]` |
| **Actual** | `spec_basis[5]` = p.161: "The following credit cards are supported for EMV processing: ... MasterCard" |
| **Expected** | Cite p.160 instead of p.161. |
| **What is the issue** | The test case quotes "The following credit cards are supported for EMV processing: ... MasterCard" for p.161. Found on a neighbouring page, not the cited one (p.160). |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 5 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001788](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L2) | BROP_TS1_TC2 | Device & terminal behaviour: Return/Refund disabled → not offered at the device |
| [TC-001789](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L3) | BROP_TS1_TC3 | Device & terminal behaviour: Void/Reversal disabled → not offered at the device |
| [TC-001790](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L4) | BROP_TS1_TC4 | Device & terminal behaviour: Preauthorization disabled → not offered at the device |
| [TC-001794](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L8) | BROP_TS1_TC5 | Device & terminal behaviour: Before the first successful Table Load every transaction except downline loads is refused at the device |
| [TC-001799](../../run_set_24_11_mastercard/terminal_and_host_operations/test_cases/test_cases.jsonl#L13) | BROP_TS1_TC6 | Device & terminal behaviour: Local totals grouped by Card Label; Authorization only and stored value buckets kept out of the grand total |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `run_set_24_11_mastercard:terminal_and_host_operations:20261125-183353-e77f1d` (validated 2026-11-25T18:34, status `finalized`).
- Only defects are listed. Not listed here: 1 point to confirm with BUYPASS / SME (12 test cases), 4 kinds of value awaited from the client or at run time (12 test cases), 1 finding the AI review checked and rejected (1 test case), 32 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Terminal_Host_Operations_Defect_Sheet.md](Terminal_Host_Operations_Defect_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key run_set_24_11_mastercard:terminal_and_host_operations:20261125-183353-e77f1d`
