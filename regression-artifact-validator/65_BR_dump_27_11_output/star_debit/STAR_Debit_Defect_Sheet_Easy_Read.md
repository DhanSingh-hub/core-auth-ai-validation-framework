# STAR Debit run 65BR-27-11 - defects explained simply

This is the easy-read version of [STAR_Debit_Defect_Demo_Sheet.md](STAR_Debit_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `star_debit`, main part, 447 test cases · run key `star_debit:main:20261130-171110-313cc6` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**11 defects** in 444 test cases of the 447 test cases of this part · priority High 8 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-016067 | 4 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-015850 | 18 | confirmed |
| 3 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p3) | High | TC-015591 | 126 | not reviewed - the same finding was rejected on TC-015590 |
| 4 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-015776 | 13 | not reviewed - the same finding was rejected on TC-015775 |
| 5 | [The card data is empty (Account Number and Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-016069 | 2 | not reviewed |
| 6 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-015575 | 318 | not reviewed - the same finding was rejected on TC-015574 |
| 7 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-015649 | 36 | not reviewed - the same finding was rejected on TC-015605 |
| 8 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-015763 | 22 | not reviewed - the same finding was rejected on TC-015761 |
| 9 | [Expected Response Code not stated for a step, or several codes accepted](#p9) | Medium | TC-015597 | 152 | not reviewed - the same finding was sent to BUYPASS / SME on TC-015574 |
| 10 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-015576 | 36 | not reviewed |
| 11 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p11) | Low | TC-016081 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 4 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 1](STAR_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-016067** (BR10_TS6_TC1) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined ([test case line 433](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433)) |
| **Test data** | **step 1: [TD-TC-016067.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json)** |
| **Where is the issue** | step 1, [TD-TC-016067.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P3 (TABLE_030_MISSING, not in the worklist): opened TD-TC-016067.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number omitted') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-016067.json`):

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
| [TC-016069](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435) | BR10_TS6_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined |
| [TC-016071](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L437) | BR10_TS6_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Partial Approval Indicator omitted → declined |
| [TC-016075](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L441) | BR10_TS6_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Terminal Identifier omitted → declined |

</details>

<a id="p2"></a>

### 2. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 18 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 2](STAR_Debit_Defect_Demo_Sheet.md#d2)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-015850** (BR10_TS8_TC19) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 240](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240)) |
| **Test data** | step 1: [TD-TC-015850.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json) · step 2: [TD-TC-015850.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json) · **step 3: [TD-TC-015850.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-015850.step3.totals.json`):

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
| [TC-015851](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L241) | BR10_TS8_TC20 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015871](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260) | BR10_TS9_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015872](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L261) | BR10_TS9_TC17 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015889](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L277) | BR10_TS10_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015890](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L278) | BR10_TS10_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015906](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L293) | BR10_TS11_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015907](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L294) | BR10_TS11_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015923](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L309) | BR10_TS12_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015924](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L310) | BR10_TS12_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015940](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L325) | BR10_TS13_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015941](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L326) | BR10_TS13_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015950](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L334) | BR10_TS14_TC8 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015960](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L343) | BR10_TS15_TC8 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015969](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L351) | BR10_TS16_TC6 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015977](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L358) | BR10_TS17_TC6 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015985](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L365) | BR10_TS18_TC6 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015993](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L372) | BR10_TS19_TC6 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 126 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 1](STAR_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-015591** (BR10_TS1_TC20) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 18](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L18)) |
| **Test data** | **step 1: [TD-TC-015591.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015591.step1.purchase.json)** · **step 2: [TD-TC-015591.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015591.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-015591.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015591.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0011` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| **What is the issue** | '0011' has Card Type '011', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-015591.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-015590 and rejected it (high confidence): Worklist main C1: Opened TD-TC-015590.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a STAR Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 125 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015592](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L19) | BR10_TS1_TC21 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-015593](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L20) | BR10_TS1_TC22 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015594](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L21) | BR10_TS1_TC23 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015599](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L26) | BR10_TS1_TC28 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015600](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L27) | BR10_TS1_TC29 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015616](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L42) | BR10_TS1_TC44 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-015633](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L59) | BR10_TS2_TC17 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015634](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L60) | BR10_TS2_TC18 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015635](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L61) | BR10_TS2_TC19 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-015636](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L62) | BR10_TS2_TC20 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015637](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L63) | BR10_TS2_TC21 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015643](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L69) | BR10_TS2_TC27 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015644](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L70) | BR10_TS2_TC28 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015670](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L91) | BR10_TS3_TC11 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015671](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L92) | BR10_TS3_TC12 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015672](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L93) | BR10_TS3_TC13 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-015673](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L94) | BR10_TS3_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015674](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L95) | BR10_TS3_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015679](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L100) | BR10_TS3_TC20 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015680](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L101) | BR10_TS3_TC21 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015705](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L119) | BR10_TS4_TC11 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015706](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L120) | BR10_TS4_TC12 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015707](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L121) | BR10_TS4_TC13 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-015708](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L122) | BR10_TS4_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015709](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L123) | BR10_TS4_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015714](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L128) | BR10_TS4_TC20 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015715](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L129) | BR10_TS4_TC21 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015740](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L147) | BR10_TS5_TC11 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015741](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L148) | BR10_TS5_TC12 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015742](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L149) | BR10_TS5_TC13 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-015743](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L150) | BR10_TS5_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015744](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L151) | BR10_TS5_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015749](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L156) | BR10_TS5_TC20 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015750](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L157) | BR10_TS5_TC21 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015775](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L175) | BR10_TS6_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015776](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L176) | BR10_TS6_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015777](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L177) | BR10_TS6_TC17 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-015778](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L178) | BR10_TS6_TC18 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015779](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L179) | BR10_TS6_TC19 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015784](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L184) | BR10_TS6_TC24 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015785](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L185) | BR10_TS6_TC25 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015812](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L205) | BR10_TS7_TC11 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015813](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L206) | BR10_TS7_TC12 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015814](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L207) | BR10_TS7_TC13 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-015815](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L208) | BR10_TS7_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015816](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L209) | BR10_TS7_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015821](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L214) | BR10_TS7_TC20 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015822](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L215) | BR10_TS7_TC21 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015836](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L226) | BR10_TS8_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-015837](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L227) | BR10_TS8_TC6 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015838](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L228) | BR10_TS8_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-015839](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L229) | BR10_TS8_TC8 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015848](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L238) | BR10_TS8_TC17 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015853](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L243) | BR10_TS8_TC22 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-015855](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L244) | BR10_TS8_TC23 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-015857](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L246) | BR10_TS9_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-015858](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L247) | BR10_TS9_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015859](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L248) | BR10_TS9_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-015860](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L249) | BR10_TS9_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015869](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L258) | BR10_TS9_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015874](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L263) | BR10_TS9_TC19 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-015877](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L265) | BR10_TS10_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-015878](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L266) | BR10_TS10_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015879](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L267) | BR10_TS10_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-015880](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L268) | BR10_TS10_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015887](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L275) | BR10_TS10_TC12 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015891](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L279) | BR10_TS10_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-015894](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L281) | BR10_TS11_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-015895](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L282) | BR10_TS11_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015896](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L283) | BR10_TS11_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-015897](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L284) | BR10_TS11_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015904](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L291) | BR10_TS11_TC12 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015908](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L295) | BR10_TS11_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-015911](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L297) | BR10_TS12_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-015912](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L298) | BR10_TS12_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015913](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L299) | BR10_TS12_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-015914](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L300) | BR10_TS12_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015921](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L307) | BR10_TS12_TC12 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015925](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L311) | BR10_TS12_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-015928](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L313) | BR10_TS13_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-015929](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L314) | BR10_TS13_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015930](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L315) | BR10_TS13_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-015931](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L316) | BR10_TS13_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015938](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L323) | BR10_TS13_TC12 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015942](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L327) | BR10_TS13_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-015946](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L330) | BR10_TS14_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-015947](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L331) | BR10_TS14_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015949](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L333) | BR10_TS14_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015954](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L337) | BR10_TS14_TC11 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-015956](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L339) | BR10_TS15_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-015957](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L340) | BR10_TS15_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015959](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L342) | BR10_TS15_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015965](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L347) | BR10_TS16_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-015966](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L348) | BR10_TS16_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015968](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L350) | BR10_TS16_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015973](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L354) | BR10_TS17_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-015974](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L355) | BR10_TS17_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015976](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L357) | BR10_TS17_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015981](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L361) | BR10_TS18_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-015982](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L362) | BR10_TS18_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015984](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L364) | BR10_TS18_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015989](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L368) | BR10_TS19_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-015990](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L369) | BR10_TS19_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015992](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L371) | BR10_TS19_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-016000](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L377) | BR10_TS20_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-016030](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L402) | BR10_TS110_TC2 | BUYPASS ATL105 STAR Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-016033](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L405) | BR10_TS111_TC3 | BUYPASS ATL105 STAR Debit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-016036](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L408) | BR10_TS112_TC2 | BUYPASS ATL105 STAR Debit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-016038](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L410) | BR10_TS113_TC2 | BUYPASS ATL105 STAR Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-016040](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L412) | BR10_TS114_TC2 | BUYPASS ATL105 STAR Debit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-016042](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L414) | BR10_TS115_TC2 | BUYPASS ATL105 STAR Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-016067](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433) | BR10_TS6_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined |
| [TC-016068](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L434) | BR10_TS21_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-016069](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435) | BR10_TS6_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined |
| [TC-016070](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L436) | BR10_TS21_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |
| [TC-016071](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L437) | BR10_TS6_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Partial Approval Indicator omitted → declined |
| [TC-016072](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L438) | BR10_TS1_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Partial Approval Indicator value not in its documented valid values → declined |
| [TC-016073](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L439) | BR10_TS15_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-016075](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L441) | BR10_TS6_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Terminal Identifier omitted → declined |
| [TC-016076](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L442) | BR10_TS15_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-016077](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L443) | BR10_TS14_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-016078](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L444) | BR10_TS8_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-016079](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L445) | BR10_TS111_TC1 | BUYPASS ATL105 STAR Debit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-016080](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L446) | BR10_TS117_TC1 | BUYPASS ATL105 STAR Debit SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-016081](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L447) | BR10_TS1_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p4"></a>

### 4. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 13 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 1](STAR_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-015776** (BR10_TS6_TC16) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 176](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L176)) |
| **Test data** | **step 1: [TD-TC-015776.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015776.step1.purchase.json)** · **step 2: [TD-TC-015776.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015776.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-015776.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015776.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-015776.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-015775 and rejected it (high confidence): Additional review of easy-read card P2 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-015775.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a STAR Debit test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 12 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015777](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L177) | BR10_TS6_TC17 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-015778](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L178) | BR10_TS6_TC18 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015779](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L179) | BR10_TS6_TC19 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015784](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L184) | BR10_TS6_TC24 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015785](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L185) | BR10_TS6_TC25 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015855](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L244) | BR10_TS8_TC23 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-015954](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L337) | BR10_TS14_TC11 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-016000](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L377) | BR10_TS20_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) |
| [TC-016067](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433) | BR10_TS6_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined |
| [TC-016069](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435) | BR10_TS6_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined |
| [TC-016071](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L437) | BR10_TS6_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Partial Approval Indicator omitted → declined |
| [TC-016075](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L441) | BR10_TS6_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Terminal Identifier omitted → declined |

</details>

<a id="p5"></a>

### 5. The card data is empty (Account Number and Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / CARD_DATA_MISSING · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 1](STAR_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-016069** (BR10_TS6_TC2) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined ([test case line 435](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435)) |
| **Test data** | **step 1: [TD-TC-016069.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json)** |
| **Where is the issue** | step 1, [TD-TC-016069.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber, CardDiscretionaryBlockData` - this is Element 2 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| **What is the issue** | This purchase must carry the Account Number and the expiry as MMYY, but Account Number and Card Discretionary Block Data are empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. |

**The test data lines - actual, then expected** (`TD-TC-016069.json`):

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
| [TC-016070](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L436) | BR10_TS21_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |

</details>

<a id="p6"></a>

### 6. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 318 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 5](STAR_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-015575** (BR10_TS1_TC4) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-015575.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015575.json)** |
| **Where is the issue** | step 1, [TD-TC-015575.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015575.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0011` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| **What is the issue** | '0011' has Card Type '011', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-015575.json`):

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

**Note:** the AI review checked this same validator finding on TC-015574 and rejected it (high confidence): Worklist main C4: Opened TD-TC-015574.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a STAR Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 317 test cases with the same defect (ids only - click to open)</summary>

TC-015576 (BR10_TS1_TC5), TC-015577 (BR10_TS1_TC6), TC-015578 (BR10_TS1_TC7), TC-015579 (BR10_TS1_TC8), TC-015580 (BR10_TS1_TC9), TC-015581 (BR10_TS1_TC10), TC-015582 (BR10_TS1_TC11), TC-015583 (BR10_TS1_TC12), TC-015584 (BR10_TS1_TC13), TC-015585 (BR10_TS1_TC14), TC-015586 (BR10_TS1_TC15), TC-015587 (BR10_TS1_TC16), TC-015588 (BR10_TS1_TC17), TC-015589 (BR10_TS1_TC18), TC-015595 (BR10_TS1_TC24), TC-015596 (BR10_TS1_TC25), TC-015597 (BR10_TS1_TC26), TC-015598 (BR10_TS1_TC27), TC-015601 (BR10_TS1_TC30), TC-015602 (BR10_TS1_TC31), TC-015603 (BR10_TS1_TC32), TC-015604 (BR10_TS1_TC33), TC-015605 (BR10_TS1_TC34), TC-015606 (BR10_TS1_TC35), TC-015607 (BR10_TS1_TC36), TC-015608 (BR10_TS1_TC37), TC-015609 (BR10_TS1_TC38), TC-015610 (BR10_TS1_TC39), TC-015611 (BR10_TS1_TC40), TC-015613 (BR10_TS1_TC41), TC-015614 (BR10_TS1_TC42), TC-015615 (BR10_TS1_TC43), TC-015617 (BR10_TS1_TC45), TC-015618 (BR10_TS2_TC2), TC-015619 (BR10_TS2_TC3), TC-015620 (BR10_TS2_TC4), TC-015621 (BR10_TS2_TC5), TC-015622 (BR10_TS2_TC6), TC-015623 (BR10_TS2_TC7), TC-015624 (BR10_TS2_TC8), TC-015625 (BR10_TS2_TC9), TC-015626 (BR10_TS2_TC10), TC-015627 (BR10_TS2_TC11), TC-015628 (BR10_TS2_TC12), TC-015629 (BR10_TS2_TC13), TC-015630 (BR10_TS2_TC14), TC-015631 (BR10_TS2_TC15), TC-015632 (BR10_TS2_TC16), TC-015638 (BR10_TS2_TC22), TC-015639 (BR10_TS2_TC23), TC-015640 (BR10_TS2_TC24), TC-015641 (BR10_TS2_TC25), TC-015642 (BR10_TS2_TC26), TC-015645 (BR10_TS2_TC29), TC-015646 (BR10_TS2_TC30), TC-015647 (BR10_TS2_TC31), TC-015648 (BR10_TS2_TC32), TC-015649 (BR10_TS2_TC33), TC-015650 (BR10_TS2_TC34), TC-015651 (BR10_TS2_TC35), TC-015652 (BR10_TS2_TC36), TC-015653 (BR10_TS2_TC37), TC-015655 (BR10_TS2_TC38), TC-015656 (BR10_TS3_TC1), TC-015658 (BR10_TS3_TC2), TC-015659 (BR10_TS3_TC3), TC-015660 (BR10_TS3_TC4), TC-015661 (BR10_TS3_TC5), TC-015662 (BR10_TS3_TC6), TC-015664 (BR10_TS3_TC7), TC-015665 (BR10_TS3_TC8), TC-015666 (BR10_TS3_TC9), TC-015667 (BR10_TS3_TC10), TC-015675 (BR10_TS3_TC16), TC-015676 (BR10_TS3_TC17), TC-015677 (BR10_TS3_TC18), TC-015678 (BR10_TS3_TC19), TC-015681 (BR10_TS3_TC22), TC-015682 (BR10_TS3_TC23), TC-015683 (BR10_TS3_TC24), TC-015684 (BR10_TS3_TC25), TC-015685 (BR10_TS3_TC26), TC-015687 (BR10_TS3_TC27), TC-015688 (BR10_TS3_TC28), TC-015691 (BR10_TS4_TC1), TC-015693 (BR10_TS4_TC2), TC-015694 (BR10_TS4_TC3), TC-015695 (BR10_TS4_TC4), TC-015696 (BR10_TS4_TC5), TC-015697 (BR10_TS4_TC6), TC-015699 (BR10_TS4_TC7), TC-015700 (BR10_TS4_TC8), TC-015701 (BR10_TS4_TC9), TC-015702 (BR10_TS4_TC10), TC-015710 (BR10_TS4_TC16), TC-015711 (BR10_TS4_TC17), TC-015712 (BR10_TS4_TC18), TC-015713 (BR10_TS4_TC19), TC-015716 (BR10_TS4_TC22), TC-015717 (BR10_TS4_TC23), TC-015718 (BR10_TS4_TC24), TC-015719 (BR10_TS4_TC25), TC-015720 (BR10_TS4_TC26), TC-015722 (BR10_TS4_TC27), TC-015723 (BR10_TS4_TC28), TC-015726 (BR10_TS5_TC1), TC-015728 (BR10_TS5_TC2), TC-015729 (BR10_TS5_TC3), TC-015730 (BR10_TS5_TC4), TC-015731 (BR10_TS5_TC5), TC-015732 (BR10_TS5_TC6), TC-015734 (BR10_TS5_TC7), TC-015735 (BR10_TS5_TC8), TC-015736 (BR10_TS5_TC9), TC-015737 (BR10_TS5_TC10), TC-015745 (BR10_TS5_TC16), TC-015746 (BR10_TS5_TC17), TC-015747 (BR10_TS5_TC18), TC-015748 (BR10_TS5_TC19), TC-015751 (BR10_TS5_TC22), TC-015752 (BR10_TS5_TC23), TC-015753 (BR10_TS5_TC24), TC-015754 (BR10_TS5_TC25), TC-015755 (BR10_TS5_TC26), TC-015757 (BR10_TS5_TC27), TC-015758 (BR10_TS5_TC28), TC-015761 (BR10_TS6_TC5), TC-015763 (BR10_TS6_TC6), TC-015764 (BR10_TS6_TC7), TC-015765 (BR10_TS6_TC8), TC-015766 (BR10_TS6_TC9), TC-015767 (BR10_TS6_TC10), TC-015769 (BR10_TS6_TC11), TC-015770 (BR10_TS6_TC12), TC-015771 (BR10_TS6_TC13), TC-015772 (BR10_TS6_TC14), TC-015780 (BR10_TS6_TC20), TC-015781 (BR10_TS6_TC21), TC-015782 (BR10_TS6_TC22), TC-015783 (BR10_TS6_TC23), TC-015786 (BR10_TS6_TC26), TC-015787 (BR10_TS6_TC27), TC-015788 (BR10_TS6_TC28), TC-015789 (BR10_TS6_TC29), TC-015790 (BR10_TS6_TC30), TC-015791 (BR10_TS6_TC31), TC-015792 (BR10_TS6_TC32), TC-015796 (BR10_TS6_TC33), TC-015797 (BR10_TS6_TC34), TC-015798 (BR10_TS7_TC1), TC-015800 (BR10_TS7_TC2), TC-015801 (BR10_TS7_TC3), TC-015802 (BR10_TS7_TC4), TC-015803 (BR10_TS7_TC5), TC-015804 (BR10_TS7_TC6), TC-015806 (BR10_TS7_TC7), TC-015807 (BR10_TS7_TC8), TC-015808 (BR10_TS7_TC9), TC-015809 (BR10_TS7_TC10), TC-015817 (BR10_TS7_TC16), TC-015818 (BR10_TS7_TC17), TC-015819 (BR10_TS7_TC18), TC-015820 (BR10_TS7_TC19), TC-015823 (BR10_TS7_TC22), TC-015824 (BR10_TS7_TC23), TC-015825 (BR10_TS7_TC24), TC-015826 (BR10_TS7_TC25), TC-015827 (BR10_TS7_TC26), TC-015829 (BR10_TS7_TC27), TC-015830 (BR10_TS7_TC28), TC-015833 (BR10_TS8_TC2), TC-015834 (BR10_TS8_TC3), TC-015835 (BR10_TS8_TC4), TC-015840 (BR10_TS8_TC9), TC-015841 (BR10_TS8_TC10), TC-015842 (BR10_TS8_TC11), TC-015843 (BR10_TS8_TC12), TC-015844 (BR10_TS8_TC13), TC-015845 (BR10_TS8_TC14), TC-015846 (BR10_TS8_TC15), TC-015847 (BR10_TS8_TC16), TC-015849 (BR10_TS8_TC18), TC-015850 (BR10_TS8_TC19), TC-015851 (BR10_TS8_TC20), TC-015852 (BR10_TS8_TC21), TC-015856 (BR10_TS9_TC1), TC-015861 (BR10_TS9_TC6), TC-015862 (BR10_TS9_TC7), TC-015863 (BR10_TS9_TC8), TC-015864 (BR10_TS9_TC9), TC-015865 (BR10_TS9_TC10), TC-015866 (BR10_TS9_TC11), TC-015867 (BR10_TS9_TC12), TC-015868 (BR10_TS9_TC13), TC-015870 (BR10_TS9_TC15), TC-015871 (BR10_TS9_TC16), TC-015872 (BR10_TS9_TC17), TC-015873 (BR10_TS9_TC18), TC-015876 (BR10_TS10_TC1), TC-015881 (BR10_TS10_TC6), TC-015882 (BR10_TS10_TC7), TC-015883 (BR10_TS10_TC8), TC-015884 (BR10_TS10_TC9), TC-015885 (BR10_TS10_TC10), TC-015886 (BR10_TS10_TC11), TC-015888 (BR10_TS10_TC13), TC-015889 (BR10_TS10_TC14), TC-015890 (BR10_TS10_TC15), TC-015893 (BR10_TS11_TC1), TC-015898 (BR10_TS11_TC6), TC-015899 (BR10_TS11_TC7), TC-015900 (BR10_TS11_TC8), TC-015901 (BR10_TS11_TC9), TC-015902 (BR10_TS11_TC10), TC-015903 (BR10_TS11_TC11), TC-015905 (BR10_TS11_TC13), TC-015906 (BR10_TS11_TC14), TC-015907 (BR10_TS11_TC15), TC-015910 (BR10_TS12_TC1), TC-015915 (BR10_TS12_TC6), TC-015916 (BR10_TS12_TC7), TC-015917 (BR10_TS12_TC8), TC-015918 (BR10_TS12_TC9), TC-015919 (BR10_TS12_TC10), TC-015920 (BR10_TS12_TC11), TC-015922 (BR10_TS12_TC13), TC-015923 (BR10_TS12_TC14), TC-015924 (BR10_TS12_TC15), TC-015927 (BR10_TS13_TC1), TC-015932 (BR10_TS13_TC6), TC-015933 (BR10_TS13_TC7), TC-015934 (BR10_TS13_TC8), TC-015935 (BR10_TS13_TC9), TC-015936 (BR10_TS13_TC10), TC-015937 (BR10_TS13_TC11), TC-015939 (BR10_TS13_TC13), TC-015940 (BR10_TS13_TC14), TC-015941 (BR10_TS13_TC15), TC-015944 (BR10_TS14_TC2), TC-015945 (BR10_TS14_TC3), TC-015948 (BR10_TS14_TC6), TC-015950 (BR10_TS14_TC8), TC-015951 (BR10_TS14_TC9), TC-015952 (BR10_TS14_TC10), TC-015955 (BR10_TS15_TC3), TC-015958 (BR10_TS15_TC6), TC-015960 (BR10_TS15_TC8), TC-015961 (BR10_TS15_TC9), TC-015962 (BR10_TS15_TC10), TC-015964 (BR10_TS16_TC1), TC-015967 (BR10_TS16_TC4), TC-015969 (BR10_TS16_TC6), TC-015970 (BR10_TS16_TC7), TC-015972 (BR10_TS17_TC1), TC-015975 (BR10_TS17_TC4), TC-015977 (BR10_TS17_TC6), TC-015978 (BR10_TS17_TC7), TC-015980 (BR10_TS18_TC1), TC-015983 (BR10_TS18_TC4), TC-015985 (BR10_TS18_TC6), TC-015986 (BR10_TS18_TC7), TC-015988 (BR10_TS19_TC1), TC-015991 (BR10_TS19_TC4), TC-015993 (BR10_TS19_TC6), TC-015994 (BR10_TS19_TC7), TC-015996 (BR10_TS20_TC1), TC-015997 (BR10_TS20_TC2), TC-015998 (BR10_TS20_TC3), TC-016001 (BR10_TS21_TC3), TC-016002 (BR10_TS21_TC4), TC-016003 (BR10_TS21_TC5), TC-016005 (BR10_TS22_TC1), TC-016006 (BR10_TS22_TC2), TC-016008 (BR10_TS23_TC1), TC-016009 (BR10_TS23_TC2), TC-016011 (BR10_TS24_TC1), TC-016012 (BR10_TS24_TC2), TC-016014 (BR10_TS25_TC1), TC-016015 (BR10_TS25_TC2), TC-016017 (BR10_TS26_TC1), TC-016018 (BR10_TS27_TC1), TC-016019 (BR10_TS28_TC1), TC-016020 (BR10_TS29_TC1), TC-016021 (BR10_TS30_TC1), TC-016022 (BR10_TS31_TC1), TC-016023 (BR10_TS32_TC1), TC-016024 (BR10_TS33_TC1), TC-016025 (BR10_TS34_TC1), TC-016026 (BR10_TS35_TC1), TC-016027 (BR10_TS36_TC1), TC-016028 (BR10_TS37_TC1), TC-016029 (BR10_TS110_TC1), TC-016031 (BR10_TS110_TC3), TC-016032 (BR10_TS111_TC2), TC-016034 (BR10_TS111_TC4), TC-016035 (BR10_TS112_TC1), TC-016037 (BR10_TS113_TC1), TC-016039 (BR10_TS114_TC1), TC-016041 (BR10_TS115_TC1), TC-016043 (BR10_TS116_TC1), TC-016045 (BR10_TS117_TC2), TC-016047 (BR10_TS118_TC1), TC-016049 (BR10_TS119_TC1), TC-016051 (BR10_TS120_TC1), TC-016053 (BR10_TS121_TC1), TC-016055 (BR10_TS122_TC1), TC-016056 (BR10_TS123_TC1), TC-016057 (BR10_TS124_TC1), TC-016058 (BR10_TS125_TC1), TC-016059 (BR10_TS126_TC1), TC-016060 (BR10_TS127_TC1), TC-016061 (BR10_TS128_TC1), TC-016062 (BR10_TS129_TC1), TC-016063 (BR10_TS130_TC1), TC-016064 (BR10_TS131_TC1), TC-016065 (BR10_TS132_TC1), TC-016066 (BR10_TS133_TC1)

</details>

<a id="p7"></a>

### 7. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 36 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 5](STAR_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-015649** (BR10_TS2_TC33) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 75](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L75)) |
| **Test data** | step 1: [TD-TC-015649.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015649.step1.purchase.json) · **step 2: [TD-TC-015649.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015649.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-015649.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015649.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `DB  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'DB  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-015649.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-015605 and rejected it (high confidence): Additional review of easy-read card P8 (FIELD_105_13, not in the worklist): opened TD-TC-015605.step1.purchase.json, TD-TC-015605.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 35 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015685](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L106) | BR10_TS3_TC26 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015720](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L134) | BR10_TS4_TC26 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015755](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L162) | BR10_TS5_TC26 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015790](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L190) | BR10_TS6_TC30 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015827](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L220) | BR10_TS7_TC26 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015850](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240) | BR10_TS8_TC19 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015851](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L241) | BR10_TS8_TC20 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015871](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260) | BR10_TS9_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015872](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L261) | BR10_TS9_TC17 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015889](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L277) | BR10_TS10_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015890](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L278) | BR10_TS10_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015906](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L293) | BR10_TS11_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015907](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L294) | BR10_TS11_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015923](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L309) | BR10_TS12_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015924](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L310) | BR10_TS12_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015940](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L325) | BR10_TS13_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015941](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L326) | BR10_TS13_TC15 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-015950](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L334) | BR10_TS14_TC8 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015951](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335) | BR10_TS14_TC9 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015960](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L343) | BR10_TS15_TC8 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015961](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L344) | BR10_TS15_TC9 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015969](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L351) | BR10_TS16_TC6 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015970](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L352) | BR10_TS16_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015977](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L358) | BR10_TS17_TC6 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015978](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L359) | BR10_TS17_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015985](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L365) | BR10_TS18_TC6 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015986](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L366) | BR10_TS18_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015993](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L372) | BR10_TS19_TC6 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015994](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L373) | BR10_TS19_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015997](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L375) | BR10_TS20_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-016002](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L379) | BR10_TS21_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-016006](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L382) | BR10_TS22_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-016009](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L384) | BR10_TS23_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-016012](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L386) | BR10_TS24_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-016015](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L388) | BR10_TS25_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |

</details>

<a id="p8"></a>

### 8. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 22 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 5](STAR_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-015763** (BR10_TS6_TC6) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 166](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L166)) |
| **Test data** | **step 1: [TD-TC-015763.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015763.json)** |
| **Where is the issue** | step 1, [TD-TC-015763.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015763.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-015763.json`):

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

**Note:** the AI review checked this same validator finding on TC-015761 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-015761.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a STAR Debit test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 21 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015764](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L167) | BR10_TS6_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved |
| [TC-015765](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L168) | BR10_TS6_TC8 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-015766](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L169) | BR10_TS6_TC9 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-015767](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L170) | BR10_TS6_TC10 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-015769](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L171) | BR10_TS6_TC11 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-015770](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L172) | BR10_TS6_TC12 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-015771](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L173) | BR10_TS6_TC13 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-015772](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L174) | BR10_TS6_TC14 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-015780](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L180) | BR10_TS6_TC20 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-015781](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L181) | BR10_TS6_TC21 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-015782](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L182) | BR10_TS6_TC22 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-015783](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L183) | BR10_TS6_TC23 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015786](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L186) | BR10_TS6_TC26 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015787](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L187) | BR10_TS6_TC27 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015788](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L188) | BR10_TS6_TC28 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015789](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L189) | BR10_TS6_TC29 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-015790](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L190) | BR10_TS6_TC30 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015791](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L191) | BR10_TS6_TC31 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-015792](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L192) | BR10_TS6_TC32 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'Settlement Type identifies disposition of transaction'] |
| [TC-015796](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L193) | BR10_TS6_TC33 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-015797](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L194) | BR10_TS6_TC34 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (no match), result returned → approved |

</details>

<a id="p9"></a>

### 9. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 152 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 13](STAR_Debit_Defect_Demo_Sheet.md#d13)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-015597** (BR10_TS1_TC26) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved ([test case line 24](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L24)) |
| **Test data** | step 1: [TD-TC-015597.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015597.step1.purchase.json) · step 2: [TD-TC-015597.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015597.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 24](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L24)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-015574 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-015574.step1.purchase.json, TD-TC-015574.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 151 test cases with the same defect (ids only - click to open)</summary>

TC-015598 (BR10_TS1_TC27), TC-015599 (BR10_TS1_TC28), TC-015601 (BR10_TS1_TC30), TC-015602 (BR10_TS1_TC31), TC-015603 (BR10_TS1_TC32), TC-015604 (BR10_TS1_TC33), TC-015617 (BR10_TS1_TC45), TC-015641 (BR10_TS2_TC25), TC-015642 (BR10_TS2_TC26), TC-015643 (BR10_TS2_TC27), TC-015645 (BR10_TS2_TC29), TC-015646 (BR10_TS2_TC30), TC-015647 (BR10_TS2_TC31), TC-015648 (BR10_TS2_TC32), TC-015677 (BR10_TS3_TC18), TC-015678 (BR10_TS3_TC19), TC-015679 (BR10_TS3_TC20), TC-015681 (BR10_TS3_TC22), TC-015682 (BR10_TS3_TC23), TC-015683 (BR10_TS3_TC24), TC-015684 (BR10_TS3_TC25), TC-015712 (BR10_TS4_TC18), TC-015713 (BR10_TS4_TC19), TC-015714 (BR10_TS4_TC20), TC-015716 (BR10_TS4_TC22), TC-015717 (BR10_TS4_TC23), TC-015718 (BR10_TS4_TC24), TC-015719 (BR10_TS4_TC25), TC-015747 (BR10_TS5_TC18), TC-015748 (BR10_TS5_TC19), TC-015749 (BR10_TS5_TC20), TC-015751 (BR10_TS5_TC22), TC-015752 (BR10_TS5_TC23), TC-015753 (BR10_TS5_TC24), TC-015754 (BR10_TS5_TC25), TC-015782 (BR10_TS6_TC22), TC-015783 (BR10_TS6_TC23), TC-015784 (BR10_TS6_TC24), TC-015786 (BR10_TS6_TC26), TC-015787 (BR10_TS6_TC27), TC-015788 (BR10_TS6_TC28), TC-015789 (BR10_TS6_TC29), TC-015819 (BR10_TS7_TC18), TC-015820 (BR10_TS7_TC19), TC-015821 (BR10_TS7_TC20), TC-015823 (BR10_TS7_TC22), TC-015824 (BR10_TS7_TC23), TC-015825 (BR10_TS7_TC24), TC-015826 (BR10_TS7_TC25), TC-015833 (BR10_TS8_TC2), TC-015840 (BR10_TS8_TC9), TC-015842 (BR10_TS8_TC11), TC-015843 (BR10_TS8_TC12), TC-015848 (BR10_TS8_TC17), TC-015849 (BR10_TS8_TC18), TC-015861 (BR10_TS9_TC6), TC-015863 (BR10_TS9_TC8), TC-015864 (BR10_TS9_TC9), TC-015869 (BR10_TS9_TC14), TC-015870 (BR10_TS9_TC15), TC-015881 (BR10_TS10_TC6), TC-015883 (BR10_TS10_TC8), TC-015884 (BR10_TS10_TC9), TC-015887 (BR10_TS10_TC12), TC-015888 (BR10_TS10_TC13), TC-015898 (BR10_TS11_TC6), TC-015900 (BR10_TS11_TC8), TC-015901 (BR10_TS11_TC9), TC-015904 (BR10_TS11_TC12), TC-015905 (BR10_TS11_TC13), TC-015915 (BR10_TS12_TC6), TC-015917 (BR10_TS12_TC8), TC-015918 (BR10_TS12_TC9), TC-015921 (BR10_TS12_TC12), TC-015922 (BR10_TS12_TC13), TC-015932 (BR10_TS13_TC6), TC-015934 (BR10_TS13_TC8), TC-015935 (BR10_TS13_TC9), TC-015938 (BR10_TS13_TC12), TC-015939 (BR10_TS13_TC13), TC-015944 (BR10_TS14_TC2), TC-015945 (BR10_TS14_TC3), TC-015946 (BR10_TS14_TC4), TC-015947 (BR10_TS14_TC5), TC-015948 (BR10_TS14_TC6), TC-015949 (BR10_TS14_TC7), TC-015950 (BR10_TS14_TC8), TC-015951 (BR10_TS14_TC9), TC-015952 (BR10_TS14_TC10), TC-015955 (BR10_TS15_TC3), TC-015956 (BR10_TS15_TC4), TC-015957 (BR10_TS15_TC5), TC-015958 (BR10_TS15_TC6), TC-015959 (BR10_TS15_TC7), TC-015960 (BR10_TS15_TC8), TC-015961 (BR10_TS15_TC9), TC-015962 (BR10_TS15_TC10), TC-015964 (BR10_TS16_TC1), TC-015965 (BR10_TS16_TC2), TC-015966 (BR10_TS16_TC3), TC-015967 (BR10_TS16_TC4), TC-015968 (BR10_TS16_TC5), TC-015969 (BR10_TS16_TC6), TC-015970 (BR10_TS16_TC7), TC-015972 (BR10_TS17_TC1), TC-015973 (BR10_TS17_TC2), TC-015974 (BR10_TS17_TC3), TC-015975 (BR10_TS17_TC4), TC-015976 (BR10_TS17_TC5), TC-015977 (BR10_TS17_TC6), TC-015978 (BR10_TS17_TC7), TC-015980 (BR10_TS18_TC1), TC-015981 (BR10_TS18_TC2), TC-015982 (BR10_TS18_TC3), TC-015983 (BR10_TS18_TC4), TC-015984 (BR10_TS18_TC5), TC-015985 (BR10_TS18_TC6), TC-015986 (BR10_TS18_TC7), TC-015988 (BR10_TS19_TC1), TC-015989 (BR10_TS19_TC2), TC-015990 (BR10_TS19_TC3), TC-015991 (BR10_TS19_TC4), TC-015992 (BR10_TS19_TC5), TC-015993 (BR10_TS19_TC6), TC-015994 (BR10_TS19_TC7), TC-015996 (BR10_TS20_TC1), TC-015997 (BR10_TS20_TC2), TC-015998 (BR10_TS20_TC3), TC-016001 (BR10_TS21_TC3), TC-016002 (BR10_TS21_TC4), TC-016003 (BR10_TS21_TC5), TC-016005 (BR10_TS22_TC1), TC-016006 (BR10_TS22_TC2), TC-016008 (BR10_TS23_TC1), TC-016009 (BR10_TS23_TC2), TC-016011 (BR10_TS24_TC1), TC-016012 (BR10_TS24_TC2), TC-016014 (BR10_TS25_TC1), TC-016015 (BR10_TS25_TC2), TC-016030 (BR10_TS110_TC2), TC-016033 (BR10_TS111_TC3), TC-016036 (BR10_TS112_TC2), TC-016038 (BR10_TS113_TC2), TC-016040 (BR10_TS114_TC2), TC-016042 (BR10_TS115_TC2), TC-016055 (BR10_TS122_TC1), TC-016056 (BR10_TS123_TC1), TC-016057 (BR10_TS124_TC1), TC-016058 (BR10_TS125_TC1), TC-016059 (BR10_TS126_TC1), TC-016060 (BR10_TS127_TC1)

</details>

<a id="p10"></a>

### 10. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 36 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 15](STAR_Debit_Defect_Demo_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-015576** (BR10_TS1_TC5) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 3](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L3)) |
| **Test data** | step 1: [TD-TC-015576.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015576.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 3](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L3)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 35 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015583](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L10) | BR10_TS1_TC12 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-015584](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L11) | BR10_TS1_TC13 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-015595](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L22) | BR10_TS1_TC24 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-015619](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L45) | BR10_TS2_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-015626](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L52) | BR10_TS2_TC10 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-015627](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L53) | BR10_TS2_TC11 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-015638](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L64) | BR10_TS2_TC22 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-015656](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L81) | BR10_TS3_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-015664](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L87) | BR10_TS3_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-015675](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L96) | BR10_TS3_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-015691](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L109) | BR10_TS4_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-015699](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L115) | BR10_TS4_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-015710](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L124) | BR10_TS4_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-015726](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L137) | BR10_TS5_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-015734](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L143) | BR10_TS5_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-015745](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L152) | BR10_TS5_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-015761](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L165) | BR10_TS6_TC5 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-015769](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L171) | BR10_TS6_TC11 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-015780](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L180) | BR10_TS6_TC20 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-015798](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L195) | BR10_TS7_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-015806](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L201) | BR10_TS7_TC7 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-015817](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L210) | BR10_TS7_TC16 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-016067](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433) | BR10_TS6_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined |
| [TC-016068](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L434) | BR10_TS21_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-016069](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435) | BR10_TS6_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined |
| [TC-016070](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L436) | BR10_TS21_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |
| [TC-016071](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L437) | BR10_TS6_TC3 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Partial Approval Indicator omitted → declined |
| [TC-016072](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L438) | BR10_TS1_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Partial Approval Indicator value not in its documented valid values → declined |
| [TC-016073](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L439) | BR10_TS15_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-016075](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L441) | BR10_TS6_TC4 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Terminal Identifier omitted → declined |
| [TC-016076](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L442) | BR10_TS15_TC2 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-016077](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L443) | BR10_TS14_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-016078](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L444) | BR10_TS8_TC1 | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-016079](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L445) | BR10_TS111_TC1 | BUYPASS ATL105 STAR Debit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-016080](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L446) | BR10_TS117_TC1 | BUYPASS ATL105 STAR Debit SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |

</details>

<a id="p11"></a>

### 11. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [STAR_Debit_Defect_Demo_Sheet.md - Defect 15](STAR_Debit_Defect_Demo_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-016081** (BR10_TS1_TC2) - BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 447](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L447)) |
| **Test data** | step 1: [TD-TC-016081.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016081.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 447](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L447)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `star_debit:main:20261130-171110-313cc6` (validated 2026-11-30T17:11, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (99 test cases), 6 kinds of value awaited from the client or at run time (446 test cases), 7 findings the AI review checked and rejected (7 test cases), 365 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [STAR_Debit_Defect_Demo_Sheet.md](STAR_Debit_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key star_debit:main:20261130-171110-313cc6`
