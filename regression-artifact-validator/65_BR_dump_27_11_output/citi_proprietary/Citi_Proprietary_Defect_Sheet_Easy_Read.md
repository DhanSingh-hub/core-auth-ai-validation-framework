# Citi Proprietary run 65BR-27-11 - defects explained simply

This is the easy-read version of [Citi_Proprietary_Defect_Demo_Sheet.md](Citi_Proprietary_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `citi_proprietary`, main part, 373 test cases · run key `citi_proprietary:main:20261130-172004-841fc3` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**12 defects** in 371 test cases of the 373 test cases of this part · priority High 10 · Medium 1 · Low 1

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-025020 | 1 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-024818 | 22 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-024670 | 79 | not reviewed - the same finding was sent to BUYPASS / SME on TC-024669 |
| 4 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-024608 | 101 | not reviewed - the same finding was rejected on TC-024607 |
| 5 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-024730 | 21 | not reviewed - the same finding was rejected on TC-024729 |
| 6 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-025022 | 1 | not reviewed |
| 7 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-024597 | 268 | not reviewed - the same finding was rejected on TC-024596 |
| 8 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-024720 | 45 | not reviewed - the same finding was rejected on TC-024719 |
| 9 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-024655 | 41 | not reviewed - the same finding was rejected on TC-024623 |
| 10 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-024627 | 3 | not reviewed |
| 11 | [Expected Response Code not stated for a step, or several codes accepted](#p11) | Medium | TC-024615 | 135 | not reviewed - the same finding was sent to BUYPASS / SME on TC-024596 |
| 12 | [ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#p12) | Low | TC-024597 | 22 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 2](Citi_Proprietary_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-025020** (BR30_TS21_TC1) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined ([test case line 358](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358)) |
| **Test data** | **step 1: [TD-TC-025020.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json)** |
| **Where is the issue** | step 1, [TD-TC-025020.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-025020.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number sent empty') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-025020.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E.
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

Only this test case has this defect.

<a id="p2"></a>

### 2. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 22 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 3](Citi_Proprietary_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-024818** (BR30_TS9_TC10) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 202](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202)) |
| **Test data** | step 1: [TD-TC-024818.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json) · step 2: [TD-TC-024818.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json) · **step 3: [TD-TC-024818.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-024818.step3.totals.json`):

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

<details><summary>The other 21 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024819](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L203) | BR30_TS9_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024831](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L213) | BR30_TS10_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024832](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L214) | BR30_TS10_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024844](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L224) | BR30_TS11_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024845](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L225) | BR30_TS11_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024857](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L235) | BR30_TS12_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024858](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L236) | BR30_TS12_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024870](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L246) | BR30_TS13_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024871](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L247) | BR30_TS13_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024882](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L257) | BR30_TS14_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024883](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L258) | BR30_TS14_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024891](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L264) | BR30_TS15_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-024892](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L265) | BR30_TS15_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024904](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L275) | BR30_TS16_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-024905](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L276) | BR30_TS16_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024914](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L284) | BR30_TS17_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024923](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L291) | BR30_TS18_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024932](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L298) | BR30_TS19_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024941](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L305) | BR30_TS20_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312) | BR30_TS21_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024958](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L319) | BR30_TS22_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 79 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 1](Citi_Proprietary_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-024670** (BR30_TS3_TC11) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 68](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L68)) |
| **Test data** | step 1: [TD-TC-024670.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024670.step1.purchase.json) · **step 2: [TD-TC-024670.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024670.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-024670.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024670.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0328` |
| **Expected** | `CardDiscretionaryBlockData` = `2803` - the expiry as YYMM (the original's MMYY `0328` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Note: test_data_meta/TD-TC-024670.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0328' (March 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2803'; the file repeats '0328', which read as YYMM is month '28' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-024670.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0328",
// expected
"CardDiscretionaryBlockData": "2803",  // INFO: the wire message sends AccountNumber '=' this value: 5533212082796380=0328; D-16: expiry as YYMM - the original's MMYY 0328 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-024669 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main E3: Opened TD-TC-024669.step1.purchase.json and TD-TC-024669.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0732) and repeats 0732, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for proprietary card processing; that statement is not generalized to Citi Proprietary. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 78 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024671](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L69) | BR30_TS3_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024672](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L70) | BR30_TS3_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024677](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L74) | BR30_TS3_TC17 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-024678](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L75) | BR30_TS3_TC18 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024679](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L76) | BR30_TS3_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024680](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L77) | BR30_TS3_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024681](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L78) | BR30_TS3_TC21 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024682](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L79) | BR30_TS3_TC22 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024683](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L80) | BR30_TS3_TC23 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024684](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L81) | BR30_TS3_TC24 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024699](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L94) | BR30_TS4_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024700](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L95) | BR30_TS4_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024701](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L96) | BR30_TS4_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024702](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L97) | BR30_TS4_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024707](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L101) | BR30_TS4_TC17 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-024708](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L102) | BR30_TS4_TC18 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024709](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L103) | BR30_TS4_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024710](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L104) | BR30_TS4_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024711](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L105) | BR30_TS4_TC21 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024712](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L106) | BR30_TS4_TC22 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024713](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L107) | BR30_TS4_TC23 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024714](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L108) | BR30_TS4_TC24 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024729](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L121) | BR30_TS5_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024730](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L122) | BR30_TS5_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024731](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L123) | BR30_TS5_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024732](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L124) | BR30_TS5_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024735](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L127) | BR30_TS5_TC16 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-024736](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L128) | BR30_TS5_TC17 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024737](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L129) | BR30_TS5_TC18 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024738](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L130) | BR30_TS5_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024739](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L131) | BR30_TS5_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024740](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L132) | BR30_TS5_TC21 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024741](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L133) | BR30_TS5_TC22 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024742](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L134) | BR30_TS5_TC23 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024779](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L166) | BR30_TS7_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal (Mail/Phone Reversal with Universal Unique Identifier) → approved |
| [TC-024781](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L168) | BR30_TS7_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024782](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L169) | BR30_TS7_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024783](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L170) | BR30_TS7_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024784](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L171) | BR30_TS7_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024786](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L173) | BR30_TS7_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved |
| [TC-024787](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L174) | BR30_TS7_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024788](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L175) | BR30_TS7_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024789](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L176) | BR30_TS7_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024790](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L177) | BR30_TS7_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024791](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L178) | BR30_TS7_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals include it) → approved |
| [TC-024796](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L181) | BR30_TS8_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024797](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L182) | BR30_TS8_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024798](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L183) | BR30_TS8_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024799](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L184) | BR30_TS8_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024801](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L186) | BR30_TS8_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved |
| [TC-024802](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L187) | BR30_TS8_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024803](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L188) | BR30_TS8_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024804](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L189) | BR30_TS8_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024805](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L190) | BR30_TS8_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024806](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L191) | BR30_TS8_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals include it) → approved |
| [TC-024840](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L220) | BR30_TS11_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024841](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L221) | BR30_TS11_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024853](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L231) | BR30_TS12_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024854](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L232) | BR30_TS12_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024866](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L242) | BR30_TS13_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024867](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L243) | BR30_TS13_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024928](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L294) | BR30_TS19_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024929](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L295) | BR30_TS19_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024930](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L296) | BR30_TS19_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024931](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L297) | BR30_TS19_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024932](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L298) | BR30_TS19_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024937](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L301) | BR30_TS20_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024938](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L302) | BR30_TS20_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024939](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L303) | BR30_TS20_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024940](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L304) | BR30_TS20_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024941](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L305) | BR30_TS20_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024946](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L308) | BR30_TS21_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024947](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L309) | BR30_TS21_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024948](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L310) | BR30_TS21_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024949](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L311) | BR30_TS21_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312) | BR30_TS21_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024997](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L343) | BR30_TS81_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025000](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L345) | BR30_TS82_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p4"></a>

### 4. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 101 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 2](Citi_Proprietary_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-024608** (BR30_TS1_TC12) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 12](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L12)) |
| **Test data** | **step 1: [TD-TC-024608.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json)** · **step 2: [TD-TC-024608.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-024608.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0050` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| **What is the issue** | '0050' has Card Type '050', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-024608.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-024607 and rejected it (high confidence): Worklist main C2: Opened TD-TC-024607.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Citi Proprietary test and Appendix E-2b lists 050 as a financial Prompt Code card type of the proprietary card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 100 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024609](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L13) | BR30_TS1_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024610](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L14) | BR30_TS1_TC14 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024617](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L20) | BR30_TS1_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024618](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L21) | BR30_TS1_TC21 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024628](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L30) | BR30_TS1_TC30 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-024639](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L40) | BR30_TS2_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024640](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L41) | BR30_TS2_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024641](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L42) | BR30_TS2_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024642](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L43) | BR30_TS2_TC14 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024649](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L49) | BR30_TS2_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024650](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L50) | BR30_TS2_TC21 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024669](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L67) | BR30_TS3_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024670](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L68) | BR30_TS3_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024671](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L69) | BR30_TS3_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024672](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L70) | BR30_TS3_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024679](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L76) | BR30_TS3_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024680](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L77) | BR30_TS3_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024699](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L94) | BR30_TS4_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024700](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L95) | BR30_TS4_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024701](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L96) | BR30_TS4_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024702](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L97) | BR30_TS4_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024709](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L103) | BR30_TS4_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024710](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L104) | BR30_TS4_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024729](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L121) | BR30_TS5_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024730](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L122) | BR30_TS5_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024731](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L123) | BR30_TS5_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024732](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L124) | BR30_TS5_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024737](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L129) | BR30_TS5_TC18 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024738](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L130) | BR30_TS5_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024759](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L148) | BR30_TS6_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024760](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L149) | BR30_TS6_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024761](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L150) | BR30_TS6_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024762](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L151) | BR30_TS6_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024769](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L157) | BR30_TS6_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024770](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L158) | BR30_TS6_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024781](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L168) | BR30_TS7_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024782](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L169) | BR30_TS7_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024783](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L170) | BR30_TS7_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024784](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L171) | BR30_TS7_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024788](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L175) | BR30_TS7_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024789](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L176) | BR30_TS7_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024796](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L181) | BR30_TS8_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024797](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L182) | BR30_TS8_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024798](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L183) | BR30_TS8_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024799](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L184) | BR30_TS8_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024803](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L188) | BR30_TS8_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024804](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L189) | BR30_TS8_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024811](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L195) | BR30_TS9_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024812](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L196) | BR30_TS9_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024821](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L204) | BR30_TS9_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024824](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L206) | BR30_TS10_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024825](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L207) | BR30_TS10_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024834](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L215) | BR30_TS10_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024837](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L217) | BR30_TS11_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024838](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L218) | BR30_TS11_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024847](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L226) | BR30_TS11_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024850](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L228) | BR30_TS12_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024851](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L229) | BR30_TS12_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024860](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L237) | BR30_TS12_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024863](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L239) | BR30_TS13_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024864](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L240) | BR30_TS13_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024872](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L248) | BR30_TS13_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024875](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L250) | BR30_TS14_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024876](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L251) | BR30_TS14_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024885](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L259) | BR30_TS14_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024888](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L261) | BR30_TS15_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) |
| [TC-024889](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L262) | BR30_TS15_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024894](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L266) | BR30_TS15_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined |
| [TC-024896](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L267) | BR30_TS15_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm) |
| [TC-024897](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L268) | BR30_TS15_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 91 (Contactless Magnetic Stripe, not supported) → declined (to confirm) |
| [TC-024898](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L269) | BR30_TS15_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 79 (Chip Fallback, not supported) → declined (to confirm) |
| [TC-024899](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L270) | BR30_TS15_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 82 (Contactless Mobile Commerce Device, not supported) → declined (to confirm) |
| [TC-024901](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L272) | BR30_TS16_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) |
| [TC-024902](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L273) | BR30_TS16_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024906](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L277) | BR30_TS16_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined |
| [TC-024910](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L280) | BR30_TS17_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024911](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L281) | BR30_TS17_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024913](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L283) | BR30_TS17_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024919](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L287) | BR30_TS18_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024920](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L288) | BR30_TS18_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024922](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L290) | BR30_TS18_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024928](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L294) | BR30_TS19_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024929](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L295) | BR30_TS19_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024931](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L297) | BR30_TS19_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024937](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L301) | BR30_TS20_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024938](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L302) | BR30_TS20_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024940](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L304) | BR30_TS20_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024946](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L308) | BR30_TS21_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024947](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L309) | BR30_TS21_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024949](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L311) | BR30_TS21_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024954](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L315) | BR30_TS22_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024955](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L316) | BR30_TS22_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024957](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L318) | BR30_TS22_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024991](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L339) | BR30_TS79_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024994](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L341) | BR30_TS80_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024997](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L343) | BR30_TS81_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025000](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L345) | BR30_TS82_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025003](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L347) | BR30_TS83_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025020](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358) | BR30_TS21_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-025021](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L359) | BR30_TS2_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Required field Terminal Identifier omitted → declined |

</details>

<a id="p5"></a>

### 5. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 21 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 2](Citi_Proprietary_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-024730** (BR30_TS5_TC11) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 122](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L122)) |
| **Test data** | **step 1: [TD-TC-024730.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024730.step1.purchase.json)** · **step 2: [TD-TC-024730.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024730.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-024730.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024730.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-024730.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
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

**Note:** the AI review checked this same validator finding on TC-024729 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-024729.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Citi Proprietary test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 20 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024731](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L123) | BR30_TS5_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024732](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L124) | BR30_TS5_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024737](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L129) | BR30_TS5_TC18 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024738](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L130) | BR30_TS5_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024796](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L181) | BR30_TS8_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024797](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L182) | BR30_TS8_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024798](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L183) | BR30_TS8_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024799](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L184) | BR30_TS8_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024803](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L188) | BR30_TS8_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024804](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L189) | BR30_TS8_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024863](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L239) | BR30_TS13_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024864](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L240) | BR30_TS13_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024872](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L248) | BR30_TS13_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024901](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L272) | BR30_TS16_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) |
| [TC-024902](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L273) | BR30_TS16_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024906](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L277) | BR30_TS16_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined |
| [TC-024946](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L308) | BR30_TS21_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024947](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L309) | BR30_TS21_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024949](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L311) | BR30_TS21_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025020](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358) | BR30_TS21_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined |

</details>

<a id="p6"></a>

### 6. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 2](Citi_Proprietary_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-025022** (BR30_TS89_TC1) - BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined ([test case line 360](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L360)) |
| **Test data** | **step 1: [TD-TC-025022.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json)** |
| **Where is the issue** | step 1, [TD-TC-025022.json line 24](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L24) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)

Only this test case has this defect.

<a id="p7"></a>

### 7. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 268 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 5](Citi_Proprietary_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-024597** (BR30_TS1_TC2) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-024597.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024597.json)** |
| **Where is the issue** | step 1, [TD-TC-024597.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024597.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0050` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| **What is the issue** | '0050' has Card Type '050', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-024597.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-024596 and rejected it (high confidence): Worklist main C4: Opened TD-TC-024596.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Citi Proprietary test and Appendix E-2b lists 050 as a financial Prompt Code card type of the proprietary card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 267 test cases with the same defect (ids only - click to open)</summary>

TC-024598 (BR30_TS1_TC3), TC-024599 (BR30_TS1_TC4), TC-024600 (BR30_TS1_TC5), TC-024601 (BR30_TS1_TC6), TC-024603 (BR30_TS1_TC7), TC-024604 (BR30_TS1_TC8), TC-024605 (BR30_TS1_TC9), TC-024606 (BR30_TS1_TC10), TC-024611 (BR30_TS1_TC15), TC-024613 (BR30_TS1_TC16), TC-024614 (BR30_TS1_TC17), TC-024615 (BR30_TS1_TC18), TC-024616 (BR30_TS1_TC19), TC-024619 (BR30_TS1_TC22), TC-024620 (BR30_TS1_TC23), TC-024621 (BR30_TS1_TC24), TC-024622 (BR30_TS1_TC25), TC-024623 (BR30_TS1_TC26), TC-024624 (BR30_TS1_TC27), TC-024625 (BR30_TS1_TC28), TC-024627 (BR30_TS1_TC29), TC-024629 (BR30_TS2_TC2), TC-024630 (BR30_TS2_TC3), TC-024631 (BR30_TS2_TC4), TC-024632 (BR30_TS2_TC5), TC-024633 (BR30_TS2_TC6), TC-024635 (BR30_TS2_TC7), TC-024636 (BR30_TS2_TC8), TC-024637 (BR30_TS2_TC9), TC-024638 (BR30_TS2_TC10), TC-024643 (BR30_TS2_TC15), TC-024645 (BR30_TS2_TC16), TC-024646 (BR30_TS2_TC17), TC-024647 (BR30_TS2_TC18), TC-024648 (BR30_TS2_TC19), TC-024651 (BR30_TS2_TC22), TC-024652 (BR30_TS2_TC23), TC-024653 (BR30_TS2_TC24), TC-024654 (BR30_TS2_TC25), TC-024655 (BR30_TS2_TC26), TC-024656 (BR30_TS2_TC27), TC-024657 (BR30_TS2_TC28), TC-024659 (BR30_TS3_TC1), TC-024660 (BR30_TS3_TC2), TC-024661 (BR30_TS3_TC3), TC-024662 (BR30_TS3_TC4), TC-024663 (BR30_TS3_TC5), TC-024665 (BR30_TS3_TC6), TC-024666 (BR30_TS3_TC7), TC-024667 (BR30_TS3_TC8), TC-024668 (BR30_TS3_TC9), TC-024673 (BR30_TS3_TC14), TC-024675 (BR30_TS3_TC15), TC-024676 (BR30_TS3_TC16), TC-024677 (BR30_TS3_TC17), TC-024678 (BR30_TS3_TC18), TC-024681 (BR30_TS3_TC21), TC-024682 (BR30_TS3_TC22), TC-024683 (BR30_TS3_TC23), TC-024684 (BR30_TS3_TC24), TC-024685 (BR30_TS3_TC25), TC-024686 (BR30_TS3_TC26), TC-024687 (BR30_TS3_TC27), TC-024689 (BR30_TS4_TC1), TC-024690 (BR30_TS4_TC2), TC-024691 (BR30_TS4_TC3), TC-024692 (BR30_TS4_TC4), TC-024693 (BR30_TS4_TC5), TC-024695 (BR30_TS4_TC6), TC-024696 (BR30_TS4_TC7), TC-024697 (BR30_TS4_TC8), TC-024698 (BR30_TS4_TC9), TC-024703 (BR30_TS4_TC14), TC-024705 (BR30_TS4_TC15), TC-024706 (BR30_TS4_TC16), TC-024707 (BR30_TS4_TC17), TC-024708 (BR30_TS4_TC18), TC-024711 (BR30_TS4_TC21), TC-024712 (BR30_TS4_TC22), TC-024713 (BR30_TS4_TC23), TC-024714 (BR30_TS4_TC24), TC-024715 (BR30_TS4_TC25), TC-024716 (BR30_TS4_TC26), TC-024717 (BR30_TS4_TC27), TC-024719 (BR30_TS5_TC1), TC-024720 (BR30_TS5_TC2), TC-024721 (BR30_TS5_TC3), TC-024722 (BR30_TS5_TC4), TC-024723 (BR30_TS5_TC5), TC-024725 (BR30_TS5_TC6), TC-024726 (BR30_TS5_TC7), TC-024727 (BR30_TS5_TC8), TC-024728 (BR30_TS5_TC9), TC-024733 (BR30_TS5_TC14), TC-024734 (BR30_TS5_TC15), TC-024735 (BR30_TS5_TC16), TC-024736 (BR30_TS5_TC17), TC-024739 (BR30_TS5_TC20), TC-024740 (BR30_TS5_TC21), TC-024741 (BR30_TS5_TC22), TC-024742 (BR30_TS5_TC23), TC-024743 (BR30_TS5_TC24), TC-024744 (BR30_TS5_TC25), TC-024745 (BR30_TS5_TC26), TC-024748 (BR30_TS5_TC27), TC-024749 (BR30_TS6_TC1), TC-024750 (BR30_TS6_TC2), TC-024751 (BR30_TS6_TC3), TC-024752 (BR30_TS6_TC4), TC-024753 (BR30_TS6_TC5), TC-024755 (BR30_TS6_TC6), TC-024756 (BR30_TS6_TC7), TC-024757 (BR30_TS6_TC8), TC-024758 (BR30_TS6_TC9), TC-024763 (BR30_TS6_TC14), TC-024765 (BR30_TS6_TC15), TC-024766 (BR30_TS6_TC16), TC-024767 (BR30_TS6_TC17), TC-024768 (BR30_TS6_TC18), TC-024771 (BR30_TS6_TC21), TC-024772 (BR30_TS6_TC22), TC-024773 (BR30_TS6_TC23), TC-024774 (BR30_TS6_TC24), TC-024775 (BR30_TS6_TC25), TC-024776 (BR30_TS6_TC26), TC-024777 (BR30_TS6_TC27), TC-024779 (BR30_TS7_TC1), TC-024780 (BR30_TS7_TC2), TC-024785 (BR30_TS7_TC7), TC-024786 (BR30_TS7_TC8), TC-024787 (BR30_TS7_TC9), TC-024790 (BR30_TS7_TC12), TC-024791 (BR30_TS7_TC13), TC-024792 (BR30_TS7_TC14), TC-024795 (BR30_TS8_TC1), TC-024800 (BR30_TS8_TC6), TC-024801 (BR30_TS8_TC7), TC-024802 (BR30_TS8_TC8), TC-024805 (BR30_TS8_TC11), TC-024806 (BR30_TS8_TC12), TC-024807 (BR30_TS8_TC13), TC-024809 (BR30_TS9_TC1), TC-024810 (BR30_TS9_TC2), TC-024813 (BR30_TS9_TC5), TC-024814 (BR30_TS9_TC6), TC-024815 (BR30_TS9_TC7), TC-024816 (BR30_TS9_TC8), TC-024817 (BR30_TS9_TC9), TC-024818 (BR30_TS9_TC10), TC-024819 (BR30_TS9_TC11), TC-024823 (BR30_TS10_TC1), TC-024826 (BR30_TS10_TC4), TC-024827 (BR30_TS10_TC5), TC-024828 (BR30_TS10_TC6), TC-024829 (BR30_TS10_TC7), TC-024830 (BR30_TS10_TC8), TC-024831 (BR30_TS10_TC9), TC-024832 (BR30_TS10_TC10), TC-024836 (BR30_TS11_TC1), TC-024839 (BR30_TS11_TC4), TC-024840 (BR30_TS11_TC5), TC-024841 (BR30_TS11_TC6), TC-024842 (BR30_TS11_TC7), TC-024843 (BR30_TS11_TC8), TC-024844 (BR30_TS11_TC9), TC-024845 (BR30_TS11_TC10), TC-024849 (BR30_TS12_TC1), TC-024852 (BR30_TS12_TC4), TC-024853 (BR30_TS12_TC5), TC-024854 (BR30_TS12_TC6), TC-024855 (BR30_TS12_TC7), TC-024856 (BR30_TS12_TC8), TC-024857 (BR30_TS12_TC9), TC-024858 (BR30_TS12_TC10), TC-024862 (BR30_TS13_TC1), TC-024865 (BR30_TS13_TC4), TC-024866 (BR30_TS13_TC5), TC-024867 (BR30_TS13_TC6), TC-024868 (BR30_TS13_TC7), TC-024869 (BR30_TS13_TC8), TC-024870 (BR30_TS13_TC9), TC-024871 (BR30_TS13_TC10), TC-024874 (BR30_TS14_TC1), TC-024877 (BR30_TS14_TC4), TC-024878 (BR30_TS14_TC5), TC-024879 (BR30_TS14_TC6), TC-024880 (BR30_TS14_TC7), TC-024881 (BR30_TS14_TC8), TC-024882 (BR30_TS14_TC9), TC-024883 (BR30_TS14_TC10), TC-024887 (BR30_TS15_TC1), TC-024890 (BR30_TS15_TC4), TC-024891 (BR30_TS15_TC5), TC-024892 (BR30_TS15_TC6), TC-024900 (BR30_TS16_TC1), TC-024903 (BR30_TS16_TC4), TC-024904 (BR30_TS16_TC5), TC-024905 (BR30_TS16_TC6), TC-024908 (BR30_TS17_TC1), TC-024909 (BR30_TS17_TC2), TC-024912 (BR30_TS17_TC5), TC-024914 (BR30_TS17_TC7), TC-024915 (BR30_TS17_TC8), TC-024918 (BR30_TS18_TC1), TC-024921 (BR30_TS18_TC4), TC-024923 (BR30_TS18_TC6), TC-024924 (BR30_TS18_TC7), TC-024927 (BR30_TS19_TC1), TC-024930 (BR30_TS19_TC4), TC-024932 (BR30_TS19_TC6), TC-024933 (BR30_TS19_TC7), TC-024936 (BR30_TS20_TC1), TC-024939 (BR30_TS20_TC4), TC-024941 (BR30_TS20_TC6), TC-024942 (BR30_TS20_TC7), TC-024945 (BR30_TS21_TC2), TC-024948 (BR30_TS21_TC5), TC-024950 (BR30_TS21_TC7), TC-024951 (BR30_TS21_TC8), TC-024953 (BR30_TS22_TC1), TC-024956 (BR30_TS22_TC4), TC-024958 (BR30_TS22_TC6), TC-024959 (BR30_TS22_TC7), TC-024962 (BR30_TS23_TC1), TC-024963 (BR30_TS23_TC2), TC-024966 (BR30_TS24_TC1), TC-024967 (BR30_TS24_TC2), TC-024970 (BR30_TS25_TC1), TC-024971 (BR30_TS25_TC2), TC-024974 (BR30_TS26_TC1), TC-024975 (BR30_TS26_TC2), TC-024978 (BR30_TS27_TC1), TC-024979 (BR30_TS27_TC2), TC-024981 (BR30_TS28_TC1), TC-024982 (BR30_TS28_TC2), TC-024985 (BR30_TS34_TC1), TC-024986 (BR30_TS35_TC1), TC-024987 (BR30_TS36_TC1), TC-024988 (BR30_TS37_TC1), TC-024989 (BR30_TS38_TC1), TC-024990 (BR30_TS79_TC1), TC-024993 (BR30_TS80_TC1), TC-024996 (BR30_TS81_TC1), TC-024999 (BR30_TS82_TC1), TC-025002 (BR30_TS83_TC1), TC-025005 (BR30_TS84_TC1), TC-025007 (BR30_TS85_TC1), TC-025009 (BR30_TS86_TC1), TC-025011 (BR30_TS87_TC2), TC-025013 (BR30_TS88_TC1), TC-025015 (BR30_TS89_TC2), TC-025016 (BR30_TS90_TC1), TC-025017 (BR30_TS91_TC1), TC-025018 (BR30_TS92_TC1), TC-025019 (BR30_TS93_TC1), TC-025026 (BR30_TS29_TC1), TC-025027 (BR30_TS29_TC2), TC-025028 (BR30_TS30_TC1), TC-025029 (BR30_TS31_TC1), TC-025030 (BR30_TS32_TC1), TC-025031 (BR30_TS33_TC1), TC-025032 (BR30_TS94_TC1), TC-025033 (BR30_TS94_TC2), TC-025034 (BR30_TS95_TC1), TC-025035 (BR30_TS96_TC1), TC-025036 (BR30_TS97_TC1), TC-025037 (BR30_TS98_TC1)

</details>

<a id="p8"></a>

### 8. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 45 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 5](Citi_Proprietary_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-024720** (BR30_TS5_TC2) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 113](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L113)) |
| **Test data** | **step 1: [TD-TC-024720.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024720.json)** |
| **Where is the issue** | step 1, [TD-TC-024720.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024720.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-024720.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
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

**Note:** the AI review checked this same validator finding on TC-024719 and rejected it (high confidence): Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-024719.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Citi Proprietary test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 44 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024721](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L114) | BR30_TS5_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-024722](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L115) | BR30_TS5_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-024723](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L116) | BR30_TS5_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-024725](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L117) | BR30_TS5_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-024726](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L118) | BR30_TS5_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-024727](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L119) | BR30_TS5_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-024728](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L120) | BR30_TS5_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-024733](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L125) | BR30_TS5_TC14 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-024734](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L126) | BR30_TS5_TC15 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-024735](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L127) | BR30_TS5_TC16 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-024736](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L128) | BR30_TS5_TC17 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024739](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L131) | BR30_TS5_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024740](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L132) | BR30_TS5_TC21 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024741](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L133) | BR30_TS5_TC22 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024742](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L134) | BR30_TS5_TC23 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024743](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L135) | BR30_TS5_TC24 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024744](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L136) | BR30_TS5_TC25 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-024745](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L137) | BR30_TS5_TC26 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-024748](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L138) | BR30_TS5_TC27 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-024795](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L180) | BR30_TS8_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase → approved |
| [TC-024800](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L185) | BR30_TS8_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase with incremental = original → approved |
| [TC-024801](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L186) | BR30_TS8_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved |
| [TC-024802](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L187) | BR30_TS8_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024805](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L190) | BR30_TS8_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024806](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L191) | BR30_TS8_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals include it) → approved |
| [TC-024807](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L192) | BR30_TS8_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-024862](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L238) | BR30_TS13_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-024865](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L241) | BR30_TS13_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-024866](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L242) | BR30_TS13_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024867](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L243) | BR30_TS13_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024868](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L244) | BR30_TS13_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-024869](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L245) | BR30_TS13_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-024870](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L246) | BR30_TS13_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024871](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L247) | BR30_TS13_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024900](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L271) | BR30_TS16_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only → approved |
| [TC-024903](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L274) | BR30_TS16_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase → approved |
| [TC-024904](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L275) | BR30_TS16_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-024905](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L276) | BR30_TS16_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024945](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L307) | BR30_TS21_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-024948](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L310) | BR30_TS21_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312) | BR30_TS21_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024951](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L313) | BR30_TS21_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024978](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L329) | BR30_TS27_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Account Verification → approved |
| [TC-024979](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L330) | BR30_TS27_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Account Verification, then Totals Request (totals include it) → approved |

</details>

<a id="p9"></a>

### 9. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 41 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 5](Citi_Proprietary_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-024655** (BR30_TS2_TC26) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 55](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L55)) |
| **Test data** | step 1: [TD-TC-024655.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024655.step1.purchase.json) · **step 2: [TD-TC-024655.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024655.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-024655.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024655.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `PR  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'PR  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-024655.step2.totals.json`):

```jsonc
// line 20 - actual
"CardLabel": "PR  ",
// expected
"CardLabel": "PR  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

**Note:** the AI review checked this same validator finding on TC-024623 and rejected it (high confidence): Additional review of easy-read card P9 (FIELD_105_13, not in the worklist): opened TD-TC-024623.step1.purchase.json, TD-TC-024623.step2.totals.json. The totals request (line 20) uses the 'PR' category and proprietary card transactions, which Section 9.2 groups under 'PR'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 40 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024685](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L82) | BR30_TS3_TC25 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024715](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L109) | BR30_TS4_TC25 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024743](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L135) | BR30_TS5_TC24 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024775](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L163) | BR30_TS6_TC25 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024792](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L179) | BR30_TS7_TC14 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-024807](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L192) | BR30_TS8_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-024818](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202) | BR30_TS9_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024819](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L203) | BR30_TS9_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024831](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L213) | BR30_TS10_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024832](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L214) | BR30_TS10_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024844](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L224) | BR30_TS11_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024845](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L225) | BR30_TS11_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024857](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L235) | BR30_TS12_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024858](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L236) | BR30_TS12_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024870](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L246) | BR30_TS13_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024871](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L247) | BR30_TS13_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024882](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L257) | BR30_TS14_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024883](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L258) | BR30_TS14_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024891](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L264) | BR30_TS15_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-024892](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L265) | BR30_TS15_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024904](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L275) | BR30_TS16_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-024905](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L276) | BR30_TS16_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024914](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L284) | BR30_TS17_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024915](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L285) | BR30_TS17_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024923](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L291) | BR30_TS18_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024924](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L292) | BR30_TS18_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024932](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L298) | BR30_TS19_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024933](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L299) | BR30_TS19_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024941](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L305) | BR30_TS20_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024942](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L306) | BR30_TS20_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312) | BR30_TS21_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024951](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L313) | BR30_TS21_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024958](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L319) | BR30_TS22_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024959](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L320) | BR30_TS22_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024963](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L322) | BR30_TS23_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals include it) → approved |
| [TC-024967](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L324) | BR30_TS24_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals include it) → approved |
| [TC-024971](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L326) | BR30_TS25_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals include it) → approved |
| [TC-024975](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L328) | BR30_TS26_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Account Verification, then Totals Request (totals include it) → approved |
| [TC-024979](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L330) | BR30_TS27_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Account Verification, then Totals Request (totals include it) → approved |
| [TC-024982](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L332) | BR30_TS28_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals include it) → approved |

</details>

<a id="p10"></a>

### 10. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 5](Citi_Proprietary_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-024627** (BR30_TS1_TC29) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved ([test case line 29](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L29)) |
| **Test data** | **step 1: [TD-TC-024627.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json)** |
| **Where is the issue** | step 1, [TD-TC-024627.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a cancellation. |

**The test data lines - actual, then expected** (`TD-TC-024627.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type 'S' = Cancellation; Card Type '050' = see Appendix E.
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

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-025027](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L363) | BR30_TS29_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-025033](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L369) | BR30_TS94_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p11"></a>

### 11. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 135 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 12](Citi_Proprietary_Defect_Demo_Sheet.md#d12)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-024615** (BR30_TS1_TC18) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 18](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L18)) |
| **Test data** | step 1: [TD-TC-024615.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024615.step1.purchase.json) · step 2: [TD-TC-024615.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024615.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 18](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L18)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-024596 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-024596.step1.purchase.json, TD-TC-024596.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 134 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024616](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L19) | BR30_TS1_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024617](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L20) | BR30_TS1_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024619](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L22) | BR30_TS1_TC22 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024620](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L23) | BR30_TS1_TC23 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024621](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L24) | BR30_TS1_TC24 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024622](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L25) | BR30_TS1_TC25 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024627](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L29) | BR30_TS1_TC29 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-024647](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L47) | BR30_TS2_TC18 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-024648](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L48) | BR30_TS2_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024649](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L49) | BR30_TS2_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024651](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L51) | BR30_TS2_TC22 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024652](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L52) | BR30_TS2_TC23 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024653](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L53) | BR30_TS2_TC24 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024654](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L54) | BR30_TS2_TC25 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024677](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L74) | BR30_TS3_TC17 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-024678](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L75) | BR30_TS3_TC18 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024679](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L76) | BR30_TS3_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024681](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L78) | BR30_TS3_TC21 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024682](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L79) | BR30_TS3_TC22 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024683](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L80) | BR30_TS3_TC23 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024684](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L81) | BR30_TS3_TC24 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024707](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L101) | BR30_TS4_TC17 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-024708](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L102) | BR30_TS4_TC18 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024709](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L103) | BR30_TS4_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024711](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L105) | BR30_TS4_TC21 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024712](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L106) | BR30_TS4_TC22 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024713](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L107) | BR30_TS4_TC23 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024714](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L108) | BR30_TS4_TC24 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024735](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L127) | BR30_TS5_TC16 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-024736](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L128) | BR30_TS5_TC17 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024737](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L129) | BR30_TS5_TC18 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024739](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L131) | BR30_TS5_TC20 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024740](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L132) | BR30_TS5_TC21 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024741](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L133) | BR30_TS5_TC22 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024742](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L134) | BR30_TS5_TC23 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024767](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L155) | BR30_TS6_TC17 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-024768](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L156) | BR30_TS6_TC18 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024769](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L157) | BR30_TS6_TC19 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024771](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L159) | BR30_TS6_TC21 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024772](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L160) | BR30_TS6_TC22 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024773](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L161) | BR30_TS6_TC23 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024774](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L162) | BR30_TS6_TC24 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024779](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L166) | BR30_TS7_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal (Mail/Phone Reversal with Universal Unique Identifier) → approved |
| [TC-024786](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L173) | BR30_TS7_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved |
| [TC-024787](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L174) | BR30_TS7_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024788](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L175) | BR30_TS7_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024789](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L176) | BR30_TS7_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024790](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L177) | BR30_TS7_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024791](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L178) | BR30_TS7_TC13 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals include it) → approved |
| [TC-024801](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L186) | BR30_TS8_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved |
| [TC-024802](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L187) | BR30_TS8_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024803](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L188) | BR30_TS8_TC9 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024804](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L189) | BR30_TS8_TC10 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024805](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L190) | BR30_TS8_TC11 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024806](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L191) | BR30_TS8_TC12 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals include it) → approved |
| [TC-024814](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L198) | BR30_TS9_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024815](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L199) | BR30_TS9_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024827](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L209) | BR30_TS10_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024828](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L210) | BR30_TS10_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024840](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L220) | BR30_TS11_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024841](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L221) | BR30_TS11_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024853](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L231) | BR30_TS12_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024854](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L232) | BR30_TS12_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024866](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L242) | BR30_TS13_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024867](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L243) | BR30_TS13_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024878](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L253) | BR30_TS14_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024879](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L254) | BR30_TS14_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024908](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L278) | BR30_TS17_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-024909](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L279) | BR30_TS17_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-024910](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L280) | BR30_TS17_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024911](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L281) | BR30_TS17_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024912](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L282) | BR30_TS17_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024913](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L283) | BR30_TS17_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024914](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L284) | BR30_TS17_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024915](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L285) | BR30_TS17_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024918](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L286) | BR30_TS18_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-024919](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L287) | BR30_TS18_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024920](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L288) | BR30_TS18_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024921](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L289) | BR30_TS18_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024922](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L290) | BR30_TS18_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024923](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L291) | BR30_TS18_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024924](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L292) | BR30_TS18_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024927](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L293) | BR30_TS19_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-024928](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L294) | BR30_TS19_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024929](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L295) | BR30_TS19_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024930](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L296) | BR30_TS19_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024931](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L297) | BR30_TS19_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024932](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L298) | BR30_TS19_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024933](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L299) | BR30_TS19_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024936](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L300) | BR30_TS20_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-024937](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L301) | BR30_TS20_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024938](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L302) | BR30_TS20_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024939](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L303) | BR30_TS20_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024940](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L304) | BR30_TS20_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024941](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L305) | BR30_TS20_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024942](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L306) | BR30_TS20_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024945](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L307) | BR30_TS21_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-024946](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L308) | BR30_TS21_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024947](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L309) | BR30_TS21_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024948](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L310) | BR30_TS21_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024949](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L311) | BR30_TS21_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312) | BR30_TS21_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024951](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L313) | BR30_TS21_TC8 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024953](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L314) | BR30_TS22_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-024954](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L315) | BR30_TS22_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024955](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L316) | BR30_TS22_TC3 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024956](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L317) | BR30_TS22_TC4 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024957](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L318) | BR30_TS22_TC5 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024958](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L319) | BR30_TS22_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024959](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L320) | BR30_TS22_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024962](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L321) | BR30_TS23_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification → approved |
| [TC-024963](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L322) | BR30_TS23_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals include it) → approved |
| [TC-024966](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L323) | BR30_TS24_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved |
| [TC-024967](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L324) | BR30_TS24_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals include it) → approved |
| [TC-024970](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L325) | BR30_TS25_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Account Verification → approved |
| [TC-024971](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L326) | BR30_TS25_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals include it) → approved |
| [TC-024974](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L327) | BR30_TS26_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Account Verification → approved |
| [TC-024975](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L328) | BR30_TS26_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Account Verification, then Totals Request (totals include it) → approved |
| [TC-024978](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L329) | BR30_TS27_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Account Verification → approved |
| [TC-024979](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L330) | BR30_TS27_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Account Verification, then Totals Request (totals include it) → approved |
| [TC-024981](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L331) | BR30_TS28_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved |
| [TC-024982](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L332) | BR30_TS28_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals include it) → approved |
| [TC-024991](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L339) | BR30_TS79_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024994](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L341) | BR30_TS80_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024997](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L343) | BR30_TS81_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025000](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L345) | BR30_TS82_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025003](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L347) | BR30_TS83_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025015](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L353) | BR30_TS89_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-025016](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L354) | BR30_TS90_TC1 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-025017](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L355) | BR30_TS91_TC1 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-025018](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L356) | BR30_TS92_TC1 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-025019](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L357) | BR30_TS93_TC1 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-025027](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L363) | BR30_TS29_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-025033](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L369) | BR30_TS94_TC2 | BUYPASS ATL105 Citi Proprietary SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p12"></a>

### 12. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 22 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Citi_Proprietary_Defect_Demo_Sheet.md - Defect 14](Citi_Proprietary_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-024597** (BR30_TS1_TC2) - BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-024597.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024597.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 21 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024603](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L7) | BR30_TS1_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-024611](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L15) | BR30_TS1_TC15 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-024629](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L31) | BR30_TS2_TC2 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-024635](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L36) | BR30_TS2_TC7 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-024643](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L44) | BR30_TS2_TC15 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-024659](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L58) | BR30_TS3_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-024665](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L63) | BR30_TS3_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-024673](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L71) | BR30_TS3_TC14 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-024689](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L85) | BR30_TS4_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-024695](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L90) | BR30_TS4_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-024703](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L98) | BR30_TS4_TC14 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-024719](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L112) | BR30_TS5_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-024725](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L117) | BR30_TS5_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-024733](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L125) | BR30_TS5_TC14 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-024749](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L139) | BR30_TS6_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-024755](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L144) | BR30_TS6_TC6 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-024763](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L152) | BR30_TS6_TC14 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-025020](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358) | BR30_TS21_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-025021](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L359) | BR30_TS2_TC1 | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Required field Terminal Identifier omitted → declined |
| [TC-025022](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L360) | BR30_TS89_TC1 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined |
| [TC-025023](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L361) | BR30_TS87_TC1 | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Chip Fallback Authorization Only Prompt Code one byte over its documented maximum length (4) → declined |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `citi_proprietary:main:20261130-172004-841fc3` (validated 2026-11-30T17:20, status `finalized`).
- Only defects are listed. Not listed here: 7 points to confirm with BUYPASS / SME (107 test cases), 3 kinds of value awaited from the client or at run time (373 test cases), 6 findings the AI review checked and rejected (6 test cases), 360 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Citi_Proprietary_Defect_Demo_Sheet.md](Citi_Proprietary_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key citi_proprietary:main:20261130-172004-841fc3`
