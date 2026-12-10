# Accel Debit run 65BR-27-11 - defects explained simply

This is the easy-read version of [Accel_Debit_Defect_Demo_Sheet.md](Accel_Debit_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `accel_debit`, main part, 446 test cases · run key `accel_debit:main:20261130-171114-58f1ce` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**11 defects** in 443 test cases of the 446 test cases of this part · priority High 8 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-019960 | 4 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-019743 | 18 | confirmed |
| 3 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p3) | High | TC-019485 | 126 | not reviewed - the same finding was rejected on TC-019484 |
| 4 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-019670 | 13 | not reviewed - the same finding was rejected on TC-019669 |
| 5 | [The card data is empty (Account Number and Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-019962 | 2 | not reviewed |
| 6 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-019469 | 317 | not reviewed - the same finding was rejected on TC-019468 |
| 7 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-019543 | 36 | not reviewed - the same finding was rejected on TC-019499 |
| 8 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-019657 | 21 | not reviewed - the same finding was rejected on TC-019655 |
| 9 | [Expected Response Code not stated for a step, or several codes accepted](#p9) | Medium | TC-019491 | 152 | not reviewed - the same finding was sent to BUYPASS / SME on TC-019468 |
| 10 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-019470 | 36 | not reviewed |
| 11 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p11) | Low | TC-019974 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 4 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 1](Accel_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-019960** (BR19_TS6_TC1) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined ([test case line 432](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432)) |
| **Test data** | **step 1: [TD-TC-019960.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json)** |
| **Where is the issue** | step 1, [TD-TC-019960.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019960.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-019960.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number omitted') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-019960.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
// line 27 - actual
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-09: Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.; D-09: Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-t
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)
- **VARINFO-RULE-044** (compendium p.258) [AI review]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)
- **VARINFO-RULE-044** (compendium p.258): "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars pI-19" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)
- **Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)

<details><summary>The other 3 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019962](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434) | BR19_TS6_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined |
| [TC-019964](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L436) | BR19_TS6_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Partial Approval Indicator omitted → declined |
| [TC-019968](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L440) | BR19_TS6_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Terminal Identifier omitted → declined |

</details>

<a id="p2"></a>

### 2. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 18 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 2](Accel_Debit_Defect_Demo_Sheet.md#d2)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-019743** (BR19_TS8_TC19) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 239](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239)) |
| **Test data** | step 1: [TD-TC-019743.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step1.auth-only.json) · step 2: [TD-TC-019743.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step2.completion.json) · **step 3: [TD-TC-019743.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-019743.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-019743.step3.totals.json`):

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
| [TC-019744](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L240) | BR19_TS8_TC20 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019764](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259) | BR19_TS9_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019765](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L260) | BR19_TS9_TC17 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019782](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L276) | BR19_TS10_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019783](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L277) | BR19_TS10_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019799](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L292) | BR19_TS11_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019800](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L293) | BR19_TS11_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019816](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L308) | BR19_TS12_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019817](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L309) | BR19_TS12_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019833](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L324) | BR19_TS13_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019834](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L325) | BR19_TS13_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019843](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L333) | BR19_TS14_TC8 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019853](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L342) | BR19_TS15_TC8 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019862](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L350) | BR19_TS16_TC6 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019870](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L357) | BR19_TS17_TC6 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019878](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L364) | BR19_TS18_TC6 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019886](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L371) | BR19_TS19_TC6 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 126 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 1](Accel_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-019485** (BR19_TS1_TC20) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 18](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L18)) |
| **Test data** | **step 1: [TD-TC-019485.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019485.step1.purchase.json)** · **step 2: [TD-TC-019485.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019485.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-019485.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019485.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0011` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| **What is the issue** | '0011' has Card Type '011', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-019485.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-019484 and rejected it (high confidence): Worklist main C1: Opened TD-TC-019484.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Accel Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 125 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019486](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L19) | BR19_TS1_TC21 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-019487](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L20) | BR19_TS1_TC22 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019488](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L21) | BR19_TS1_TC23 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019493](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L26) | BR19_TS1_TC28 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019494](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L27) | BR19_TS1_TC29 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019510](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L42) | BR19_TS1_TC44 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-019527](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L59) | BR19_TS2_TC17 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019528](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L60) | BR19_TS2_TC18 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019529](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L61) | BR19_TS2_TC19 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-019530](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L62) | BR19_TS2_TC20 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019531](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L63) | BR19_TS2_TC21 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019537](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L69) | BR19_TS2_TC27 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019538](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L70) | BR19_TS2_TC28 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019564](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L91) | BR19_TS3_TC11 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019565](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L92) | BR19_TS3_TC12 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019566](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L93) | BR19_TS3_TC13 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-019567](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L94) | BR19_TS3_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019568](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L95) | BR19_TS3_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019573](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L100) | BR19_TS3_TC20 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019574](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L101) | BR19_TS3_TC21 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019599](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L119) | BR19_TS4_TC11 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019600](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L120) | BR19_TS4_TC12 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019601](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L121) | BR19_TS4_TC13 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-019602](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L122) | BR19_TS4_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019603](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L123) | BR19_TS4_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019608](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L128) | BR19_TS4_TC20 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019609](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L129) | BR19_TS4_TC21 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019634](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L147) | BR19_TS5_TC11 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019635](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L148) | BR19_TS5_TC12 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019636](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L149) | BR19_TS5_TC13 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-019637](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L150) | BR19_TS5_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019638](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L151) | BR19_TS5_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019643](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L156) | BR19_TS5_TC20 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019644](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L157) | BR19_TS5_TC21 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019669](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L175) | BR19_TS6_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019670](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L176) | BR19_TS6_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019671](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L177) | BR19_TS6_TC17 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-019672](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L178) | BR19_TS6_TC18 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019673](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L179) | BR19_TS6_TC19 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019678](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L184) | BR19_TS6_TC24 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019679](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L185) | BR19_TS6_TC25 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019705](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L204) | BR19_TS7_TC11 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019706](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L205) | BR19_TS7_TC12 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019707](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L206) | BR19_TS7_TC13 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-019708](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L207) | BR19_TS7_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019709](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L208) | BR19_TS7_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019714](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L213) | BR19_TS7_TC20 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019715](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L214) | BR19_TS7_TC21 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019729](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L225) | BR19_TS8_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019730](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L226) | BR19_TS8_TC6 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019731](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L227) | BR19_TS8_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019732](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L228) | BR19_TS8_TC8 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019741](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L237) | BR19_TS8_TC17 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019746](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L242) | BR19_TS8_TC22 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019748](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L243) | BR19_TS8_TC23 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-019750](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L245) | BR19_TS9_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019751](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L246) | BR19_TS9_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019752](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L247) | BR19_TS9_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019753](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L248) | BR19_TS9_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019762](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L257) | BR19_TS9_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019767](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L262) | BR19_TS9_TC19 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019770](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L264) | BR19_TS10_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019771](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L265) | BR19_TS10_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019772](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L266) | BR19_TS10_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019773](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L267) | BR19_TS10_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019780](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L274) | BR19_TS10_TC12 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019784](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L278) | BR19_TS10_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019787](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L280) | BR19_TS11_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019788](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L281) | BR19_TS11_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019789](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L282) | BR19_TS11_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019790](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L283) | BR19_TS11_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019797](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L290) | BR19_TS11_TC12 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019801](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L294) | BR19_TS11_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019804](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L296) | BR19_TS12_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019805](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L297) | BR19_TS12_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019806](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L298) | BR19_TS12_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019807](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L299) | BR19_TS12_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019814](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L306) | BR19_TS12_TC12 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019818](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L310) | BR19_TS12_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019821](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L312) | BR19_TS13_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019822](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L313) | BR19_TS13_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019823](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L314) | BR19_TS13_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019824](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L315) | BR19_TS13_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019831](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L322) | BR19_TS13_TC12 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019835](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L326) | BR19_TS13_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019839](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L329) | BR19_TS14_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-019840](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L330) | BR19_TS14_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019842](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L332) | BR19_TS14_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019847](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L336) | BR19_TS14_TC11 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-019849](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L338) | BR19_TS15_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-019850](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L339) | BR19_TS15_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019852](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L341) | BR19_TS15_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019858](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L346) | BR19_TS16_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-019859](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L347) | BR19_TS16_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019861](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L349) | BR19_TS16_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019866](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L353) | BR19_TS17_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-019867](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L354) | BR19_TS17_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019869](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L356) | BR19_TS17_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019874](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L360) | BR19_TS18_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-019875](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L361) | BR19_TS18_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019877](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L363) | BR19_TS18_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019882](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L367) | BR19_TS19_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-019883](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L368) | BR19_TS19_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019885](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L370) | BR19_TS19_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019893](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L376) | BR19_TS20_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-019923](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L401) | BR19_TS110_TC2 | BUYPASS ATL105 Accel Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019926](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L404) | BR19_TS111_TC3 | BUYPASS ATL105 Accel Debit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019929](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L407) | BR19_TS112_TC2 | BUYPASS ATL105 Accel Debit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019931](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L409) | BR19_TS113_TC2 | BUYPASS ATL105 Accel Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019933](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L411) | BR19_TS114_TC2 | BUYPASS ATL105 Accel Debit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019935](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L413) | BR19_TS115_TC2 | BUYPASS ATL105 Accel Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019960](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432) | BR19_TS6_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined |
| [TC-019961](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L433) | BR19_TS21_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-019962](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434) | BR19_TS6_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined |
| [TC-019963](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L435) | BR19_TS21_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |
| [TC-019964](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L436) | BR19_TS6_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Partial Approval Indicator omitted → declined |
| [TC-019965](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L437) | BR19_TS1_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Partial Approval Indicator value not in its documented valid values → declined |
| [TC-019966](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L438) | BR19_TS15_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-019968](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L440) | BR19_TS6_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Terminal Identifier omitted → declined |
| [TC-019969](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L441) | BR19_TS15_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-019970](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L442) | BR19_TS14_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-019971](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L443) | BR19_TS8_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-019972](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L444) | BR19_TS111_TC1 | BUYPASS ATL105 Accel Debit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-019973](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L445) | BR19_TS117_TC1 | BUYPASS ATL105 Accel Debit SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-019974](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L446) | BR19_TS1_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p4"></a>

### 4. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 13 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 1](Accel_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-019670** (BR19_TS6_TC16) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 176](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L176)) |
| **Test data** | **step 1: [TD-TC-019670.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019670.step1.purchase.json)** · **step 2: [TD-TC-019670.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019670.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-019670.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019670.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-019670.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
// line 27 - actual
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-09: Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568)
- **ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583)
- **ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)

**Note:** the AI review checked this same validator finding on TC-019669 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-019669.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Accel Debit test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 12 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019671](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L177) | BR19_TS6_TC17 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-019672](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L178) | BR19_TS6_TC18 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-019673](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L179) | BR19_TS6_TC19 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019678](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L184) | BR19_TS6_TC24 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019679](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L185) | BR19_TS6_TC25 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019748](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L243) | BR19_TS8_TC23 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-019847](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L336) | BR19_TS14_TC11 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-019893](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L376) | BR19_TS20_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-019960](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432) | BR19_TS6_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined |
| [TC-019962](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434) | BR19_TS6_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined |
| [TC-019964](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L436) | BR19_TS6_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Partial Approval Indicator omitted → declined |
| [TC-019968](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L440) | BR19_TS6_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Terminal Identifier omitted → declined |

</details>

<a id="p5"></a>

### 5. The card data is empty (Account Number and Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / CARD_DATA_MISSING · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 1](Accel_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-019962** (BR19_TS6_TC2) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined ([test case line 434](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434)) |
| **Test data** | **step 1: [TD-TC-019962.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json)** |
| **Where is the issue** | step 1, [TD-TC-019962.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019962.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber, CardDiscretionaryBlockData` - this is Element 2 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| **What is the issue** | This purchase must carry the Account Number and the expiry as MMYY, but Account Number and Card Discretionary Block Data are empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. |

**The test data lines - actual, then expected** (`TD-TC-019962.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
// line 27 - actual
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-09: Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.; D-09: Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-t
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)
- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 12 Card Discretionary Block Data (Chapter 13): "For a card whose number has been manually entered, the expiration date is in MMYY format" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 12 Card Discretionary Block Data (Chapter 13): "Note: For all authorizations, merchants must send a value even for expired cards." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356)
- **Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=56)

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019963](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L435) | BR19_TS21_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |

</details>

<a id="p6"></a>

### 6. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 317 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 5](Accel_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-019469** (BR19_TS1_TC4) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-019469.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019469.json)** |
| **Where is the issue** | step 1, [TD-TC-019469.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019469.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0011` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| **What is the issue** | '0011' has Card Type '011', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-019469.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-019468 and rejected it (high confidence): Worklist main C4: Opened TD-TC-019468.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Accel Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 316 test cases with the same defect (ids only - click to open)</summary>

TC-019470 (BR19_TS1_TC5), TC-019471 (BR19_TS1_TC6), TC-019472 (BR19_TS1_TC7), TC-019473 (BR19_TS1_TC8), TC-019474 (BR19_TS1_TC9), TC-019475 (BR19_TS1_TC10), TC-019476 (BR19_TS1_TC11), TC-019477 (BR19_TS1_TC12), TC-019478 (BR19_TS1_TC13), TC-019479 (BR19_TS1_TC14), TC-019480 (BR19_TS1_TC15), TC-019481 (BR19_TS1_TC16), TC-019482 (BR19_TS1_TC17), TC-019483 (BR19_TS1_TC18), TC-019489 (BR19_TS1_TC24), TC-019490 (BR19_TS1_TC25), TC-019491 (BR19_TS1_TC26), TC-019492 (BR19_TS1_TC27), TC-019495 (BR19_TS1_TC30), TC-019496 (BR19_TS1_TC31), TC-019497 (BR19_TS1_TC32), TC-019498 (BR19_TS1_TC33), TC-019499 (BR19_TS1_TC34), TC-019500 (BR19_TS1_TC35), TC-019501 (BR19_TS1_TC36), TC-019502 (BR19_TS1_TC37), TC-019503 (BR19_TS1_TC38), TC-019504 (BR19_TS1_TC39), TC-019505 (BR19_TS1_TC40), TC-019507 (BR19_TS1_TC41), TC-019508 (BR19_TS1_TC42), TC-019509 (BR19_TS1_TC43), TC-019511 (BR19_TS1_TC45), TC-019512 (BR19_TS2_TC2), TC-019513 (BR19_TS2_TC3), TC-019514 (BR19_TS2_TC4), TC-019515 (BR19_TS2_TC5), TC-019516 (BR19_TS2_TC6), TC-019517 (BR19_TS2_TC7), TC-019518 (BR19_TS2_TC8), TC-019519 (BR19_TS2_TC9), TC-019520 (BR19_TS2_TC10), TC-019521 (BR19_TS2_TC11), TC-019522 (BR19_TS2_TC12), TC-019523 (BR19_TS2_TC13), TC-019524 (BR19_TS2_TC14), TC-019525 (BR19_TS2_TC15), TC-019526 (BR19_TS2_TC16), TC-019532 (BR19_TS2_TC22), TC-019533 (BR19_TS2_TC23), TC-019534 (BR19_TS2_TC24), TC-019535 (BR19_TS2_TC25), TC-019536 (BR19_TS2_TC26), TC-019539 (BR19_TS2_TC29), TC-019540 (BR19_TS2_TC30), TC-019541 (BR19_TS2_TC31), TC-019542 (BR19_TS2_TC32), TC-019543 (BR19_TS2_TC33), TC-019544 (BR19_TS2_TC34), TC-019545 (BR19_TS2_TC35), TC-019546 (BR19_TS2_TC36), TC-019547 (BR19_TS2_TC37), TC-019549 (BR19_TS2_TC38), TC-019550 (BR19_TS3_TC1), TC-019552 (BR19_TS3_TC2), TC-019553 (BR19_TS3_TC3), TC-019554 (BR19_TS3_TC4), TC-019555 (BR19_TS3_TC5), TC-019556 (BR19_TS3_TC6), TC-019558 (BR19_TS3_TC7), TC-019559 (BR19_TS3_TC8), TC-019560 (BR19_TS3_TC9), TC-019561 (BR19_TS3_TC10), TC-019569 (BR19_TS3_TC16), TC-019570 (BR19_TS3_TC17), TC-019571 (BR19_TS3_TC18), TC-019572 (BR19_TS3_TC19), TC-019575 (BR19_TS3_TC22), TC-019576 (BR19_TS3_TC23), TC-019577 (BR19_TS3_TC24), TC-019578 (BR19_TS3_TC25), TC-019579 (BR19_TS3_TC26), TC-019581 (BR19_TS3_TC27), TC-019582 (BR19_TS3_TC28), TC-019585 (BR19_TS4_TC1), TC-019587 (BR19_TS4_TC2), TC-019588 (BR19_TS4_TC3), TC-019589 (BR19_TS4_TC4), TC-019590 (BR19_TS4_TC5), TC-019591 (BR19_TS4_TC6), TC-019593 (BR19_TS4_TC7), TC-019594 (BR19_TS4_TC8), TC-019595 (BR19_TS4_TC9), TC-019596 (BR19_TS4_TC10), TC-019604 (BR19_TS4_TC16), TC-019605 (BR19_TS4_TC17), TC-019606 (BR19_TS4_TC18), TC-019607 (BR19_TS4_TC19), TC-019610 (BR19_TS4_TC22), TC-019611 (BR19_TS4_TC23), TC-019612 (BR19_TS4_TC24), TC-019613 (BR19_TS4_TC25), TC-019614 (BR19_TS4_TC26), TC-019616 (BR19_TS4_TC27), TC-019617 (BR19_TS4_TC28), TC-019620 (BR19_TS5_TC1), TC-019622 (BR19_TS5_TC2), TC-019623 (BR19_TS5_TC3), TC-019624 (BR19_TS5_TC4), TC-019625 (BR19_TS5_TC5), TC-019626 (BR19_TS5_TC6), TC-019628 (BR19_TS5_TC7), TC-019629 (BR19_TS5_TC8), TC-019630 (BR19_TS5_TC9), TC-019631 (BR19_TS5_TC10), TC-019639 (BR19_TS5_TC16), TC-019640 (BR19_TS5_TC17), TC-019641 (BR19_TS5_TC18), TC-019642 (BR19_TS5_TC19), TC-019645 (BR19_TS5_TC22), TC-019646 (BR19_TS5_TC23), TC-019647 (BR19_TS5_TC24), TC-019648 (BR19_TS5_TC25), TC-019649 (BR19_TS5_TC26), TC-019651 (BR19_TS5_TC27), TC-019652 (BR19_TS5_TC28), TC-019655 (BR19_TS6_TC5), TC-019657 (BR19_TS6_TC6), TC-019658 (BR19_TS6_TC7), TC-019659 (BR19_TS6_TC8), TC-019660 (BR19_TS6_TC9), TC-019661 (BR19_TS6_TC10), TC-019663 (BR19_TS6_TC11), TC-019664 (BR19_TS6_TC12), TC-019665 (BR19_TS6_TC13), TC-019666 (BR19_TS6_TC14), TC-019674 (BR19_TS6_TC20), TC-019675 (BR19_TS6_TC21), TC-019676 (BR19_TS6_TC22), TC-019677 (BR19_TS6_TC23), TC-019680 (BR19_TS6_TC26), TC-019681 (BR19_TS6_TC27), TC-019682 (BR19_TS6_TC28), TC-019683 (BR19_TS6_TC29), TC-019684 (BR19_TS6_TC30), TC-019685 (BR19_TS6_TC31), TC-019686 (BR19_TS6_TC32), TC-019690 (BR19_TS6_TC33), TC-019691 (BR19_TS7_TC1), TC-019693 (BR19_TS7_TC2), TC-019694 (BR19_TS7_TC3), TC-019695 (BR19_TS7_TC4), TC-019696 (BR19_TS7_TC5), TC-019697 (BR19_TS7_TC6), TC-019699 (BR19_TS7_TC7), TC-019700 (BR19_TS7_TC8), TC-019701 (BR19_TS7_TC9), TC-019702 (BR19_TS7_TC10), TC-019710 (BR19_TS7_TC16), TC-019711 (BR19_TS7_TC17), TC-019712 (BR19_TS7_TC18), TC-019713 (BR19_TS7_TC19), TC-019716 (BR19_TS7_TC22), TC-019717 (BR19_TS7_TC23), TC-019718 (BR19_TS7_TC24), TC-019719 (BR19_TS7_TC25), TC-019720 (BR19_TS7_TC26), TC-019722 (BR19_TS7_TC27), TC-019723 (BR19_TS7_TC28), TC-019726 (BR19_TS8_TC2), TC-019727 (BR19_TS8_TC3), TC-019728 (BR19_TS8_TC4), TC-019733 (BR19_TS8_TC9), TC-019734 (BR19_TS8_TC10), TC-019735 (BR19_TS8_TC11), TC-019736 (BR19_TS8_TC12), TC-019737 (BR19_TS8_TC13), TC-019738 (BR19_TS8_TC14), TC-019739 (BR19_TS8_TC15), TC-019740 (BR19_TS8_TC16), TC-019742 (BR19_TS8_TC18), TC-019743 (BR19_TS8_TC19), TC-019744 (BR19_TS8_TC20), TC-019745 (BR19_TS8_TC21), TC-019749 (BR19_TS9_TC1), TC-019754 (BR19_TS9_TC6), TC-019755 (BR19_TS9_TC7), TC-019756 (BR19_TS9_TC8), TC-019757 (BR19_TS9_TC9), TC-019758 (BR19_TS9_TC10), TC-019759 (BR19_TS9_TC11), TC-019760 (BR19_TS9_TC12), TC-019761 (BR19_TS9_TC13), TC-019763 (BR19_TS9_TC15), TC-019764 (BR19_TS9_TC16), TC-019765 (BR19_TS9_TC17), TC-019766 (BR19_TS9_TC18), TC-019769 (BR19_TS10_TC1), TC-019774 (BR19_TS10_TC6), TC-019775 (BR19_TS10_TC7), TC-019776 (BR19_TS10_TC8), TC-019777 (BR19_TS10_TC9), TC-019778 (BR19_TS10_TC10), TC-019779 (BR19_TS10_TC11), TC-019781 (BR19_TS10_TC13), TC-019782 (BR19_TS10_TC14), TC-019783 (BR19_TS10_TC15), TC-019786 (BR19_TS11_TC1), TC-019791 (BR19_TS11_TC6), TC-019792 (BR19_TS11_TC7), TC-019793 (BR19_TS11_TC8), TC-019794 (BR19_TS11_TC9), TC-019795 (BR19_TS11_TC10), TC-019796 (BR19_TS11_TC11), TC-019798 (BR19_TS11_TC13), TC-019799 (BR19_TS11_TC14), TC-019800 (BR19_TS11_TC15), TC-019803 (BR19_TS12_TC1), TC-019808 (BR19_TS12_TC6), TC-019809 (BR19_TS12_TC7), TC-019810 (BR19_TS12_TC8), TC-019811 (BR19_TS12_TC9), TC-019812 (BR19_TS12_TC10), TC-019813 (BR19_TS12_TC11), TC-019815 (BR19_TS12_TC13), TC-019816 (BR19_TS12_TC14), TC-019817 (BR19_TS12_TC15), TC-019820 (BR19_TS13_TC1), TC-019825 (BR19_TS13_TC6), TC-019826 (BR19_TS13_TC7), TC-019827 (BR19_TS13_TC8), TC-019828 (BR19_TS13_TC9), TC-019829 (BR19_TS13_TC10), TC-019830 (BR19_TS13_TC11), TC-019832 (BR19_TS13_TC13), TC-019833 (BR19_TS13_TC14), TC-019834 (BR19_TS13_TC15), TC-019837 (BR19_TS14_TC2), TC-019838 (BR19_TS14_TC3), TC-019841 (BR19_TS14_TC6), TC-019843 (BR19_TS14_TC8), TC-019844 (BR19_TS14_TC9), TC-019845 (BR19_TS14_TC10), TC-019848 (BR19_TS15_TC3), TC-019851 (BR19_TS15_TC6), TC-019853 (BR19_TS15_TC8), TC-019854 (BR19_TS15_TC9), TC-019855 (BR19_TS15_TC10), TC-019857 (BR19_TS16_TC1), TC-019860 (BR19_TS16_TC4), TC-019862 (BR19_TS16_TC6), TC-019863 (BR19_TS16_TC7), TC-019865 (BR19_TS17_TC1), TC-019868 (BR19_TS17_TC4), TC-019870 (BR19_TS17_TC6), TC-019871 (BR19_TS17_TC7), TC-019873 (BR19_TS18_TC1), TC-019876 (BR19_TS18_TC4), TC-019878 (BR19_TS18_TC6), TC-019879 (BR19_TS18_TC7), TC-019881 (BR19_TS19_TC1), TC-019884 (BR19_TS19_TC4), TC-019886 (BR19_TS19_TC6), TC-019887 (BR19_TS19_TC7), TC-019889 (BR19_TS20_TC1), TC-019890 (BR19_TS20_TC2), TC-019891 (BR19_TS20_TC3), TC-019894 (BR19_TS21_TC3), TC-019895 (BR19_TS21_TC4), TC-019896 (BR19_TS21_TC5), TC-019898 (BR19_TS22_TC1), TC-019899 (BR19_TS22_TC2), TC-019901 (BR19_TS23_TC1), TC-019902 (BR19_TS23_TC2), TC-019904 (BR19_TS24_TC1), TC-019905 (BR19_TS24_TC2), TC-019907 (BR19_TS25_TC1), TC-019908 (BR19_TS25_TC2), TC-019910 (BR19_TS26_TC1), TC-019911 (BR19_TS27_TC1), TC-019912 (BR19_TS28_TC1), TC-019913 (BR19_TS29_TC1), TC-019914 (BR19_TS30_TC1), TC-019915 (BR19_TS31_TC1), TC-019916 (BR19_TS32_TC1), TC-019917 (BR19_TS33_TC1), TC-019918 (BR19_TS34_TC1), TC-019919 (BR19_TS35_TC1), TC-019920 (BR19_TS36_TC1), TC-019921 (BR19_TS37_TC1), TC-019922 (BR19_TS110_TC1), TC-019924 (BR19_TS110_TC3), TC-019925 (BR19_TS111_TC2), TC-019927 (BR19_TS111_TC4), TC-019928 (BR19_TS112_TC1), TC-019930 (BR19_TS113_TC1), TC-019932 (BR19_TS114_TC1), TC-019934 (BR19_TS115_TC1), TC-019936 (BR19_TS116_TC1), TC-019938 (BR19_TS117_TC2), TC-019940 (BR19_TS118_TC1), TC-019942 (BR19_TS119_TC1), TC-019944 (BR19_TS120_TC1), TC-019946 (BR19_TS121_TC1), TC-019948 (BR19_TS122_TC1), TC-019949 (BR19_TS123_TC1), TC-019950 (BR19_TS124_TC1), TC-019951 (BR19_TS125_TC1), TC-019952 (BR19_TS126_TC1), TC-019953 (BR19_TS127_TC1), TC-019954 (BR19_TS128_TC1), TC-019955 (BR19_TS129_TC1), TC-019956 (BR19_TS130_TC1), TC-019957 (BR19_TS131_TC1), TC-019958 (BR19_TS132_TC1), TC-019959 (BR19_TS133_TC1)

</details>

<a id="p7"></a>

### 7. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 36 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 5](Accel_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-019543** (BR19_TS2_TC33) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 75](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L75)) |
| **Test data** | step 1: [TD-TC-019543.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019543.step1.purchase.json) · **step 2: [TD-TC-019543.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019543.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-019543.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019543.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `DB  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'DB  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-019543.step2.totals.json`):

```jsonc
// line 20 - actual
"CardLabel": "DB  ",
// expected
"CardLabel": "DB  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

**Note:** the AI review checked this same validator finding on TC-019499 and rejected it (high confidence): Additional review of easy-read card P7 (FIELD_105_13, not in the worklist): opened TD-TC-019499.step1.purchase.json, TD-TC-019499.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 35 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019579](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L106) | BR19_TS3_TC26 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019614](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L134) | BR19_TS4_TC26 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019649](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L162) | BR19_TS5_TC26 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019684](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L190) | BR19_TS6_TC30 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019720](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L219) | BR19_TS7_TC26 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019743](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L239) | BR19_TS8_TC19 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019744](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L240) | BR19_TS8_TC20 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019764](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L259) | BR19_TS9_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019765](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L260) | BR19_TS9_TC17 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019782](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L276) | BR19_TS10_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019783](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L277) | BR19_TS10_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019799](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L292) | BR19_TS11_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019800](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L293) | BR19_TS11_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019816](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L308) | BR19_TS12_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019817](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L309) | BR19_TS12_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019833](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L324) | BR19_TS13_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019834](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L325) | BR19_TS13_TC15 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019843](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L333) | BR19_TS14_TC8 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019844](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L334) | BR19_TS14_TC9 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019853](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L342) | BR19_TS15_TC8 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019854](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L343) | BR19_TS15_TC9 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019862](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L350) | BR19_TS16_TC6 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019863](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L351) | BR19_TS16_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019870](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L357) | BR19_TS17_TC6 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019871](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L358) | BR19_TS17_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019878](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L364) | BR19_TS18_TC6 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019879](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L365) | BR19_TS18_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019886](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L371) | BR19_TS19_TC6 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019887](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L372) | BR19_TS19_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019890](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L374) | BR19_TS20_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-019895](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L378) | BR19_TS21_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-019899](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L381) | BR19_TS22_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-019902](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L383) | BR19_TS23_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-019905](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L385) | BR19_TS24_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-019908](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L387) | BR19_TS25_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |

</details>

<a id="p8"></a>

### 8. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 21 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 5](Accel_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-019657** (BR19_TS6_TC6) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 166](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L166)) |
| **Test data** | **step 1: [TD-TC-019657.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019657.json)** |
| **Where is the issue** | step 1, [TD-TC-019657.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019657.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-019657.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
// line 27 - actual
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-11: Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568)
- **ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583)
- **ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)

**Note:** the AI review checked this same validator finding on TC-019655 and rejected it (high confidence): Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-019655.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Accel Debit test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 20 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019658](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L167) | BR19_TS6_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved |
| [TC-019659](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L168) | BR19_TS6_TC8 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-019660](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L169) | BR19_TS6_TC9 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-019661](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L170) | BR19_TS6_TC10 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-019663](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L171) | BR19_TS6_TC11 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-019664](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L172) | BR19_TS6_TC12 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-019665](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L173) | BR19_TS6_TC13 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-019666](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L174) | BR19_TS6_TC14 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-019674](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L180) | BR19_TS6_TC20 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-019675](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L181) | BR19_TS6_TC21 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-019676](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L182) | BR19_TS6_TC22 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-019677](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L183) | BR19_TS6_TC23 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-019680](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L186) | BR19_TS6_TC26 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-019681](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L187) | BR19_TS6_TC27 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-019682](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L188) | BR19_TS6_TC28 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-019683](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L189) | BR19_TS6_TC29 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-019684](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L190) | BR19_TS6_TC30 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019685](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L191) | BR19_TS6_TC31 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-019686](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L192) | BR19_TS6_TC32 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'Settlement Type identifies disposition of transaction'] |
| [TC-019690](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L193) | BR19_TS6_TC33 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |

</details>

<a id="p9"></a>

### 9. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 152 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 13](Accel_Debit_Defect_Demo_Sheet.md#d13)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-019491** (BR19_TS1_TC26) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved ([test case line 24](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L24)) |
| **Test data** | step 1: [TD-TC-019491.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019491.step1.purchase.json) · step 2: [TD-TC-019491.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019491.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 24](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L24)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-019468 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-019468.step1.purchase.json, TD-TC-019468.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 151 test cases with the same defect (ids only - click to open)</summary>

TC-019492 (BR19_TS1_TC27), TC-019493 (BR19_TS1_TC28), TC-019495 (BR19_TS1_TC30), TC-019496 (BR19_TS1_TC31), TC-019497 (BR19_TS1_TC32), TC-019498 (BR19_TS1_TC33), TC-019511 (BR19_TS1_TC45), TC-019535 (BR19_TS2_TC25), TC-019536 (BR19_TS2_TC26), TC-019537 (BR19_TS2_TC27), TC-019539 (BR19_TS2_TC29), TC-019540 (BR19_TS2_TC30), TC-019541 (BR19_TS2_TC31), TC-019542 (BR19_TS2_TC32), TC-019571 (BR19_TS3_TC18), TC-019572 (BR19_TS3_TC19), TC-019573 (BR19_TS3_TC20), TC-019575 (BR19_TS3_TC22), TC-019576 (BR19_TS3_TC23), TC-019577 (BR19_TS3_TC24), TC-019578 (BR19_TS3_TC25), TC-019606 (BR19_TS4_TC18), TC-019607 (BR19_TS4_TC19), TC-019608 (BR19_TS4_TC20), TC-019610 (BR19_TS4_TC22), TC-019611 (BR19_TS4_TC23), TC-019612 (BR19_TS4_TC24), TC-019613 (BR19_TS4_TC25), TC-019641 (BR19_TS5_TC18), TC-019642 (BR19_TS5_TC19), TC-019643 (BR19_TS5_TC20), TC-019645 (BR19_TS5_TC22), TC-019646 (BR19_TS5_TC23), TC-019647 (BR19_TS5_TC24), TC-019648 (BR19_TS5_TC25), TC-019676 (BR19_TS6_TC22), TC-019677 (BR19_TS6_TC23), TC-019678 (BR19_TS6_TC24), TC-019680 (BR19_TS6_TC26), TC-019681 (BR19_TS6_TC27), TC-019682 (BR19_TS6_TC28), TC-019683 (BR19_TS6_TC29), TC-019712 (BR19_TS7_TC18), TC-019713 (BR19_TS7_TC19), TC-019714 (BR19_TS7_TC20), TC-019716 (BR19_TS7_TC22), TC-019717 (BR19_TS7_TC23), TC-019718 (BR19_TS7_TC24), TC-019719 (BR19_TS7_TC25), TC-019726 (BR19_TS8_TC2), TC-019733 (BR19_TS8_TC9), TC-019735 (BR19_TS8_TC11), TC-019736 (BR19_TS8_TC12), TC-019741 (BR19_TS8_TC17), TC-019742 (BR19_TS8_TC18), TC-019754 (BR19_TS9_TC6), TC-019756 (BR19_TS9_TC8), TC-019757 (BR19_TS9_TC9), TC-019762 (BR19_TS9_TC14), TC-019763 (BR19_TS9_TC15), TC-019774 (BR19_TS10_TC6), TC-019776 (BR19_TS10_TC8), TC-019777 (BR19_TS10_TC9), TC-019780 (BR19_TS10_TC12), TC-019781 (BR19_TS10_TC13), TC-019791 (BR19_TS11_TC6), TC-019793 (BR19_TS11_TC8), TC-019794 (BR19_TS11_TC9), TC-019797 (BR19_TS11_TC12), TC-019798 (BR19_TS11_TC13), TC-019808 (BR19_TS12_TC6), TC-019810 (BR19_TS12_TC8), TC-019811 (BR19_TS12_TC9), TC-019814 (BR19_TS12_TC12), TC-019815 (BR19_TS12_TC13), TC-019825 (BR19_TS13_TC6), TC-019827 (BR19_TS13_TC8), TC-019828 (BR19_TS13_TC9), TC-019831 (BR19_TS13_TC12), TC-019832 (BR19_TS13_TC13), TC-019837 (BR19_TS14_TC2), TC-019838 (BR19_TS14_TC3), TC-019839 (BR19_TS14_TC4), TC-019840 (BR19_TS14_TC5), TC-019841 (BR19_TS14_TC6), TC-019842 (BR19_TS14_TC7), TC-019843 (BR19_TS14_TC8), TC-019844 (BR19_TS14_TC9), TC-019845 (BR19_TS14_TC10), TC-019848 (BR19_TS15_TC3), TC-019849 (BR19_TS15_TC4), TC-019850 (BR19_TS15_TC5), TC-019851 (BR19_TS15_TC6), TC-019852 (BR19_TS15_TC7), TC-019853 (BR19_TS15_TC8), TC-019854 (BR19_TS15_TC9), TC-019855 (BR19_TS15_TC10), TC-019857 (BR19_TS16_TC1), TC-019858 (BR19_TS16_TC2), TC-019859 (BR19_TS16_TC3), TC-019860 (BR19_TS16_TC4), TC-019861 (BR19_TS16_TC5), TC-019862 (BR19_TS16_TC6), TC-019863 (BR19_TS16_TC7), TC-019865 (BR19_TS17_TC1), TC-019866 (BR19_TS17_TC2), TC-019867 (BR19_TS17_TC3), TC-019868 (BR19_TS17_TC4), TC-019869 (BR19_TS17_TC5), TC-019870 (BR19_TS17_TC6), TC-019871 (BR19_TS17_TC7), TC-019873 (BR19_TS18_TC1), TC-019874 (BR19_TS18_TC2), TC-019875 (BR19_TS18_TC3), TC-019876 (BR19_TS18_TC4), TC-019877 (BR19_TS18_TC5), TC-019878 (BR19_TS18_TC6), TC-019879 (BR19_TS18_TC7), TC-019881 (BR19_TS19_TC1), TC-019882 (BR19_TS19_TC2), TC-019883 (BR19_TS19_TC3), TC-019884 (BR19_TS19_TC4), TC-019885 (BR19_TS19_TC5), TC-019886 (BR19_TS19_TC6), TC-019887 (BR19_TS19_TC7), TC-019889 (BR19_TS20_TC1), TC-019890 (BR19_TS20_TC2), TC-019891 (BR19_TS20_TC3), TC-019894 (BR19_TS21_TC3), TC-019895 (BR19_TS21_TC4), TC-019896 (BR19_TS21_TC5), TC-019898 (BR19_TS22_TC1), TC-019899 (BR19_TS22_TC2), TC-019901 (BR19_TS23_TC1), TC-019902 (BR19_TS23_TC2), TC-019904 (BR19_TS24_TC1), TC-019905 (BR19_TS24_TC2), TC-019907 (BR19_TS25_TC1), TC-019908 (BR19_TS25_TC2), TC-019923 (BR19_TS110_TC2), TC-019926 (BR19_TS111_TC3), TC-019929 (BR19_TS112_TC2), TC-019931 (BR19_TS113_TC2), TC-019933 (BR19_TS114_TC2), TC-019935 (BR19_TS115_TC2), TC-019948 (BR19_TS122_TC1), TC-019949 (BR19_TS123_TC1), TC-019950 (BR19_TS124_TC1), TC-019951 (BR19_TS125_TC1), TC-019952 (BR19_TS126_TC1), TC-019953 (BR19_TS127_TC1)

</details>

<a id="p10"></a>

### 10. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 36 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 15](Accel_Debit_Defect_Demo_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-019470** (BR19_TS1_TC5) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 3](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L3)) |
| **Test data** | step 1: [TD-TC-019470.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019470.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 3](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L3)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 35 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019477](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L10) | BR19_TS1_TC12 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-019478](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L11) | BR19_TS1_TC13 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-019489](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L22) | BR19_TS1_TC24 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-019513](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L45) | BR19_TS2_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-019520](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L52) | BR19_TS2_TC10 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-019521](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L53) | BR19_TS2_TC11 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-019532](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L64) | BR19_TS2_TC22 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-019550](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L81) | BR19_TS3_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-019558](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L87) | BR19_TS3_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-019569](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L96) | BR19_TS3_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-019585](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L109) | BR19_TS4_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-019593](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L115) | BR19_TS4_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-019604](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L124) | BR19_TS4_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-019620](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L137) | BR19_TS5_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-019628](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L143) | BR19_TS5_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-019639](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L152) | BR19_TS5_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-019655](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L165) | BR19_TS6_TC5 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-019663](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L171) | BR19_TS6_TC11 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-019674](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L180) | BR19_TS6_TC20 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-019691](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L194) | BR19_TS7_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-019699](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L200) | BR19_TS7_TC7 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-019710](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L209) | BR19_TS7_TC16 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-019960](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L432) | BR19_TS6_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined |
| [TC-019961](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L433) | BR19_TS21_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-019962](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L434) | BR19_TS6_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined |
| [TC-019963](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L435) | BR19_TS21_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |
| [TC-019964](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L436) | BR19_TS6_TC3 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Partial Approval Indicator omitted → declined |
| [TC-019965](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L437) | BR19_TS1_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Partial Approval Indicator value not in its documented valid values → declined |
| [TC-019966](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L438) | BR19_TS15_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-019968](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L440) | BR19_TS6_TC4 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Terminal Identifier omitted → declined |
| [TC-019969](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L441) | BR19_TS15_TC2 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-019970](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L442) | BR19_TS14_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-019971](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L443) | BR19_TS8_TC1 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-019972](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L444) | BR19_TS111_TC1 | BUYPASS ATL105 Accel Debit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-019973](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L445) | BR19_TS117_TC1 | BUYPASS ATL105 Accel Debit SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |

</details>

<a id="p11"></a>

### 11. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [Accel_Debit_Defect_Demo_Sheet.md - Defect 15](Accel_Debit_Defect_Demo_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-019974** (BR19_TS1_TC2) - BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 446](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L446)) |
| **Test data** | step 1: [TD-TC-019974.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_data/TD-TC-019974.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 446](../../../../../../../Downloads/65_BR_dump_27_11/accel_debit/test_cases/test_cases.jsonl#L446)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `accel_debit:main:20261130-171114-58f1ce` (validated 2026-11-30T17:11, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (98 test cases), 6 kinds of value awaited from the client or at run time (445 test cases), 7 findings the AI review checked and rejected (7 test cases), 364 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Accel_Debit_Defect_Demo_Sheet.md](Accel_Debit_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key accel_debit:main:20261130-171114-58f1ce`
