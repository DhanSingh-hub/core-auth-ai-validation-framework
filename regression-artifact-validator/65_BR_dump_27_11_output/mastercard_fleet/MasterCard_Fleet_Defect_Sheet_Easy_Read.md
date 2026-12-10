# MasterCard Fleet run 65BR-27-11 - defects explained simply

This is the easy-read version of [MasterCard_Fleet_Defect_Demo_Sheet.md](MasterCard_Fleet_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `mastercard_fleet`, main part, 559 test cases · run key `mastercard_fleet:main:20261130-170734-afc341` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**18 defects** in 557 test cases of the 559 test cases of this part · priority High 13 · Medium 1 · Low 4

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-013881 | 1 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-013643 | 16 | confirmed |
| 3 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p3) | High | TC-013595 | 1 | confirmed |
| 4 | [Positive boundary test: the value is not at the documented limit or is not a valid value](#p4) | High | TC-013890 | 1 | confirmed |
| 5 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p5) | High | TC-013509 | 44 | not reviewed - the same finding was sent to BUYPASS / SME on TC-013508 |
| 6 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-013362 | 140 | not reviewed - the same finding was rejected on TC-013361 |
| 7 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p7) | High | TC-013881 | 1 | not reviewed |
| 8 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p8) | High | TC-013882 | 1 | not reviewed |
| 9 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p9) | High | TC-013903 | 1 | not reviewed - the same finding was sent to BUYPASS / SME on TC-013902 |
| 10 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p10) | High | TC-013876 | 2 | not reviewed - the same finding was sent to BUYPASS / SME on TC-013460 |
| 11 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-013350 | 413 | not reviewed - the same finding was rejected on TC-013349 |
| 12 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p12) | High | TC-013415 | 31 | not reviewed - the same finding was rejected on TC-013377 |
| 13 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p13) | High | TC-013461 | 4 | not reviewed |
| 14 | [Expected Response Code not stated for a step, or several codes accepted](#p14) | Medium | TC-013369 | 114 | not reviewed - the same finding was sent to BUYPASS / SME on TC-013461 |
| 15 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p15) | Low | TC-013349 | 55 | not reviewed |
| 16 | [The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p16) | Low | TC-013431 | 6 | not reviewed |
| 17 | [The quote cited for p.627 is not in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p17) | Low | TC-013422 | 2 | not reviewed |
| 18 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p18) | Low | TC-013899 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 2](MasterCard_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-013881** (BR4_TS7_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505)) |
| **Test data** | **step 1: [TD-TC-013881.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json)** |
| **Where is the issue** | step 1, [TD-TC-013881.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P3 (TABLE_030_MISSING, not in the worklist): opened TD-TC-013881.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.590 requires it') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-013881.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
// line 58 - actual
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

Only this test case has this defect.

<a id="p2"></a>

### 2. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 16 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 4](MasterCard_Fleet_Defect_Demo_Sheet.md#d4)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-013643** (BR4_TS9_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 269](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269)) |
| **Test data** | step 1: [TD-TC-013643.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json) · step 2: [TD-TC-013643.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json) · **step 3: [TD-TC-013643.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-013643.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C4: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-013643.step3.totals.json`):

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

<details><summary>The other 15 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-013644](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L270) | BR4_TS9_TC15 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013659](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) | BR4_TS10_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013660](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L286) | BR4_TS10_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013675](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L301) | BR4_TS11_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013676](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L302) | BR4_TS11_TC14 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013688](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L314) | BR4_TS12_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013689](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L315) | BR4_TS12_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013701](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L327) | BR4_TS13_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013702](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L328) | BR4_TS13_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013714](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L340) | BR4_TS14_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013715](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L341) | BR4_TS14_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013727](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L353) | BR4_TS15_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013728](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L354) | BR4_TS15_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013740](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L366) | BR4_TS16_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013741](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L367) | BR4_TS16_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 7](MasterCard_Fleet_Defect_Demo_Sheet.md#d7)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-013595** (BR4_TS7_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved ([test case line 225](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L225)) |
| **Test data** | **step 1: [TD-TC-013595.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json)** |
| **Where is the issue** | step 1, [TD-TC-013595.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 056` |
| **Expected** | Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P13 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-013595.json and its sidecar. Entry mode 10 and Table 032/08=C identify a subsequent credential-on-file transaction, but Table 049 does not carry the required Transaction Initiation Indicator. |

**The test data lines - actual, then expected** (`TD-TC-013595.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
// line 58 - actual
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-11: Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568)
- **ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583)
- **ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **VARINFO-RULE-098** (compendium p.260) [AI review]: "All subsequent COF txns → 049/02 present (M or C)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=260)
- **VARINFO-RULE-098** (compendium p.260): "All subsequent COF txns → 049/02 present (M or C) pI-40" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=260)

Only this test case has this defect.

<a id="p4"></a>

### 4. Positive boundary test: the value is not at the documented limit or is not a valid value

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / X_BOUNDARY_NOT_AT_LIMIT · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 8](MasterCard_Fleet_Defect_Demo_Sheet.md#d8)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-013890** (BR4_TS178_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Vehicle Number exactly at its documented maximum length (10 bytes) is accepted → approved ([test case line 511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511)) |
| **Test data** | **step 1: [TD-TC-013890.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json)** |
| **Where is the issue** | step 1, [TD-TC-013890.json line 31](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L31) → Fleet Data Segment (Segment 101) → `VehicleNumber` - this is Element 108 of ATL105 |
| **Actual** | `0042` |
| **Expected** | A valid Vehicle Number of exactly 10 characters, or drop the test if no such value can be approved. |
| **What is the issue** | The test is meant to send Vehicle Number at exactly 10 characters, but '0042' has 4, so the boundary is not tested. |
| **AI review** | **CONFIRMED** (high): Worklist main C8: Opened TD-TC-013890.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 10, but the file sends 4 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. |

**The test data lines - actual, then expected** (`TD-TC-013890.json`):

```jsonc
// line 31 - actual
"VehicleNumber": "0042",
// expected
"VehicleNumber": "0042",  // D-15: A valid Vehicle Number of exactly 10 characters, or drop the test if no such value can be approved.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.414** (printed 13-81): definition of Element 108 Vehicle Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=414)
- **Compendium p.86**: Element 108 Vehicle Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=86)

Only this test case has this defect.

<a id="p5"></a>

### 5. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 44 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 1](MasterCard_Fleet_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-013509** (BR4_TS5_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 150](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L150)) |
| **Test data** | step 1: [TD-TC-013509.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013509.step1.purchase.json) · **step 2: [TD-TC-013509.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013509.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-013509.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013509.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0728` |
| **Expected** | `CardDiscretionaryBlockData` = `2807` - the expiry as YYMM (the original's MMYY `0728` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0728' (July 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2807'; the file repeats '0728', which read as YYMM is month '28' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-013509.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0728",
// expected
"CardDiscretionaryBlockData": "2807",  // INFO: the wire message sends AccountNumber '=' this value: 5533445830407690=0728; D-16: expiry as YYMM - the original's MMYY 0728 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-013508 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-013508.step1.purchase.json and TD-TC-013508.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0927) and repeats 0927, which read in the storage format YYMM is month 27 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to MasterCard Fleet. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 43 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-013510](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L151) | BR4_TS5_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L152) | BR4_TS5_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013516](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L156) | BR4_TS5_TC17 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-013517](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L157) | BR4_TS5_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L158) | BR4_TS5_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013519](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L159) | BR4_TS5_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013520](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L160) | BR4_TS5_TC21 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L161) | BR4_TS5_TC22 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L162) | BR4_TS5_TC23 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013523](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L163) | BR4_TS5_TC24 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013542](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L178) | BR4_TS6_TC9 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013543](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L179) | BR4_TS6_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013544](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L180) | BR4_TS6_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013545](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L181) | BR4_TS6_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013550](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L185) | BR4_TS6_TC16 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-013551](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L186) | BR4_TS6_TC17 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013552](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L187) | BR4_TS6_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013553](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L188) | BR4_TS6_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013554](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L189) | BR4_TS6_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013555](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L190) | BR4_TS6_TC21 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013556](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L191) | BR4_TS6_TC22 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013557](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L192) | BR4_TS6_TC23 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013565](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L199) | BR4_TS7_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (Purchase Reversal with Suspected Fraud Reversal Indicator Information) → approved |
| [TC-013577](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L208) | BR4_TS7_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013578](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L209) | BR4_TS7_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013579](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L210) | BR4_TS7_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013580](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L211) | BR4_TS7_TC14 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013583](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L214) | BR4_TS7_TC17 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-013584](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L215) | BR4_TS7_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013585](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L216) | BR4_TS7_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013586](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L217) | BR4_TS7_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013587](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L218) | BR4_TS7_TC21 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013588](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L219) | BR4_TS7_TC22 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013589](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L220) | BR4_TS7_TC23 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013590](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L221) | BR4_TS7_TC24 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013697](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L323) | BR4_TS13_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013698](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L324) | BR4_TS13_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013710](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L336) | BR4_TS14_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013711](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L337) | BR4_TS14_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013723](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L349) | BR4_TS15_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013724](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L350) | BR4_TS15_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013791](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L416) | BR4_TS156_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013794](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L419) | BR4_TS157_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p6"></a>

### 6. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 140 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 2](MasterCard_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-013362** (BR4_TS1_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L14)) |
| **Test data** | **step 1: [TD-TC-013362.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013362.step1.purchase.json)** · **step 2: [TD-TC-013362.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013362.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-013362.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013362.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0080` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| **What is the issue** | '0080' has Card Type '080', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-013362.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-013361 and rejected it (high confidence): Worklist main C2: Opened TD-TC-013361.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a MasterCard Fleet test and Appendix E-2b lists 080 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 139 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-013363](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L15) | BR4_TS1_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013364](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L16) | BR4_TS1_TC21 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013371](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L23) | BR4_TS1_TC28 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013372](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L24) | BR4_TS1_TC29 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013398](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L50) | BR4_TS2_TC15 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013399](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L51) | BR4_TS2_TC16 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013400](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L52) | BR4_TS2_TC17 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013401](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L53) | BR4_TS2_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013409](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L61) | BR4_TS2_TC26 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013410](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L62) | BR4_TS2_TC27 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013435](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L84) | BR4_TS3_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013436](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L85) | BR4_TS3_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013437](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L86) | BR4_TS3_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013438](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L87) | BR4_TS3_TC14 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013445](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L93) | BR4_TS3_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013446](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L94) | BR4_TS3_TC21 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013459](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L107) | BR4_TS3_TC34 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-013460](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108) | BR4_TS3_TC35 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-013462](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L110) | BR4_TS3_TC37 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-013475](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L120) | BR4_TS4_TC9 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013476](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L121) | BR4_TS4_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013477](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L122) | BR4_TS4_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013478](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L123) | BR4_TS4_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013485](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L129) | BR4_TS4_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013486](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L130) | BR4_TS4_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013508](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149) | BR4_TS5_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013509](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L150) | BR4_TS5_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013510](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L151) | BR4_TS5_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013511](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L152) | BR4_TS5_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L158) | BR4_TS5_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013519](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L159) | BR4_TS5_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013542](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L178) | BR4_TS6_TC9 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013543](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L179) | BR4_TS6_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013544](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L180) | BR4_TS6_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013545](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L181) | BR4_TS6_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013552](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L187) | BR4_TS6_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013553](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L188) | BR4_TS6_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013577](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L208) | BR4_TS7_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013578](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L209) | BR4_TS7_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013579](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L210) | BR4_TS7_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013580](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L211) | BR4_TS7_TC14 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013585](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L216) | BR4_TS7_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013586](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L217) | BR4_TS7_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013610](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L237) | BR4_TS8_TC9 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013611](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L238) | BR4_TS8_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013612](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L239) | BR4_TS8_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-013613](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L240) | BR4_TS8_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013620](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L246) | BR4_TS8_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013621](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L247) | BR4_TS8_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-013634](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L260) | BR4_TS9_TC5 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-013635](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L261) | BR4_TS9_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013646](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L272) | BR4_TS9_TC17 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-013647](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L273) | BR4_TS9_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined |
| [TC-013650](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L276) | BR4_TS10_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-013651](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L277) | BR4_TS10_TC4 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013662](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L288) | BR4_TS10_TC15 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-013663](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L289) | BR4_TS10_TC16 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined |
| [TC-013668](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L294) | BR4_TS11_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-013669](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L295) | BR4_TS11_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013677](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L303) | BR4_TS11_TC15 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-013678](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L304) | BR4_TS11_TC16 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-013681](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L307) | BR4_TS12_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-013682](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L308) | BR4_TS12_TC4 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013690](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L316) | BR4_TS12_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-013691](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L317) | BR4_TS12_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-013694](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L320) | BR4_TS13_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-013695](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L321) | BR4_TS13_TC4 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013703](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L329) | BR4_TS13_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-013704](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L330) | BR4_TS13_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-013707](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L333) | BR4_TS14_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-013708](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L334) | BR4_TS14_TC4 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013716](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L342) | BR4_TS14_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-013717](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L343) | BR4_TS14_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-013720](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L346) | BR4_TS15_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-013721](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L347) | BR4_TS15_TC4 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013729](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L355) | BR4_TS15_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-013730](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L356) | BR4_TS15_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-013733](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L359) | BR4_TS16_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-013734](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L360) | BR4_TS16_TC4 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013742](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L368) | BR4_TS16_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-013743](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L369) | BR4_TS16_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-013747](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L373) | BR4_TS17_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined |
| [TC-013751](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L377) | BR4_TS18_TC5 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined |
| [TC-013754](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L380) | BR4_TS19_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-013757](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L383) | BR4_TS20_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-013760](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L386) | BR4_TS21_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-013763](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L389) | BR4_TS22_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-013766](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L392) | BR4_TS23_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-013769](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L395) | BR4_TS24_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-013778](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L404) | BR4_TS152_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013779](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L405) | BR4_TS152_TC4 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined |
| [TC-013781](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L407) | BR4_TS153_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013782](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L408) | BR4_TS153_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined |
| [TC-013785](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L410) | BR4_TS154_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013786](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L411) | BR4_TS154_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-013788](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L413) | BR4_TS155_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013789](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L414) | BR4_TS155_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-013791](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L416) | BR4_TS156_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013792](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L417) | BR4_TS156_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-013794](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L419) | BR4_TS157_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013795](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L420) | BR4_TS157_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-013797](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L422) | BR4_TS158_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013798](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L423) | BR4_TS158_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-013801](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L426) | BR4_TS159_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Authorization Only (card issuer declines) → declined |
| [TC-013804](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L429) | BR4_TS160_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Authorization Only (card issuer declines) → declined |
| [TC-013807](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L432) | BR4_TS161_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-013810](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L435) | BR4_TS162_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-013813](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L438) | BR4_TS163_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-013816](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L441) | BR4_TS164_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-013819](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L444) | BR4_TS165_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-013828](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L453) | BR4_TS173_TC4 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (card issuer declines) → declined |
| [TC-013830](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L455) | BR4_TS174_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture (card issuer declines) → declined |
| [TC-013833](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L457) | BR4_TS175_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-013835](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L459) | BR4_TS176_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-013837](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L461) | BR4_TS177_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-013845](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L469) | BR4_TS178_TC11 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only (card issuer declines) → declined |
| [TC-013853](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L477) | BR4_TS179_TC9 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only (card issuer declines) → declined |
| [TC-013861](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L485) | BR4_TS180_TC8 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-013867](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L491) | BR4_TS181_TC6 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-013873](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L497) | BR4_TS182_TC6 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-013876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L500) | BR4_TS1_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-013877](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L501) | BR4_TS5_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Required field Sequence Number omitted → declined |
| [TC-013878](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L502) | BR4_TS1_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-013879](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L503) | BR4_TS9_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only Customer Data one byte over its documented maximum length (12) → declined |
| [TC-013880](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L504) | BR4_TS17_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Product Amount sent empty → declined |
| [TC-013881](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) | BR4_TS7_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-013882](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) | BR4_TS11_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined |
| [TC-013883](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L507) | BR4_TS17_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-013884](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L508) | BR4_TS17_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-013886](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L509) | BR4_TS173_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Product Amount contains a character outside its character type (N) → declined |
| [TC-013889](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L510) | BR4_TS173_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Vehicle Number one byte over its documented maximum length (10) → declined |
| [TC-013896](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L515) | BR4_TS178_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-013897](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L516) | BR4_TS152_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Customer Data contains a character outside its character type (AN) → declined |
| [TC-013899](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L518) | BR4_TS1_TC5 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |
| [TC-013900](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L519) | BR4_TS2_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture CA Public Key File Checksum one byte over its documented maximum length (25) → declined |
| [TC-013901](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L520) | BR4_TS2_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-013902](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) | BR4_TS1_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined |
| [TC-013903](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) | BR4_TS18_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined |
| [TC-013904](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L523) | BR4_TS9_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined |

</details>

<a id="p7"></a>

### 7. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 2](MasterCard_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-013881** (BR4_TS7_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 505](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505)) |
| **Test data** | **step 1: [TD-TC-013881.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json)** |
| **Where is the issue** | step 1, [TD-TC-013881.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-013881.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
// line 58 - actual
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-09: Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.; D-09: Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-t
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568)
- **ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583)
- **ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)

Only this test case has this defect.

<a id="p8"></a>

### 8. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 2](MasterCard_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-013882** (BR4_TS11_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined ([test case line 506](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506)) |
| **Test data** | **step 1: [TD-TC-013882.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json)** |
| **Where is the issue** | step 1, [TD-TC-013882.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-013882.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)

Only this test case has this defect.

<a id="p9"></a>

### 9. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 3](MasterCard_Fleet_Defect_Demo_Sheet.md#d3)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-013903** (BR4_TS18_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined ([test case line 522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522)) |
| **Test data** | **step 1: [TD-TC-013903.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json)** |
| **Where is the issue** | step 1, [TD-TC-013903.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0832` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '0832' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-013903.json`):

```jsonc
// line 7 - actual
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// line 15 - actual
"CardDiscretionaryBlockData": "0832",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 3208 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3208 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

Only this test case has this defect.

<a id="p10"></a>

### 10. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 5](MasterCard_Fleet_Defect_Demo_Sheet.md#d5)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-013876** (BR4_TS1_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 500](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L500)) |
| **Test data** | step 1: [TD-TC-013876.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013876.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 500](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L500)) → `test_objective` |
| **Actual** | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

**Note:** the AI review checked this same validator finding on TC-013460 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C5: Opened TD-TC-013460.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of MasterCard Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-013881](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) | BR4_TS7_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p11"></a>

### 11. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 413 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 7](MasterCard_Fleet_Defect_Demo_Sheet.md#d7)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-013350** (BR4_TS1_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-013350.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013350.json)** |
| **Where is the issue** | step 1, [TD-TC-013350.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013350.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0080` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| **What is the issue** | '0080' has Card Type '080', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-013350.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-013349 and rejected it (high confidence): Worklist main C7: Opened TD-TC-013349.json. The validator expects card type 020 (Credit) on every request, but this is a MasterCard Fleet test and Appendix E-2b lists 080 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 412 test cases with the same defect (ids only - click to open)</summary>

TC-013351 (BR4_TS1_TC8), TC-013352 (BR4_TS1_TC9), TC-013353 (BR4_TS1_TC10), TC-013354 (BR4_TS1_TC11), TC-013355 (BR4_TS1_TC12), TC-013356 (BR4_TS1_TC13), TC-013357 (BR4_TS1_TC14), TC-013358 (BR4_TS1_TC15), TC-013359 (BR4_TS1_TC16), TC-013360 (BR4_TS1_TC17), TC-013365 (BR4_TS1_TC22), TC-013366 (BR4_TS1_TC23), TC-013367 (BR4_TS1_TC24), TC-013368 (BR4_TS1_TC25), TC-013369 (BR4_TS1_TC26), TC-013370 (BR4_TS1_TC27), TC-013373 (BR4_TS1_TC30), TC-013374 (BR4_TS1_TC31), TC-013375 (BR4_TS1_TC32), TC-013376 (BR4_TS1_TC33), TC-013377 (BR4_TS1_TC34), TC-013378 (BR4_TS1_TC35), TC-013379 (BR4_TS1_TC36), TC-013380 (BR4_TS1_TC37), TC-013381 (BR4_TS1_TC38), TC-013382 (BR4_TS1_TC39), TC-013383 (BR4_TS1_TC40), TC-013384 (BR4_TS1_TC41), TC-013385 (BR4_TS1_TC42), TC-013386 (BR4_TS2_TC3), TC-013387 (BR4_TS2_TC4), TC-013388 (BR4_TS2_TC5), TC-013389 (BR4_TS2_TC6), TC-013390 (BR4_TS2_TC7), TC-013391 (BR4_TS2_TC8), TC-013392 (BR4_TS2_TC9), TC-013393 (BR4_TS2_TC10), TC-013394 (BR4_TS2_TC11), TC-013395 (BR4_TS2_TC12), TC-013396 (BR4_TS2_TC13), TC-013397 (BR4_TS2_TC14), TC-013402 (BR4_TS2_TC19), TC-013403 (BR4_TS2_TC20), TC-013404 (BR4_TS2_TC21), TC-013405 (BR4_TS2_TC22), TC-013406 (BR4_TS2_TC23), TC-013407 (BR4_TS2_TC24), TC-013408 (BR4_TS2_TC25), TC-013411 (BR4_TS2_TC28), TC-013412 (BR4_TS2_TC29), TC-013413 (BR4_TS2_TC30), TC-013414 (BR4_TS2_TC31), TC-013415 (BR4_TS2_TC32), TC-013416 (BR4_TS2_TC33), TC-013417 (BR4_TS2_TC34), TC-013418 (BR4_TS2_TC35), TC-013419 (BR4_TS2_TC36), TC-013420 (BR4_TS2_TC37), TC-013421 (BR4_TS2_TC38), TC-013422 (BR4_TS3_TC1), TC-013423 (BR4_TS3_TC2), TC-013424 (BR4_TS3_TC3), TC-013425 (BR4_TS3_TC4), TC-013426 (BR4_TS3_TC5), TC-013427 (BR4_TS3_TC6), TC-013429 (BR4_TS3_TC7), TC-013430 (BR4_TS3_TC8), TC-013431 (BR4_TS3_TC9), TC-013432 (BR4_TS3_TC10), TC-013439 (BR4_TS3_TC15), TC-013441 (BR4_TS3_TC16), TC-013442 (BR4_TS3_TC17), TC-013443 (BR4_TS3_TC18), TC-013444 (BR4_TS3_TC19), TC-013447 (BR4_TS3_TC22), TC-013448 (BR4_TS3_TC23), TC-013449 (BR4_TS3_TC24), TC-013450 (BR4_TS3_TC25), TC-013451 (BR4_TS3_TC26), TC-013452 (BR4_TS3_TC27), TC-013453 (BR4_TS3_TC28), TC-013454 (BR4_TS3_TC29), TC-013455 (BR4_TS3_TC30), TC-013456 (BR4_TS3_TC31), TC-013457 (BR4_TS3_TC32), TC-013458 (BR4_TS3_TC33), TC-013461 (BR4_TS3_TC36), TC-013463 (BR4_TS3_TC38), TC-013464 (BR4_TS4_TC1), TC-013465 (BR4_TS4_TC2), TC-013466 (BR4_TS4_TC3), TC-013467 (BR4_TS4_TC4), TC-013469 (BR4_TS4_TC5), TC-013470 (BR4_TS4_TC6), TC-013471 (BR4_TS4_TC7), TC-013472 (BR4_TS4_TC8), TC-013479 (BR4_TS4_TC13), TC-013481 (BR4_TS4_TC14), TC-013482 (BR4_TS4_TC15), TC-013483 (BR4_TS4_TC16), TC-013484 (BR4_TS4_TC17), TC-013487 (BR4_TS4_TC20), TC-013488 (BR4_TS4_TC21), TC-013489 (BR4_TS4_TC22), TC-013490 (BR4_TS4_TC23), TC-013491 (BR4_TS4_TC24), TC-013492 (BR4_TS4_TC25), TC-013493 (BR4_TS4_TC26), TC-013494 (BR4_TS4_TC27), TC-013495 (BR4_TS4_TC28), TC-013496 (BR4_TS4_TC29), TC-013497 (BR4_TS5_TC2), TC-013498 (BR4_TS5_TC3), TC-013499 (BR4_TS5_TC4), TC-013500 (BR4_TS5_TC5), TC-013502 (BR4_TS5_TC6), TC-013503 (BR4_TS5_TC7), TC-013504 (BR4_TS5_TC8), TC-013505 (BR4_TS5_TC9), TC-013512 (BR4_TS5_TC14), TC-013514 (BR4_TS5_TC15), TC-013515 (BR4_TS5_TC16), TC-013516 (BR4_TS5_TC17), TC-013517 (BR4_TS5_TC18), TC-013520 (BR4_TS5_TC21), TC-013521 (BR4_TS5_TC22), TC-013522 (BR4_TS5_TC23), TC-013523 (BR4_TS5_TC24), TC-013524 (BR4_TS5_TC25), TC-013525 (BR4_TS5_TC26), TC-013526 (BR4_TS5_TC27), TC-013527 (BR4_TS5_TC28), TC-013528 (BR4_TS5_TC29), TC-013529 (BR4_TS5_TC30), TC-013531 (BR4_TS6_TC1), TC-013532 (BR4_TS6_TC2), TC-013533 (BR4_TS6_TC3), TC-013534 (BR4_TS6_TC4), TC-013536 (BR4_TS6_TC5), TC-013537 (BR4_TS6_TC6), TC-013538 (BR4_TS6_TC7), TC-013539 (BR4_TS6_TC8), TC-013546 (BR4_TS6_TC13), TC-013548 (BR4_TS6_TC14), TC-013549 (BR4_TS6_TC15), TC-013550 (BR4_TS6_TC16), TC-013551 (BR4_TS6_TC17), TC-013554 (BR4_TS6_TC20), TC-013555 (BR4_TS6_TC21), TC-013556 (BR4_TS6_TC22), TC-013557 (BR4_TS6_TC23), TC-013558 (BR4_TS6_TC24), TC-013559 (BR4_TS6_TC25), TC-013560 (BR4_TS6_TC26), TC-013561 (BR4_TS6_TC27), TC-013562 (BR4_TS6_TC28), TC-013563 (BR4_TS6_TC29), TC-013565 (BR4_TS7_TC2), TC-013566 (BR4_TS7_TC3), TC-013567 (BR4_TS7_TC4), TC-013568 (BR4_TS7_TC5), TC-013569 (BR4_TS7_TC6), TC-013571 (BR4_TS7_TC7), TC-013572 (BR4_TS7_TC8), TC-013573 (BR4_TS7_TC9), TC-013574 (BR4_TS7_TC10), TC-013581 (BR4_TS7_TC15), TC-013582 (BR4_TS7_TC16), TC-013583 (BR4_TS7_TC17), TC-013584 (BR4_TS7_TC18), TC-013587 (BR4_TS7_TC21), TC-013588 (BR4_TS7_TC22), TC-013589 (BR4_TS7_TC23), TC-013590 (BR4_TS7_TC24), TC-013591 (BR4_TS7_TC25), TC-013592 (BR4_TS7_TC26), TC-013593 (BR4_TS7_TC27), TC-013595 (BR4_TS7_TC28), TC-013596 (BR4_TS7_TC29), TC-013597 (BR4_TS7_TC30), TC-013598 (BR4_TS7_TC31), TC-013599 (BR4_TS8_TC1), TC-013600 (BR4_TS8_TC2), TC-013601 (BR4_TS8_TC3), TC-013602 (BR4_TS8_TC4), TC-013604 (BR4_TS8_TC5), TC-013605 (BR4_TS8_TC6), TC-013606 (BR4_TS8_TC7), TC-013607 (BR4_TS8_TC8), TC-013614 (BR4_TS8_TC13), TC-013616 (BR4_TS8_TC14), TC-013617 (BR4_TS8_TC15), TC-013618 (BR4_TS8_TC16), TC-013619 (BR4_TS8_TC17), TC-013622 (BR4_TS8_TC20), TC-013623 (BR4_TS8_TC21), TC-013624 (BR4_TS8_TC22), TC-013625 (BR4_TS8_TC23), TC-013626 (BR4_TS8_TC24), TC-013627 (BR4_TS8_TC25), TC-013628 (BR4_TS8_TC26), TC-013629 (BR4_TS8_TC27), TC-013630 (BR4_TS8_TC28), TC-013631 (BR4_TS8_TC29), TC-013632 (BR4_TS9_TC3), TC-013633 (BR4_TS9_TC4), TC-013636 (BR4_TS9_TC7), TC-013637 (BR4_TS9_TC8), TC-013638 (BR4_TS9_TC9), TC-013639 (BR4_TS9_TC10), TC-013640 (BR4_TS9_TC11), TC-013641 (BR4_TS9_TC12), TC-013642 (BR4_TS9_TC13), TC-013643 (BR4_TS9_TC14), TC-013644 (BR4_TS9_TC15), TC-013645 (BR4_TS9_TC16), TC-013648 (BR4_TS10_TC1), TC-013649 (BR4_TS10_TC2), TC-013652 (BR4_TS10_TC5), TC-013653 (BR4_TS10_TC6), TC-013654 (BR4_TS10_TC7), TC-013655 (BR4_TS10_TC8), TC-013656 (BR4_TS10_TC9), TC-013657 (BR4_TS10_TC10), TC-013658 (BR4_TS10_TC11), TC-013659 (BR4_TS10_TC12), TC-013660 (BR4_TS10_TC13), TC-013661 (BR4_TS10_TC14), TC-013664 (BR4_TS11_TC2), TC-013665 (BR4_TS11_TC3), TC-013666 (BR4_TS11_TC4), TC-013667 (BR4_TS11_TC5), TC-013670 (BR4_TS11_TC8), TC-013671 (BR4_TS11_TC9), TC-013672 (BR4_TS11_TC10), TC-013673 (BR4_TS11_TC11), TC-013674 (BR4_TS11_TC12), TC-013675 (BR4_TS11_TC13), TC-013676 (BR4_TS11_TC14), TC-013679 (BR4_TS12_TC1), TC-013680 (BR4_TS12_TC2), TC-013683 (BR4_TS12_TC5), TC-013684 (BR4_TS12_TC6), TC-013685 (BR4_TS12_TC7), TC-013686 (BR4_TS12_TC8), TC-013687 (BR4_TS12_TC9), TC-013688 (BR4_TS12_TC10), TC-013689 (BR4_TS12_TC11), TC-013692 (BR4_TS13_TC1), TC-013693 (BR4_TS13_TC2), TC-013696 (BR4_TS13_TC5), TC-013697 (BR4_TS13_TC6), TC-013698 (BR4_TS13_TC7), TC-013699 (BR4_TS13_TC8), TC-013700 (BR4_TS13_TC9), TC-013701 (BR4_TS13_TC10), TC-013702 (BR4_TS13_TC11), TC-013705 (BR4_TS14_TC1), TC-013706 (BR4_TS14_TC2), TC-013709 (BR4_TS14_TC5), TC-013710 (BR4_TS14_TC6), TC-013711 (BR4_TS14_TC7), TC-013712 (BR4_TS14_TC8), TC-013713 (BR4_TS14_TC9), TC-013714 (BR4_TS14_TC10), TC-013715 (BR4_TS14_TC11), TC-013718 (BR4_TS15_TC1), TC-013719 (BR4_TS15_TC2), TC-013722 (BR4_TS15_TC5), TC-013723 (BR4_TS15_TC6), TC-013724 (BR4_TS15_TC7), TC-013725 (BR4_TS15_TC8), TC-013726 (BR4_TS15_TC9), TC-013727 (BR4_TS15_TC10), TC-013728 (BR4_TS15_TC11), TC-013731 (BR4_TS16_TC1), TC-013732 (BR4_TS16_TC2), TC-013735 (BR4_TS16_TC5), TC-013736 (BR4_TS16_TC6), TC-013737 (BR4_TS16_TC7), TC-013738 (BR4_TS16_TC8), TC-013739 (BR4_TS16_TC9), TC-013740 (BR4_TS16_TC10), TC-013741 (BR4_TS16_TC11), TC-013744 (BR4_TS17_TC4), TC-013745 (BR4_TS17_TC5), TC-013746 (BR4_TS17_TC6), TC-013748 (BR4_TS18_TC2), TC-013749 (BR4_TS18_TC3), TC-013750 (BR4_TS18_TC4), TC-013752 (BR4_TS19_TC1), TC-013753 (BR4_TS19_TC2), TC-013755 (BR4_TS20_TC1), TC-013756 (BR4_TS20_TC2), TC-013758 (BR4_TS21_TC1), TC-013759 (BR4_TS21_TC2), TC-013761 (BR4_TS22_TC1), TC-013762 (BR4_TS22_TC2), TC-013764 (BR4_TS23_TC1), TC-013765 (BR4_TS23_TC2), TC-013767 (BR4_TS24_TC1), TC-013768 (BR4_TS24_TC2), TC-013770 (BR4_TS42_TC1), TC-013771 (BR4_TS43_TC1), TC-013772 (BR4_TS44_TC1), TC-013773 (BR4_TS45_TC1), TC-013774 (BR4_TS46_TC1), TC-013775 (BR4_TS47_TC1), TC-013776 (BR4_TS48_TC1), TC-013777 (BR4_TS152_TC2), TC-013780 (BR4_TS153_TC1), TC-013783 (BR4_TS154_TC1), TC-013787 (BR4_TS155_TC1), TC-013790 (BR4_TS156_TC1), TC-013793 (BR4_TS157_TC1), TC-013796 (BR4_TS158_TC1), TC-013799 (BR4_TS159_TC1), TC-013800 (BR4_TS159_TC2), TC-013802 (BR4_TS160_TC1), TC-013803 (BR4_TS160_TC2), TC-013805 (BR4_TS161_TC1), TC-013806 (BR4_TS161_TC2), TC-013808 (BR4_TS162_TC1), TC-013809 (BR4_TS162_TC2), TC-013811 (BR4_TS163_TC1), TC-013812 (BR4_TS163_TC2), TC-013814 (BR4_TS164_TC1), TC-013815 (BR4_TS164_TC2), TC-013817 (BR4_TS165_TC1), TC-013818 (BR4_TS165_TC2), TC-013820 (BR4_TS166_TC1), TC-013821 (BR4_TS167_TC1), TC-013822 (BR4_TS168_TC1), TC-013823 (BR4_TS169_TC1), TC-013824 (BR4_TS170_TC1), TC-013825 (BR4_TS171_TC1), TC-013826 (BR4_TS172_TC1), TC-013827 (BR4_TS173_TC3), TC-013829 (BR4_TS174_TC2), TC-013831 (BR4_TS175_TC1), TC-013834 (BR4_TS176_TC1), TC-013836 (BR4_TS177_TC1), TC-013838 (BR4_TS178_TC4), TC-013839 (BR4_TS178_TC5), TC-013840 (BR4_TS178_TC6), TC-013841 (BR4_TS178_TC7), TC-013842 (BR4_TS178_TC8), TC-013843 (BR4_TS178_TC9), TC-013844 (BR4_TS178_TC10), TC-013846 (BR4_TS179_TC2), TC-013847 (BR4_TS179_TC3), TC-013848 (BR4_TS179_TC4), TC-013849 (BR4_TS179_TC5), TC-013850 (BR4_TS179_TC6), TC-013851 (BR4_TS179_TC7), TC-013852 (BR4_TS179_TC8), TC-013854 (BR4_TS180_TC1), TC-013855 (BR4_TS180_TC2), TC-013856 (BR4_TS180_TC3), TC-013857 (BR4_TS180_TC4), TC-013858 (BR4_TS180_TC5), TC-013859 (BR4_TS180_TC6), TC-013860 (BR4_TS180_TC7), TC-013862 (BR4_TS181_TC1), TC-013863 (BR4_TS181_TC2), TC-013864 (BR4_TS181_TC3), TC-013865 (BR4_TS181_TC4), TC-013866 (BR4_TS181_TC5), TC-013868 (BR4_TS182_TC1), TC-013869 (BR4_TS182_TC2), TC-013870 (BR4_TS182_TC3), TC-013871 (BR4_TS182_TC4), TC-013872 (BR4_TS182_TC5), TC-013874 (BR4_TS183_TC1), TC-013875 (BR4_TS184_TC1), TC-013890 (BR4_TS178_TC1), TC-013905 (BR4_TS35_TC1), TC-013906 (BR4_TS36_TC1), TC-013907 (BR4_TS37_TC1), TC-013908 (BR4_TS37_TC2), TC-013909 (BR4_TS37_TC3), TC-013910 (BR4_TS37_TC4), TC-013911 (BR4_TS37_TC5), TC-013912 (BR4_TS38_TC1), TC-013913 (BR4_TS39_TC1), TC-013914 (BR4_TS40_TC1), TC-013915 (BR4_TS41_TC1), TC-013916 (BR4_TS185_TC1), TC-013917 (BR4_TS186_TC1), TC-013918 (BR4_TS187_TC1), TC-013919 (BR4_TS188_TC1), TC-013920 (BR4_TS189_TC1), TC-013921 (BR4_TS190_TC1), TC-013922 (BR4_TS190_TC2), TC-013923 (BR4_TS190_TC3), TC-013924 (BR4_TS190_TC4), TC-013925 (BR4_TS190_TC5), TC-013926 (BR4_TS191_TC1), TC-013927 (BR4_TS192_TC1), TC-013928 (BR4_TS193_TC1), TC-013929 (BR4_TS194_TC1), TC-013930 (BR4_TS195_TC1), TC-013931 (BR4_TS196_TC1), TC-013932 (BR4_TS197_TC1), TC-013933 (BR4_TS197_TC2), TC-013934 (BR4_TS197_TC3), TC-013935 (BR4_TS197_TC4), TC-013936 (BR4_TS197_TC5), TC-013937 (BR4_TS198_TC1), TC-013938 (BR4_TS199_TC1), TC-013939 (BR4_TS200_TC1), TC-013940 (BR4_TS201_TC1)

</details>

<a id="p12"></a>

### 12. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 31 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 7](MasterCard_Fleet_Defect_Demo_Sheet.md#d7)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-013415** (BR4_TS2_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 67](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L67)) |
| **Test data** | step 1: [TD-TC-013415.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013415.step1.purchase.json) · **step 2: [TD-TC-013415.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013415.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-013415.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013415.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `FL  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'FL  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-013415.step2.totals.json`):

```jsonc
// line 20 - actual
"CardLabel": "FL  ",
// expected
"CardLabel": "FL  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

**Note:** the AI review checked this same validator finding on TC-013377 and rejected it (high confidence): Additional review of easy-read card P11 (FIELD_105_13, not in the worklist): opened TD-TC-013377.step1.purchase.json, TD-TC-013377.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 30 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-013451](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L99) | BR4_TS3_TC26 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013491](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L135) | BR4_TS4_TC24 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013524](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L164) | BR4_TS5_TC25 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013558](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L193) | BR4_TS6_TC24 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013591](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L222) | BR4_TS7_TC25 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013626](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L252) | BR4_TS8_TC24 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013643](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) | BR4_TS9_TC14 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013644](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L270) | BR4_TS9_TC15 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013659](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) | BR4_TS10_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013660](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L286) | BR4_TS10_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013675](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L301) | BR4_TS11_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013676](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L302) | BR4_TS11_TC14 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013688](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L314) | BR4_TS12_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013689](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L315) | BR4_TS12_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013701](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L327) | BR4_TS13_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013702](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L328) | BR4_TS13_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013714](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L340) | BR4_TS14_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013715](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L341) | BR4_TS14_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013727](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L353) | BR4_TS15_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013728](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L354) | BR4_TS15_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013740](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L366) | BR4_TS16_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013741](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L367) | BR4_TS16_TC11 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013745](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371) | BR4_TS17_TC5 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013749](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L375) | BR4_TS18_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013753](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L379) | BR4_TS19_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013756](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L382) | BR4_TS20_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013759](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L385) | BR4_TS21_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013762](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L388) | BR4_TS22_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013765](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L391) | BR4_TS23_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013768](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L394) | BR4_TS24_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p13"></a>

### 13. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 4 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 7](MasterCard_Fleet_Defect_Demo_Sheet.md#d7)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-013461** (BR4_TS3_TC36) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved ([test case line 109](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109)) |
| **Test data** | **step 1: [TD-TC-013461.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json)** |
| **Where is the issue** | step 1, [TD-TC-013461.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a cancellation. |

**The test data lines - actual, then expected** (`TD-TC-013461.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type 'S' = Cancellation; Card Type '080' = see Appendix E.
// line 23 - actual
"ApprovalNumber": "",
// expected
"ApprovalNumber": "",  // D-11: Populate Approval Number.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.83** (printed 10-6), Section 10.1.2.2 Authorization Only Reversal Transaction: "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=83)
- **ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Fixed length of six alphanumeric characters; space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=58)

<details><summary>The other 3 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-013910](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L529) | BR4_TS37_TC4 | BUYPASS ATL105 MasterCard Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-013924](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L543) | BR4_TS190_TC4 | BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 6051 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-013935](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L554) | BR4_TS197_TC4 | BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 6211 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p14"></a>

### 14. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 114 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 15](MasterCard_Fleet_Defect_Demo_Sheet.md#d15)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-013369** (BR4_TS1_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved ([test case line 21](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L21)) |
| **Test data** | step 1: [TD-TC-013369.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013369.step1.purchase.json) · step 2: [TD-TC-013369.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013369.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 21](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L21)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-013461 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C10: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-013461.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 113 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-013370](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L22) | BR4_TS1_TC27 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013371](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L23) | BR4_TS1_TC28 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013373](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L25) | BR4_TS1_TC30 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013374](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L26) | BR4_TS1_TC31 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013375](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L27) | BR4_TS1_TC32 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013376](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L28) | BR4_TS1_TC33 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013407](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L59) | BR4_TS2_TC24 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved |
| [TC-013408](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L60) | BR4_TS2_TC25 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013409](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L61) | BR4_TS2_TC26 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013411](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L63) | BR4_TS2_TC28 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013412](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L64) | BR4_TS2_TC29 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013413](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L65) | BR4_TS2_TC30 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013414](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L66) | BR4_TS2_TC31 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013422](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L74) | BR4_TS3_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved |
| [TC-013423](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L75) | BR4_TS3_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved |
| [TC-013443](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L91) | BR4_TS3_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-013444](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L92) | BR4_TS3_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013445](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L93) | BR4_TS3_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013447](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L95) | BR4_TS3_TC22 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013448](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L96) | BR4_TS3_TC23 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013449](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L97) | BR4_TS3_TC24 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013450](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L98) | BR4_TS3_TC25 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013463](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L111) | BR4_TS3_TC38 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-013483](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L127) | BR4_TS4_TC16 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-013484](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L128) | BR4_TS4_TC17 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013485](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L129) | BR4_TS4_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013487](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L131) | BR4_TS4_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013488](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L132) | BR4_TS4_TC21 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013489](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L133) | BR4_TS4_TC22 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013490](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L134) | BR4_TS4_TC23 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013516](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L156) | BR4_TS5_TC17 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-013517](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L157) | BR4_TS5_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L158) | BR4_TS5_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013520](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L160) | BR4_TS5_TC21 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013521](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L161) | BR4_TS5_TC22 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013522](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L162) | BR4_TS5_TC23 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013523](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L163) | BR4_TS5_TC24 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013550](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L185) | BR4_TS6_TC16 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-013551](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L186) | BR4_TS6_TC17 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013552](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L187) | BR4_TS6_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013554](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L189) | BR4_TS6_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013555](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L190) | BR4_TS6_TC21 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013556](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L191) | BR4_TS6_TC22 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013557](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L192) | BR4_TS6_TC23 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013565](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L199) | BR4_TS7_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (Purchase Reversal with Suspected Fraud Reversal Indicator Information) → approved |
| [TC-013583](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L214) | BR4_TS7_TC17 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-013584](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L215) | BR4_TS7_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013585](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L216) | BR4_TS7_TC19 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013587](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L218) | BR4_TS7_TC21 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013588](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L219) | BR4_TS7_TC22 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013589](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L220) | BR4_TS7_TC23 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013590](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L221) | BR4_TS7_TC24 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013618](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L244) | BR4_TS8_TC16 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-013619](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L245) | BR4_TS8_TC17 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-013620](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L246) | BR4_TS8_TC18 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013622](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L248) | BR4_TS8_TC20 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-013623](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L249) | BR4_TS8_TC21 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-013624](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L250) | BR4_TS8_TC22 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-013625](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L251) | BR4_TS8_TC23 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-013637](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L263) | BR4_TS9_TC8 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013638](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L264) | BR4_TS9_TC9 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013653](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L279) | BR4_TS10_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013654](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L280) | BR4_TS10_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013671](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L297) | BR4_TS11_TC9 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013672](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L298) | BR4_TS11_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013684](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L310) | BR4_TS12_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013685](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L311) | BR4_TS12_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013697](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L323) | BR4_TS13_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013698](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L324) | BR4_TS13_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013710](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L336) | BR4_TS14_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013711](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L337) | BR4_TS14_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013723](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L349) | BR4_TS15_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013724](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L350) | BR4_TS15_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013736](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L362) | BR4_TS16_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013737](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L363) | BR4_TS16_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-013744](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L370) | BR4_TS17_TC4 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved |
| [TC-013745](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371) | BR4_TS17_TC5 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013746](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L372) | BR4_TS17_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-013748](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L374) | BR4_TS18_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved |
| [TC-013749](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L375) | BR4_TS18_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013750](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L376) | BR4_TS18_TC4 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-013752](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L378) | BR4_TS19_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-013753](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L379) | BR4_TS19_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013755](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L381) | BR4_TS20_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-013756](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L382) | BR4_TS20_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013758](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L384) | BR4_TS21_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-013759](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L385) | BR4_TS21_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013761](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L387) | BR4_TS22_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-013762](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L388) | BR4_TS22_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013764](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L390) | BR4_TS23_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-013765](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L391) | BR4_TS23_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013767](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L393) | BR4_TS24_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-013768](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L394) | BR4_TS24_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013778](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L404) | BR4_TS152_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013781](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L407) | BR4_TS153_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013785](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L410) | BR4_TS154_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013788](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L413) | BR4_TS155_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013791](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L416) | BR4_TS156_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013794](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L419) | BR4_TS157_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013797](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L422) | BR4_TS158_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013820](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L445) | BR4_TS166_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return → approved |
| [TC-013821](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L446) | BR4_TS167_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return → approved |
| [TC-013822](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L447) | BR4_TS168_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-013823](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L448) | BR4_TS169_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-013824](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L449) | BR4_TS170_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-013825](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L450) | BR4_TS171_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-013826](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L451) | BR4_TS172_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-013910](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L529) | BR4_TS37_TC4 | BUYPASS ATL105 MasterCard Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-013911](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L530) | BR4_TS37_TC5 | BUYPASS ATL105 MasterCard Fleet SAMPLE Hospitality POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-013924](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L543) | BR4_TS190_TC4 | BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 6051 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-013925](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L544) | BR4_TS190_TC5 | BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 6051 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-013935](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L554) | BR4_TS197_TC4 | BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 6211 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-013936](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L555) | BR4_TS197_TC5 | BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 6211 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |

</details>

<a id="p15"></a>

### 15. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 55 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 18](MasterCard_Fleet_Defect_Demo_Sheet.md#d18)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-013349** (BR4_TS1_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 1](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1)) |
| **Test data** | step 1: [TD-TC-013349.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 54 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-013355](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L7) | BR4_TS1_TC12 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-013356](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L8) | BR4_TS1_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-013359](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L11) | BR4_TS1_TC16 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-013386](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L38) | BR4_TS2_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-013392](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L44) | BR4_TS2_TC9 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-013393](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L45) | BR4_TS2_TC10 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-013396](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L48) | BR4_TS2_TC13 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-013422](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L74) | BR4_TS3_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved |
| [TC-013424](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L76) | BR4_TS3_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-013430](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L81) | BR4_TS3_TC8 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-013431](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L82) | BR4_TS3_TC9 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved |
| [TC-013459](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L107) | BR4_TS3_TC34 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-013460](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108) | BR4_TS3_TC35 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-013462](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L110) | BR4_TS3_TC37 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-013464](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L112) | BR4_TS4_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-013470](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L117) | BR4_TS4_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-013471](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L118) | BR4_TS4_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved |
| [TC-013497](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L141) | BR4_TS5_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-013503](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L146) | BR4_TS5_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-013504](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L147) | BR4_TS5_TC8 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved |
| [TC-013531](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L170) | BR4_TS6_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-013537](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L175) | BR4_TS6_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-013538](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L176) | BR4_TS6_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved |
| [TC-013565](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L199) | BR4_TS7_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (Purchase Reversal with Suspected Fraud Reversal Indicator Information) → approved |
| [TC-013566](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L200) | BR4_TS7_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-013572](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L205) | BR4_TS7_TC8 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-013573](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L206) | BR4_TS7_TC9 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-013599](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L229) | BR4_TS8_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-013605](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L234) | BR4_TS8_TC6 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-013606](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L235) | BR4_TS8_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved |
| [TC-013664](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L290) | BR4_TS11_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (Purchase/Capture with Transaction Link Identifier) → approved |
| [TC-013876](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L500) | BR4_TS1_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-013877](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L501) | BR4_TS5_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Required field Sequence Number omitted → declined |
| [TC-013878](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L502) | BR4_TS1_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-013879](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L503) | BR4_TS9_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only Customer Data one byte over its documented maximum length (12) → declined |
| [TC-013880](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L504) | BR4_TS17_TC3 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Product Amount sent empty → declined |
| [TC-013881](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) | BR4_TS7_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-013882](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) | BR4_TS11_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined |
| [TC-013883](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L507) | BR4_TS17_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-013884](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L508) | BR4_TS17_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-013886](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L509) | BR4_TS173_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Product Amount contains a character outside its character type (N) → declined |
| [TC-013889](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L510) | BR4_TS173_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Vehicle Number one byte over its documented maximum length (10) → declined |
| [TC-013890](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511) | BR4_TS178_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Vehicle Number exactly at its documented maximum length (10 bytes) is accepted → approved |
| [TC-013892](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L512) | BR4_TS174_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture Prompt Code one byte over its documented maximum length (4) → declined |
| [TC-013893](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L513) | BR4_TS179_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code omitted → declined |
| [TC-013894](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L514) | BR4_TS178_TC3 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Required field Prompt Code sent empty → declined |
| [TC-013896](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L515) | BR4_TS178_TC2 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-013897](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L516) | BR4_TS152_TC1 | BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Customer Data contains a character outside its character type (AN) → declined |
| [TC-013899](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L518) | BR4_TS1_TC5 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |
| [TC-013900](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L519) | BR4_TS2_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture CA Public Key File Checksum one byte over its documented maximum length (25) → declined |
| [TC-013901](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L520) | BR4_TS2_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-013902](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) | BR4_TS1_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined |
| [TC-013903](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) | BR4_TS18_TC1 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined |
| [TC-013904](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L523) | BR4_TS9_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined |

</details>

<a id="p16"></a>

### 16. The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 6 · **Priority:** Low · **Defect id:** Q-02 / QUOTE_PAGE_DRIFT · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 18](MasterCard_Fleet_Defect_Demo_Sheet.md#d18)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-013431** (BR4_TS3_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved ([test case line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L82)) |
| **Test data** | step 1: [TD-TC-013431.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013431.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 82](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L82)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = p.583: "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." |
| **Expected** | Cite p.584 instead of p.583. |
| **What is the issue** | The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584). |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 5 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-013471](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L118) | BR4_TS4_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved |
| [TC-013504](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L147) | BR4_TS5_TC8 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved |
| [TC-013538](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L176) | BR4_TS6_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved |
| [TC-013573](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L206) | BR4_TS7_TC9 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-013606](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L235) | BR4_TS8_TC7 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved |

</details>

<a id="p17"></a>

### 17. The quote cited for p.627 is not in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** Low · **Defect id:** Q-01 / QUOTE_NOT_IN_SPEC · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 18](MasterCard_Fleet_Defect_Demo_Sheet.md#d18)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-013422** (BR4_TS3_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved ([test case line 74](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L74)) |
| **Test data** | step 1: [TD-TC-013422.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013422.step1.purchase.json) · step 2: [TD-TC-013422.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013422.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 74](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L74)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = p.627: "Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the Software Version: ATL105 value and send in request for subsequent transactions." |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the Software Version: ATL105 value and send in request for subsequent transactions." for p.627. Not found in ATL105. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-013664](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L290) | BR4_TS11_TC2 | BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (Purchase/Capture with Transaction Link Identifier) → approved |

</details>

<a id="p18"></a>

### 18. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [MasterCard_Fleet_Defect_Demo_Sheet.md - Defect 18](MasterCard_Fleet_Defect_Demo_Sheet.md#d18)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-013899** (BR4_TS1_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L518)) |
| **Test data** | step 1: [TD-TC-013899.json](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013899.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 518](../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L518)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `mastercard_fleet:main:20261130-170734-afc341` (validated 2026-11-30T17:08, status `finalized`).
- Only defects are listed. Not listed here: 9 points to confirm with BUYPASS / SME (116 test cases), 6 kinds of value awaited from the client or at run time (557 test cases), 5 findings the AI review checked and rejected (5 test cases), 371 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [MasterCard_Fleet_Defect_Demo_Sheet.md](MasterCard_Fleet_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key mastercard_fleet:main:20261130-170734-afc341`
