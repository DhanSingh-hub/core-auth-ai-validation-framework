# Interlink Debit run 65BR-27-11 - defects explained simply

This is the easy-read version of [Interlink_Debit_Defect_Demo_Sheet.md](Interlink_Debit_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `interlink_debit`, main part, 413 test cases · run key `interlink_debit:main:20261130-171120-5c73b8` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**6 defects** in 191 test cases of the 413 test cases of this part · priority High 3 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Totals Request does not match the transactions of the flow](#p1) | High | TC-033471 | 18 | confirmed |
| 2 | [A Time-out Reversal is sent for a debit Completion (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p2) | High | TC-033464 | 6 | confirmed |
| 3 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p3) | High | TC-033518 | 5 | not reviewed - the same finding was rejected on TC-033472 |
| 4 | [Expected Response Code not stated for a step, or several codes accepted](#p4) | Medium | TC-033334 | 145 | not reviewed - the same finding was sent to BUYPASS / SME on TC-033464 |
| 5 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p5) | Low | TC-033442 | 32 | not reviewed |
| 6 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p6) | Low | TC-033803 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 18 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Interlink_Debit_Defect_Demo_Sheet.md - Defect 2](Interlink_Debit_Defect_Demo_Sheet.md#d2)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-033471** (BR54_TS7_TC34) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 132](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L132)) |
| **Test data** | step 1: [TD-TC-033471.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step1.auth-only.json) · step 2: [TD-TC-033471.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step2.completion.json) · **step 3: [TD-TC-033471.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-033471.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033471.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-033471.step3.totals.json`):

```jsonc
// line 5 - actual
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232)
- **CODE-RULE-052** (compendium p.292) [AI review]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)
- **SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)

<details><summary>The other 17 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033472](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L133) | BR54_TS7_TC35 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-033517](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L177) | BR54_TS8_TC32 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033518](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L178) | BR54_TS8_TC33 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-033553](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L208) | BR54_TS9_TC24 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033554](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L209) | BR54_TS9_TC25 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-033588](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L236) | BR54_TS10_TC24 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033589](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L237) | BR54_TS10_TC25 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-033623](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L264) | BR54_TS11_TC24 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033624](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L265) | BR54_TS11_TC25 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-033658](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L292) | BR54_TS12_TC24 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033659](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L293) | BR54_TS12_TC25 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-033672](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L303) | BR54_TS13_TC9 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033681](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L311) | BR54_TS14_TC8 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033690](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L319) | BR54_TS15_TC6 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033698](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L326) | BR54_TS16_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033706](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L333) | BR54_TS17_TC6 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033714](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L340) | BR54_TS18_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p2"></a>

### 2. A Time-out Reversal is sent for a debit Completion (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 6 · **Priority:** High · **Defect id:** D-11 / DEBIT_COMPLETION_TOR · technical details: [Interlink_Debit_Defect_Demo_Sheet.md - Defect 5](Interlink_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-033464** (BR54_TS7_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L125)) |
| **Test data** | step 1: [TD-TC-033464.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step1.auth-only.json) · step 2: [TD-TC-033464.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step2.completion.json) · **step 3: [TD-TC-033464.step3.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json)** |
| **Where is the issue** | step 3, [TD-TC-033464.step3.timeout-reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033464.step3.timeout-reversal.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `Z (Time-out Reversal)` |
| **Expected** | Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be handled. |
| **What is the issue** | Step 3 reverses the debit Completion of step 2 with a Time-out Reversal, but ATL105 does not support a Time-out Reversal for a debit Completion transaction. |
| **AI review** | **CONFIRMED** (high): Worklist main C4: Opened TD-TC-033464.step1.auth-only.json, TD-TC-033464.step2.completion.json, TD-TC-033464.step3.timeout-reversal.json and their sidecars: an Authorization Only, its debit Completion and then a Time-out Reversal of that Completion. The debit section of ATL105 states that this is not supported. |

**The test data lines - actual, then expected** (`TD-TC-033464.step3.timeout-reversal.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: Remove the Time-out Reversal of the debit Completion (or replace the test case); ask BUYPASS how an unanswered debit Completion is to be han
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.95** (printed 10-18), Section 10.2.2 Supported Transaction Types: "Note: Time-out Reversal for debit Completion transaction is not supported." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.95** [AI review]: "Time-out Reversal for debit Completion transaction is not supported." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=95)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

<details><summary>The other 5 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033510](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L170) | BR54_TS8_TC25 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033548](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L203) | BR54_TS9_TC19 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033583](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L231) | BR54_TS10_TC19 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033618](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L259) | BR54_TS11_TC19 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033653](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L287) | BR54_TS12_TC19 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |

</details>

<a id="p3"></a>

### 3. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Interlink_Debit_Defect_Demo_Sheet.md - Defect 5](Interlink_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-033518** (BR54_TS8_TC33) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved ([test case line 178](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L178)) |
| **Test data** | step 1: [TD-TC-033518.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033518.step1.auth-only.json) · **step 2: [TD-TC-033518.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033518.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-033518.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033518.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `AO  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket. |
| **What is the issue** | 'AO  ' is not the DB bucket of a Interlink Debit card. |

**The test data lines - actual, then expected** (`TD-TC-033518.step2.totals.json`):

```jsonc
// line 20 - actual
"CardLabel": "AO  ",
// expected
"CardLabel": "AO  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; DB = Debit bucket.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

**Note:** the AI review checked this same validator finding on TC-033472 and rejected it (high confidence): Additional review of easy-read card P5 (FIELD_105_13, not in the worklist): opened TD-TC-033472.step1.auth-only.json, TD-TC-033472.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033554](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L209) | BR54_TS9_TC25 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-033589](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L237) | BR54_TS10_TC25 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-033624](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L265) | BR54_TS11_TC25 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-033659](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L293) | BR54_TS12_TC25 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p4"></a>

### 4. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 145 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Interlink_Debit_Defect_Demo_Sheet.md - Defect 12](Interlink_Debit_Defect_Demo_Sheet.md#d12)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-033334** (BR54_TS1_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved ([test case line 1](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L1)) |
| **Test data** | step 1: [TD-TC-033334.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033334.step1.purchase.json) · step 2: [TD-TC-033334.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033334.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L1)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-033464 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-033464.step1.auth-only.json, TD-TC-033464.step2.completion.json, TD-TC-033464.step3.timeout-reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 144 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033342](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L9) | BR54_TS1_TC11 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved |
| [TC-033343](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L10) | BR54_TS1_TC12 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-033344](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L11) | BR54_TS1_TC13 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033346](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L13) | BR54_TS1_TC15 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-033347](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L14) | BR54_TS1_TC16 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-033348](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L15) | BR54_TS1_TC17 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-033349](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L16) | BR54_TS1_TC18 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-033360](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L26) | BR54_TS2_TC9 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved |
| [TC-033361](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L27) | BR54_TS2_TC10 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-033362](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L28) | BR54_TS2_TC11 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033364](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L30) | BR54_TS2_TC13 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-033365](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L31) | BR54_TS2_TC14 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-033366](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L32) | BR54_TS2_TC15 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-033367](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L33) | BR54_TS2_TC16 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-033378](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L43) | BR54_TS3_TC8 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-033379](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L44) | BR54_TS3_TC9 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-033380](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L45) | BR54_TS3_TC10 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033382](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L47) | BR54_TS3_TC12 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-033383](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L48) | BR54_TS3_TC13 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-033384](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L49) | BR54_TS3_TC14 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-033385](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L50) | BR54_TS3_TC15 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-033395](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L59) | BR54_TS4_TC8 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-033396](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L60) | BR54_TS4_TC9 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-033397](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L61) | BR54_TS4_TC10 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033399](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L63) | BR54_TS4_TC12 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-033400](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L64) | BR54_TS4_TC13 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-033401](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L65) | BR54_TS4_TC14 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-033402](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L66) | BR54_TS4_TC15 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-033412](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L75) | BR54_TS5_TC8 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-033413](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L76) | BR54_TS5_TC9 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-033414](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L77) | BR54_TS5_TC10 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033416](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L79) | BR54_TS5_TC12 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-033417](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L80) | BR54_TS5_TC13 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-033418](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L81) | BR54_TS5_TC14 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-033419](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L82) | BR54_TS5_TC15 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-033429](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L91) | BR54_TS6_TC8 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-033430](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L92) | BR54_TS6_TC9 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-033431](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L93) | BR54_TS6_TC10 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033433](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L95) | BR54_TS6_TC12 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-033434](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L96) | BR54_TS6_TC13 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-033435](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L97) | BR54_TS6_TC14 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-033436](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L98) | BR54_TS6_TC15 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-033439](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L100) | BR54_TS7_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (Cancellation with Universal Unique Identifier) → approved |
| [TC-033461](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L122) | BR54_TS7_TC24 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved |
| [TC-033463](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L124) | BR54_TS7_TC26 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033469](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L130) | BR54_TS7_TC32 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033470](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L131) | BR54_TS7_TC33 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-033485](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L145) | BR54_TS7_TC47 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Account Verification with cof = initial (support to confirm) → approved |
| [TC-033507](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L167) | BR54_TS8_TC22 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved |
| [TC-033509](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L169) | BR54_TS8_TC24 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033510](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L170) | BR54_TS8_TC25 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033515](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L175) | BR54_TS8_TC30 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033516](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L176) | BR54_TS8_TC31 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-033545](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L200) | BR54_TS9_TC16 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved |
| [TC-033547](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L202) | BR54_TS9_TC18 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033548](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L203) | BR54_TS9_TC19 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033551](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L206) | BR54_TS9_TC22 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033552](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L207) | BR54_TS9_TC23 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-033580](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L228) | BR54_TS10_TC16 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved |
| [TC-033582](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L230) | BR54_TS10_TC18 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033583](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L231) | BR54_TS10_TC19 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033586](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L234) | BR54_TS10_TC22 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033587](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L235) | BR54_TS10_TC23 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-033615](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L256) | BR54_TS11_TC16 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-033617](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L258) | BR54_TS11_TC18 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033618](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L259) | BR54_TS11_TC19 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033621](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L262) | BR54_TS11_TC22 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033622](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L263) | BR54_TS11_TC23 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-033650](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L284) | BR54_TS12_TC16 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved |
| [TC-033652](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L286) | BR54_TS12_TC18 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033653](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L287) | BR54_TS12_TC19 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-033656](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L290) | BR54_TS12_TC22 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033657](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L291) | BR54_TS12_TC23 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-033666](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L297) | BR54_TS13_TC3 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-033667](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L298) | BR54_TS13_TC4 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved |
| [TC-033668](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L299) | BR54_TS13_TC5 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-033669](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L300) | BR54_TS13_TC6 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-033670](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L301) | BR54_TS13_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-033671](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L302) | BR54_TS13_TC8 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033672](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L303) | BR54_TS13_TC9 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033673](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L304) | BR54_TS13_TC10 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033674](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L305) | BR54_TS13_TC11 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-033676](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L306) | BR54_TS14_TC3 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved |
| [TC-033677](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L307) | BR54_TS14_TC4 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-033678](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L308) | BR54_TS14_TC5 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-033679](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L309) | BR54_TS14_TC6 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-033680](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L310) | BR54_TS14_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033681](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L311) | BR54_TS14_TC8 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033682](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L312) | BR54_TS14_TC9 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033683](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L313) | BR54_TS14_TC10 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-033685](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L314) | BR54_TS15_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-033686](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L315) | BR54_TS15_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-033687](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L316) | BR54_TS15_TC3 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-033688](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L317) | BR54_TS15_TC4 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-033689](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L318) | BR54_TS15_TC5 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033690](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L319) | BR54_TS15_TC6 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033691](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L320) | BR54_TS15_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033693](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L321) | BR54_TS16_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-033694](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L322) | BR54_TS16_TC3 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-033695](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L323) | BR54_TS16_TC4 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-033696](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L324) | BR54_TS16_TC5 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-033697](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L325) | BR54_TS16_TC6 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033698](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L326) | BR54_TS16_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033699](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L327) | BR54_TS16_TC8 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033701](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L328) | BR54_TS17_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-033702](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L329) | BR54_TS17_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-033703](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L330) | BR54_TS17_TC3 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-033704](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L331) | BR54_TS17_TC4 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-033705](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L332) | BR54_TS17_TC5 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033706](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L333) | BR54_TS17_TC6 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033707](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L334) | BR54_TS17_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033709](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L335) | BR54_TS18_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-033710](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L336) | BR54_TS18_TC3 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-033711](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L337) | BR54_TS18_TC4 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-033712](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L338) | BR54_TS18_TC5 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-033713](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L339) | BR54_TS18_TC6 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033714](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L340) | BR54_TS18_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033715](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L341) | BR54_TS18_TC8 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-033717](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L342) | BR54_TS19_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved |
| [TC-033718](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L343) | BR54_TS19_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-033719](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L344) | BR54_TS19_TC3 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved |
| [TC-033721](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L345) | BR54_TS20_TC3 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved |
| [TC-033722](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L346) | BR54_TS20_TC4 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-033723](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L347) | BR54_TS20_TC5 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved |
| [TC-033725](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L348) | BR54_TS21_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved |
| [TC-033726](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L349) | BR54_TS21_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-033728](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L350) | BR54_TS22_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved |
| [TC-033729](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L351) | BR54_TS22_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-033731](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L352) | BR54_TS23_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved |
| [TC-033732](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L353) | BR54_TS23_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-033734](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L354) | BR54_TS24_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved |
| [TC-033735](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L355) | BR54_TS24_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-033750](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L369) | BR54_TS109_TC2 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033752](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L371) | BR54_TS110_TC3 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033754](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L373) | BR54_TS111_TC2 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033756](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L375) | BR54_TS112_TC2 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033758](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L377) | BR54_TS113_TC2 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033760](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L379) | BR54_TS114_TC2 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033775](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L388) | BR54_TS121_TC1 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS EMV Contact Chip Merchandise Return → approved |
| [TC-033776](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L389) | BR54_TS122_TC1 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return → approved |
| [TC-033777](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L390) | BR54_TS123_TC1 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-033778](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L391) | BR54_TS124_TC1 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-033779](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L392) | BR54_TS125_TC1 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-033780](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L393) | BR54_TS126_TC1 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p5"></a>

### 5. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 32 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Interlink_Debit_Defect_Demo_Sheet.md - Defect 14](Interlink_Debit_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-033442** (BR54_TS7_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved ([test case line 103](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L103)) |
| **Test data** | step 1: [TD-TC-033442.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033442.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 103](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L103)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 31 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033449](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L110) | BR54_TS7_TC12 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Final Amount Indicator → approved |
| [TC-033450](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L111) | BR54_TS7_TC13 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Country Subdivision → approved |
| [TC-033460](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L121) | BR54_TS7_TC23 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved |
| [TC-033487](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L147) | BR54_TS8_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Point-of-Service Entry Mode Information → approved |
| [TC-033494](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L154) | BR54_TS8_TC9 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Final Amount Indicator → approved |
| [TC-033495](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L155) | BR54_TS8_TC10 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Country Subdivision → approved |
| [TC-033505](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L165) | BR54_TS8_TC20 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved |
| [TC-033526](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L185) | BR54_TS9_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved |
| [TC-033534](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L191) | BR54_TS9_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-033544](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L199) | BR54_TS9_TC15 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-033561](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L213) | BR54_TS10_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved |
| [TC-033569](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L219) | BR54_TS10_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-033579](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L227) | BR54_TS10_TC15 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-033596](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L241) | BR54_TS11_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved |
| [TC-033604](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L247) | BR54_TS11_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only with Country Subdivision → approved |
| [TC-033614](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L255) | BR54_TS11_TC15 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved |
| [TC-033631](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L269) | BR54_TS12_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved |
| [TC-033639](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L275) | BR54_TS12_TC7 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Country Subdivision → approved |
| [TC-033649](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L283) | BR54_TS12_TC15 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved |
| [TC-033787](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L400) | BR54_TS20_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-033789](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L401) | BR54_TS20_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |
| [TC-033790](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L402) | BR54_TS1_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Partial Approval Indicator value not in its documented valid values → declined |
| [TC-033791](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L403) | BR54_TS16_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Required field Partial Approval Indicator omitted → declined |
| [TC-033792](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L404) | BR54_TS14_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-033794](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L406) | BR54_TS13_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return Cash Amount one byte over its documented maximum length (8) → declined |
| [TC-033795](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L407) | BR54_TS18_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Terminal Identifier omitted → declined |
| [TC-033796](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L408) | BR54_TS14_TC2 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-033797](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L409) | BR54_TS7_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-033798](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L410) | BR54_TS13_TC1 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-033801](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L411) | BR54_TS116_TC1 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-033802](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L412) | BR54_TS110_TC1 | BUYPASS ATL105 Interlink Debit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |

</details>

<a id="p6"></a>

### 6. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [Interlink_Debit_Defect_Demo_Sheet.md - Defect 14](Interlink_Debit_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-033803** (BR54_TS1_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 413](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L413)) |
| **Test data** | step 1: [TD-TC-033803.json](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_data/TD-TC-033803.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 413](../../../../../../../Downloads/65_BR_dump_27_11/interlink_debit/test_cases/test_cases.jsonl#L413)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `interlink_debit:main:20261130-171120-5c73b8` (validated 2026-11-30T17:11, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (64 test cases), 6 kinds of value awaited from the client or at run time (412 test cases), 3 findings the AI review checked and rejected (3 test cases), 338 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Interlink_Debit_Defect_Demo_Sheet.md](Interlink_Debit_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key interlink_debit:main:20261130-171120-5c73b8`
