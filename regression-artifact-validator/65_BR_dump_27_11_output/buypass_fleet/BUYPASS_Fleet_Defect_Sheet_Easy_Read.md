# BUYPASS Fleet run 65BR-27-11 - defects explained simply

This is the easy-read version of [BUYPASS_Fleet_Defect_Demo_Sheet.md](BUYPASS_Fleet_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `buypass_fleet`, main part, 380 test cases · run key `buypass_fleet:main:20261130-172005-310d76` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**14 defects** in 378 test cases of the 380 test cases of this part · priority High 11 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-017742 | 1 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-017561 | 18 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-017433 | 58 | not reviewed - the same finding was sent to BUYPASS / SME on TC-017432 |
| 4 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-017361 | 114 | not reviewed - the same finding was rejected on TC-017360 |
| 5 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-017499 | 14 | not reviewed - the same finding was rejected on TC-017498 |
| 6 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-017732 | 2 | not reviewed |
| 7 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p7) | High | TC-017726 | 2 | not reviewed - the same finding was sent to BUYPASS / SME on TC-017383 |
| 8 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-017348 | 262 | not reviewed - the same finding was rejected on TC-017347 |
| 9 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-017487 | 34 | not reviewed - the same finding was rejected on TC-017486 |
| 10 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-017416 | 29 | not reviewed - the same finding was rejected on TC-017377 |
| 11 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-017384 | 3 | not reviewed |
| 12 | [Expected Response Code not stated for a step, or several codes accepted](#p12) | Medium | TC-017369 | 116 | not reviewed - the same finding was sent to BUYPASS / SME on TC-017347 |
| 13 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p13) | Low | TC-017348 | 40 | not reviewed |
| 14 | [The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p14) | Low | TC-017395 | 5 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 2](BUYPASS_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-017742** (BR15_TS5_TC1) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 360](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L360)) |
| **Test data** | **step 1: [TD-TC-017742.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017742.json)** |
| **Where is the issue** | step 1, [TD-TC-017742.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017742.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P5 (TABLE_030_MISSING, not in the worklist): opened TD-TC-017742.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.561 requires it') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-017742.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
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

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 18 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 3](BUYPASS_Fleet_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-017561** (BR15_TS7_TC11) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 191](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L191)) |
| **Test data** | step 1: [TD-TC-017561.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017561.step1.auth-only.json) · step 2: [TD-TC-017561.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017561.step2.completion.json) · **step 3: [TD-TC-017561.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017561.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-017561.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017561.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-017561.step3.totals.json`):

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
| [TC-017562](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L192) | BR15_TS7_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017574](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L203) | BR15_TS8_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017575](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L204) | BR15_TS8_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017587](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L215) | BR15_TS9_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017588](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L216) | BR15_TS9_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017600](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L227) | BR15_TS10_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017601](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L228) | BR15_TS10_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017613](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L239) | BR15_TS11_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017614](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L240) | BR15_TS11_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017625](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L251) | BR15_TS12_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017626](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L252) | BR15_TS12_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017636](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L261) | BR15_TS13_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017645](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L269) | BR15_TS14_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017654](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L277) | BR15_TS15_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017663](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L285) | BR15_TS16_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017672](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L293) | BR15_TS17_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017680](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L301) | BR15_TS18_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 58 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 1](BUYPASS_Fleet_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-017433** (BR15_TS3_TC13) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 77](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L77)) |
| **Test data** | step 1: [TD-TC-017433.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017433.step1.purchase.json) · **step 2: [TD-TC-017433.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017433.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-017433.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017433.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0728` |
| **Expected** | `CardDiscretionaryBlockData` = `2807` - the expiry as YYMM (the original's MMYY `0728` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0728' (July 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2807'; the file repeats '0728', which read as YYMM is month '28' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-017433.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0728",
// expected
"CardDiscretionaryBlockData": "2807",  // INFO: the wire message sends AccountNumber '=' this value: 5562903173938105=0728; D-16: expiry as YYMM - the original's MMYY 0728 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-017432 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-017432.step1.purchase.json and TD-TC-017432.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1029) and repeats 1029, which read in the storage format YYMM is month 29 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to BUYPASS Fleet. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 57 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017434](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L78) | BR15_TS3_TC14 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017435](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L79) | BR15_TS3_TC15 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017441](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L84) | BR15_TS3_TC20 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-017442](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L85) | BR15_TS3_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017443](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L86) | BR15_TS3_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017444](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L87) | BR15_TS3_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017445](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L88) | BR15_TS3_TC24 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017446](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L89) | BR15_TS3_TC25 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017447](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L90) | BR15_TS3_TC26 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017448](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L91) | BR15_TS3_TC27 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017465](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L105) | BR15_TS4_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017466](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L106) | BR15_TS4_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017467](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L107) | BR15_TS4_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017468](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L108) | BR15_TS4_TC14 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017474](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L113) | BR15_TS4_TC19 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-017475](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L114) | BR15_TS4_TC20 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017476](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L115) | BR15_TS4_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017477](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L116) | BR15_TS4_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017478](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L117) | BR15_TS4_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017479](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L118) | BR15_TS4_TC24 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017480](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L119) | BR15_TS4_TC25 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017481](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L120) | BR15_TS4_TC26 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017498](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L134) | BR15_TS5_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017499](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L135) | BR15_TS5_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017500](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L136) | BR15_TS5_TC14 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017501](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L137) | BR15_TS5_TC15 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017505](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L141) | BR15_TS5_TC19 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-017506](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L142) | BR15_TS5_TC20 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017507](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L143) | BR15_TS5_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017508](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L144) | BR15_TS5_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017509](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L145) | BR15_TS5_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017510](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L146) | BR15_TS5_TC24 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017511](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L147) | BR15_TS5_TC25 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017512](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L148) | BR15_TS5_TC26 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017583](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L211) | BR15_TS9_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017584](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L212) | BR15_TS9_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017596](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L223) | BR15_TS10_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017597](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L224) | BR15_TS10_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017609](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L235) | BR15_TS11_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017610](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L236) | BR15_TS11_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017650](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L273) | BR15_TS15_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017651](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L274) | BR15_TS15_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017652](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L275) | BR15_TS15_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-017653](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L276) | BR15_TS15_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017654](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L277) | BR15_TS15_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017659](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L281) | BR15_TS16_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017660](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L282) | BR15_TS16_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017661](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L283) | BR15_TS16_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-017662](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L284) | BR15_TS16_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017663](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L285) | BR15_TS16_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017668](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L289) | BR15_TS17_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017669](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L290) | BR15_TS17_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017670](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L291) | BR15_TS17_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-017671](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L292) | BR15_TS17_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017672](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L293) | BR15_TS17_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017697](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L316) | BR15_TS76_TC2 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017700](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L319) | BR15_TS77_TC2 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p4"></a>

### 4. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 114 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 2](BUYPASS_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-017361** (BR15_TS1_TC14) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 13](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L13)) |
| **Test data** | **step 1: [TD-TC-017361.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017361.step1.purchase.json)** · **step 2: [TD-TC-017361.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017361.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-017361.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017361.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-017361.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-017360 and rejected it (high confidence): Worklist main C2: Opened TD-TC-017360.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a BUYPASS Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 113 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017362](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L14) | BR15_TS1_TC15 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017363](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L15) | BR15_TS1_TC16 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017371](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L22) | BR15_TS1_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017372](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L23) | BR15_TS1_TC24 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017383](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L33) | BR15_TS1_TC34 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-017399](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L47) | BR15_TS2_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017400](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L48) | BR15_TS2_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017401](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L49) | BR15_TS2_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017402](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L50) | BR15_TS2_TC14 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017410](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L57) | BR15_TS2_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017411](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L58) | BR15_TS2_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017432](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L76) | BR15_TS3_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017433](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L77) | BR15_TS3_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017434](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L78) | BR15_TS3_TC14 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017435](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L79) | BR15_TS3_TC15 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017443](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L86) | BR15_TS3_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017444](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L87) | BR15_TS3_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017465](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L105) | BR15_TS4_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017466](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L106) | BR15_TS4_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017467](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L107) | BR15_TS4_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017468](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L108) | BR15_TS4_TC14 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017476](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L115) | BR15_TS4_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017477](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L116) | BR15_TS4_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017498](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L134) | BR15_TS5_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017499](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L135) | BR15_TS5_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017500](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L136) | BR15_TS5_TC14 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017501](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L137) | BR15_TS5_TC15 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017507](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L143) | BR15_TS5_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017508](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L144) | BR15_TS5_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017531](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L163) | BR15_TS6_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017532](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L164) | BR15_TS6_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017533](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L165) | BR15_TS6_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017534](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L166) | BR15_TS6_TC14 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017542](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L173) | BR15_TS6_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017543](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L174) | BR15_TS6_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017554](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L184) | BR15_TS7_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-017555](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L185) | BR15_TS7_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017564](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L193) | BR15_TS7_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-017565](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L194) | BR15_TS7_TC14 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-017567](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L196) | BR15_TS8_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-017568](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L197) | BR15_TS8_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017577](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L205) | BR15_TS8_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-017578](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L206) | BR15_TS8_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-017580](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L208) | BR15_TS9_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-017581](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L209) | BR15_TS9_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017590](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L217) | BR15_TS9_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-017591](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L218) | BR15_TS9_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-017593](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L220) | BR15_TS10_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-017594](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L221) | BR15_TS10_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017603](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L229) | BR15_TS10_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-017604](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L230) | BR15_TS10_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-017606](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L232) | BR15_TS11_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-017607](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L233) | BR15_TS11_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017615](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L241) | BR15_TS11_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-017616](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L242) | BR15_TS11_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-017618](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L244) | BR15_TS12_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-017619](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L245) | BR15_TS12_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017628](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L253) | BR15_TS12_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-017629](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L254) | BR15_TS12_TC13 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-017632](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L257) | BR15_TS13_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017633](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L258) | BR15_TS13_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017635](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L260) | BR15_TS13_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017639](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L263) | BR15_TS13_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-017641](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L265) | BR15_TS14_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017642](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L266) | BR15_TS14_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017644](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L268) | BR15_TS14_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017648](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L271) | BR15_TS14_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-017650](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L273) | BR15_TS15_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017651](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L274) | BR15_TS15_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017653](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L276) | BR15_TS15_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017657](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L279) | BR15_TS15_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-017659](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L281) | BR15_TS16_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017660](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L282) | BR15_TS16_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017662](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L284) | BR15_TS16_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017666](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L287) | BR15_TS16_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-017668](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L289) | BR15_TS17_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017669](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L290) | BR15_TS17_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017671](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L292) | BR15_TS17_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017674](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L295) | BR15_TS17_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-017676](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L297) | BR15_TS18_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017677](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L298) | BR15_TS18_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017679](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L300) | BR15_TS18_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017683](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L303) | BR15_TS18_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-017691](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L310) | BR15_TS74_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017692](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L311) | BR15_TS74_TC4 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-017694](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L313) | BR15_TS75_TC2 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017695](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L314) | BR15_TS75_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-017697](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L316) | BR15_TS76_TC2 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017698](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L317) | BR15_TS76_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-017700](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L319) | BR15_TS77_TC2 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017701](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L320) | BR15_TS77_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-017703](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L322) | BR15_TS78_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017704](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L323) | BR15_TS78_TC4 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-017707](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L326) | BR15_TS79_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-017710](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L329) | BR15_TS80_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-017713](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L332) | BR15_TS81_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-017716](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L335) | BR15_TS82_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-017719](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L338) | BR15_TS83_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-017726](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L344) | BR15_TS1_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-017727](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L345) | BR15_TS15_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Card Discretionary Block Data one byte over its documented maximum length (51) → declined |
| [TC-017728](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L346) | BR15_TS8_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-017729](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L347) | BR15_TS18_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Odometer one byte over its documented maximum length (8) → declined |
| [TC-017730](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L348) | BR15_TS18_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-017731](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L349) | BR15_TS12_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-017732](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L350) | BR15_TS7_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-017733](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L351) | BR15_TS14_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Department # one byte over its documented maximum length (12) → declined |
| [TC-017734](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L352) | BR15_TS3_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Vehicle ID# one byte over its documented maximum length (8) → declined |
| [TC-017735](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L353) | BR15_TS10_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only Product Amount one byte over its documented maximum length (12) → declined |
| [TC-017736](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L354) | BR15_TS16_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-017737](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L355) | BR15_TS15_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-017738](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L356) | BR15_TS74_TC1 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-017741](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L359) | BR15_TS86_TC2 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Customer Data contains a character outside its character type (AN) → declined |
| [TC-017742](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L360) | BR15_TS5_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p5"></a>

### 5. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 14 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 2](BUYPASS_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-017499** (BR15_TS5_TC13) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 135](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L135)) |
| **Test data** | **step 1: [TD-TC-017499.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017499.step1.purchase.json)** · **step 2: [TD-TC-017499.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017499.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-017499.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017499.step1.purchase.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-017499.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
// line 58 - actual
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

**Note:** the AI review checked this same validator finding on TC-017498 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-017498.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a BUYPASS Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 13 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017500](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L136) | BR15_TS5_TC14 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017501](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L137) | BR15_TS5_TC15 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017507](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L143) | BR15_TS5_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017508](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L144) | BR15_TS5_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017606](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L232) | BR15_TS11_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-017607](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L233) | BR15_TS11_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017615](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L241) | BR15_TS11_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-017616](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L242) | BR15_TS11_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-017668](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L289) | BR15_TS17_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017669](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L290) | BR15_TS17_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017671](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L292) | BR15_TS17_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017674](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L295) | BR15_TS17_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-017742](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L360) | BR15_TS5_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p6"></a>

### 6. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 2](BUYPASS_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-017732** (BR15_TS7_TC1) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined ([test case line 350](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L350)) |
| **Test data** | **step 1: [TD-TC-017732.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017732.json)** |
| **Where is the issue** | step 1, [TD-TC-017732.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017732.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-017732.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017738](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L356) | BR15_TS74_TC1 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |

</details>

<a id="p7"></a>

### 7. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 4](BUYPASS_Fleet_Defect_Demo_Sheet.md#d4)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-017726** (BR15_TS1_TC1) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 344](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L344)) |
| **Test data** | step 1: [TD-TC-017726.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017726.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 344](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L344)) → `test_objective` |
| **Actual** | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

**Note:** the AI review checked this same validator finding on TC-017383 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C4: Opened TD-TC-017383.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of BUYPASS Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017742](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L360) | BR15_TS5_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p8"></a>

### 8. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 262 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 6](BUYPASS_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-017348** (BR15_TS1_TC3) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-017348.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017348.json)** |
| **Where is the issue** | step 1, [TD-TC-017348.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017348.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-017348.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-017347 and rejected it (high confidence): Worklist main C5: Opened TD-TC-017347.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a BUYPASS Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 261 test cases with the same defect (ids only - click to open)</summary>

TC-017349 (BR15_TS1_TC4), TC-017350 (BR15_TS1_TC5), TC-017351 (BR15_TS1_TC6), TC-017352 (BR15_TS1_TC7), TC-017353 (BR15_TS1_TC8), TC-017355 (BR15_TS1_TC9), TC-017356 (BR15_TS1_TC10), TC-017357 (BR15_TS1_TC11), TC-017358 (BR15_TS1_TC12), TC-017364 (BR15_TS1_TC17), TC-017366 (BR15_TS1_TC18), TC-017367 (BR15_TS1_TC19), TC-017368 (BR15_TS1_TC20), TC-017369 (BR15_TS1_TC21), TC-017370 (BR15_TS1_TC22), TC-017373 (BR15_TS1_TC25), TC-017374 (BR15_TS1_TC26), TC-017375 (BR15_TS1_TC27), TC-017376 (BR15_TS1_TC28), TC-017377 (BR15_TS1_TC29), TC-017378 (BR15_TS1_TC30), TC-017379 (BR15_TS1_TC31), TC-017381 (BR15_TS1_TC32), TC-017382 (BR15_TS1_TC33), TC-017384 (BR15_TS1_TC35), TC-017385 (BR15_TS1_TC36), TC-017386 (BR15_TS1_TC37), TC-017387 (BR15_TS2_TC1), TC-017388 (BR15_TS2_TC2), TC-017389 (BR15_TS2_TC3), TC-017390 (BR15_TS2_TC4), TC-017391 (BR15_TS2_TC5), TC-017392 (BR15_TS2_TC6), TC-017394 (BR15_TS2_TC7), TC-017395 (BR15_TS2_TC8), TC-017396 (BR15_TS2_TC9), TC-017397 (BR15_TS2_TC10), TC-017403 (BR15_TS2_TC15), TC-017405 (BR15_TS2_TC16), TC-017406 (BR15_TS2_TC17), TC-017407 (BR15_TS2_TC18), TC-017408 (BR15_TS2_TC19), TC-017409 (BR15_TS2_TC20), TC-017412 (BR15_TS2_TC23), TC-017413 (BR15_TS2_TC24), TC-017414 (BR15_TS2_TC25), TC-017415 (BR15_TS2_TC26), TC-017416 (BR15_TS2_TC27), TC-017417 (BR15_TS2_TC28), TC-017418 (BR15_TS2_TC29), TC-017420 (BR15_TS3_TC2), TC-017421 (BR15_TS3_TC3), TC-017422 (BR15_TS3_TC4), TC-017423 (BR15_TS3_TC5), TC-017424 (BR15_TS3_TC6), TC-017425 (BR15_TS3_TC7), TC-017427 (BR15_TS3_TC8), TC-017428 (BR15_TS3_TC9), TC-017429 (BR15_TS3_TC10), TC-017430 (BR15_TS3_TC11), TC-017436 (BR15_TS3_TC16), TC-017438 (BR15_TS3_TC17), TC-017439 (BR15_TS3_TC18), TC-017440 (BR15_TS3_TC19), TC-017441 (BR15_TS3_TC20), TC-017442 (BR15_TS3_TC21), TC-017445 (BR15_TS3_TC24), TC-017446 (BR15_TS3_TC25), TC-017447 (BR15_TS3_TC26), TC-017448 (BR15_TS3_TC27), TC-017449 (BR15_TS3_TC28), TC-017450 (BR15_TS3_TC29), TC-017451 (BR15_TS3_TC30), TC-017453 (BR15_TS4_TC1), TC-017454 (BR15_TS4_TC2), TC-017455 (BR15_TS4_TC3), TC-017456 (BR15_TS4_TC4), TC-017457 (BR15_TS4_TC5), TC-017458 (BR15_TS4_TC6), TC-017460 (BR15_TS4_TC7), TC-017461 (BR15_TS4_TC8), TC-017462 (BR15_TS4_TC9), TC-017463 (BR15_TS4_TC10), TC-017469 (BR15_TS4_TC15), TC-017471 (BR15_TS4_TC16), TC-017472 (BR15_TS4_TC17), TC-017473 (BR15_TS4_TC18), TC-017474 (BR15_TS4_TC19), TC-017475 (BR15_TS4_TC20), TC-017478 (BR15_TS4_TC23), TC-017479 (BR15_TS4_TC24), TC-017480 (BR15_TS4_TC25), TC-017481 (BR15_TS4_TC26), TC-017482 (BR15_TS4_TC27), TC-017483 (BR15_TS4_TC28), TC-017484 (BR15_TS4_TC29), TC-017486 (BR15_TS5_TC2), TC-017487 (BR15_TS5_TC3), TC-017488 (BR15_TS5_TC4), TC-017489 (BR15_TS5_TC5), TC-017490 (BR15_TS5_TC6), TC-017491 (BR15_TS5_TC7), TC-017493 (BR15_TS5_TC8), TC-017494 (BR15_TS5_TC9), TC-017495 (BR15_TS5_TC10), TC-017496 (BR15_TS5_TC11), TC-017502 (BR15_TS5_TC16), TC-017503 (BR15_TS5_TC17), TC-017504 (BR15_TS5_TC18), TC-017505 (BR15_TS5_TC19), TC-017506 (BR15_TS5_TC20), TC-017509 (BR15_TS5_TC23), TC-017510 (BR15_TS5_TC24), TC-017511 (BR15_TS5_TC25), TC-017512 (BR15_TS5_TC26), TC-017513 (BR15_TS5_TC27), TC-017514 (BR15_TS5_TC28), TC-017515 (BR15_TS5_TC29), TC-017518 (BR15_TS5_TC30), TC-017519 (BR15_TS6_TC1), TC-017520 (BR15_TS6_TC2), TC-017521 (BR15_TS6_TC3), TC-017522 (BR15_TS6_TC4), TC-017523 (BR15_TS6_TC5), TC-017524 (BR15_TS6_TC6), TC-017526 (BR15_TS6_TC7), TC-017527 (BR15_TS6_TC8), TC-017528 (BR15_TS6_TC9), TC-017529 (BR15_TS6_TC10), TC-017535 (BR15_TS6_TC15), TC-017537 (BR15_TS6_TC16), TC-017538 (BR15_TS6_TC17), TC-017539 (BR15_TS6_TC18), TC-017540 (BR15_TS6_TC19), TC-017541 (BR15_TS6_TC20), TC-017544 (BR15_TS6_TC23), TC-017545 (BR15_TS6_TC24), TC-017546 (BR15_TS6_TC25), TC-017547 (BR15_TS6_TC26), TC-017548 (BR15_TS6_TC27), TC-017549 (BR15_TS6_TC28), TC-017550 (BR15_TS6_TC29), TC-017552 (BR15_TS7_TC2), TC-017553 (BR15_TS7_TC3), TC-017556 (BR15_TS7_TC6), TC-017557 (BR15_TS7_TC7), TC-017558 (BR15_TS7_TC8), TC-017559 (BR15_TS7_TC9), TC-017560 (BR15_TS7_TC10), TC-017561 (BR15_TS7_TC11), TC-017562 (BR15_TS7_TC12), TC-017566 (BR15_TS8_TC2), TC-017569 (BR15_TS8_TC5), TC-017570 (BR15_TS8_TC6), TC-017571 (BR15_TS8_TC7), TC-017572 (BR15_TS8_TC8), TC-017573 (BR15_TS8_TC9), TC-017574 (BR15_TS8_TC10), TC-017575 (BR15_TS8_TC11), TC-017579 (BR15_TS9_TC1), TC-017582 (BR15_TS9_TC4), TC-017583 (BR15_TS9_TC5), TC-017584 (BR15_TS9_TC6), TC-017585 (BR15_TS9_TC7), TC-017586 (BR15_TS9_TC8), TC-017587 (BR15_TS9_TC9), TC-017588 (BR15_TS9_TC10), TC-017592 (BR15_TS10_TC2), TC-017595 (BR15_TS10_TC5), TC-017596 (BR15_TS10_TC6), TC-017597 (BR15_TS10_TC7), TC-017598 (BR15_TS10_TC8), TC-017599 (BR15_TS10_TC9), TC-017600 (BR15_TS10_TC10), TC-017601 (BR15_TS10_TC11), TC-017605 (BR15_TS11_TC1), TC-017608 (BR15_TS11_TC4), TC-017609 (BR15_TS11_TC5), TC-017610 (BR15_TS11_TC6), TC-017611 (BR15_TS11_TC7), TC-017612 (BR15_TS11_TC8), TC-017613 (BR15_TS11_TC9), TC-017614 (BR15_TS11_TC10), TC-017617 (BR15_TS12_TC2), TC-017620 (BR15_TS12_TC5), TC-017621 (BR15_TS12_TC6), TC-017622 (BR15_TS12_TC7), TC-017623 (BR15_TS12_TC8), TC-017624 (BR15_TS12_TC9), TC-017625 (BR15_TS12_TC10), TC-017626 (BR15_TS12_TC11), TC-017630 (BR15_TS13_TC1), TC-017631 (BR15_TS13_TC2), TC-017634 (BR15_TS13_TC5), TC-017636 (BR15_TS13_TC7), TC-017637 (BR15_TS13_TC8), TC-017640 (BR15_TS14_TC2), TC-017643 (BR15_TS14_TC5), TC-017645 (BR15_TS14_TC7), TC-017646 (BR15_TS14_TC8), TC-017649 (BR15_TS15_TC3), TC-017652 (BR15_TS15_TC6), TC-017654 (BR15_TS15_TC8), TC-017655 (BR15_TS15_TC9), TC-017658 (BR15_TS16_TC2), TC-017661 (BR15_TS16_TC5), TC-017663 (BR15_TS16_TC7), TC-017664 (BR15_TS16_TC8), TC-017667 (BR15_TS17_TC1), TC-017670 (BR15_TS17_TC4), TC-017672 (BR15_TS17_TC6), TC-017673 (BR15_TS17_TC7), TC-017675 (BR15_TS18_TC3), TC-017678 (BR15_TS18_TC6), TC-017680 (BR15_TS18_TC8), TC-017681 (BR15_TS18_TC9), TC-017684 (BR15_TS24_TC1), TC-017685 (BR15_TS25_TC1), TC-017686 (BR15_TS26_TC1), TC-017687 (BR15_TS27_TC1), TC-017688 (BR15_TS28_TC1), TC-017689 (BR15_TS74_TC2), TC-017693 (BR15_TS75_TC1), TC-017696 (BR15_TS76_TC1), TC-017699 (BR15_TS77_TC1), TC-017702 (BR15_TS78_TC2), TC-017705 (BR15_TS79_TC1), TC-017706 (BR15_TS79_TC2), TC-017708 (BR15_TS80_TC1), TC-017709 (BR15_TS80_TC2), TC-017711 (BR15_TS81_TC1), TC-017712 (BR15_TS81_TC2), TC-017714 (BR15_TS82_TC1), TC-017715 (BR15_TS82_TC2), TC-017717 (BR15_TS83_TC1), TC-017718 (BR15_TS83_TC2), TC-017720 (BR15_TS84_TC1), TC-017721 (BR15_TS85_TC1), TC-017722 (BR15_TS86_TC3), TC-017723 (BR15_TS87_TC1), TC-017724 (BR15_TS88_TC1), TC-017743 (BR15_TS19_TC1), TC-017744 (BR15_TS19_TC2), TC-017745 (BR15_TS19_TC3), TC-017746 (BR15_TS19_TC4), TC-017747 (BR15_TS19_TC5), TC-017748 (BR15_TS19_TC6), TC-017749 (BR15_TS20_TC1), TC-017750 (BR15_TS21_TC1), TC-017751 (BR15_TS22_TC1), TC-017752 (BR15_TS23_TC1), TC-017753 (BR15_TS89_TC1), TC-017754 (BR15_TS89_TC2), TC-017755 (BR15_TS89_TC3), TC-017756 (BR15_TS89_TC4), TC-017757 (BR15_TS89_TC5), TC-017758 (BR15_TS89_TC6), TC-017759 (BR15_TS90_TC1), TC-017760 (BR15_TS91_TC1), TC-017761 (BR15_TS92_TC1), TC-017762 (BR15_TS93_TC1)

</details>

<a id="p9"></a>

### 9. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 34 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 6](BUYPASS_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-017487** (BR15_TS5_TC3) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L125)) |
| **Test data** | **step 1: [TD-TC-017487.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017487.json)** |
| **Where is the issue** | step 1, [TD-TC-017487.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017487.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-017487.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
// line 58 - actual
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

**Note:** the AI review checked this same validator finding on TC-017486 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-017486.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a BUYPASS Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 33 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017488](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L126) | BR15_TS5_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved |
| [TC-017489](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L127) | BR15_TS5_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-017490](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L128) | BR15_TS5_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-017491](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L129) | BR15_TS5_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-017493](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L130) | BR15_TS5_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-017494](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L131) | BR15_TS5_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-017495](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L132) | BR15_TS5_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-017496](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L133) | BR15_TS5_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-017502](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L138) | BR15_TS5_TC16 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-017503](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L139) | BR15_TS5_TC17 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-017504](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L140) | BR15_TS5_TC18 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Fleet Data Segment sent → approved |
| [TC-017505](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L141) | BR15_TS5_TC19 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-017506](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L142) | BR15_TS5_TC20 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017509](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L145) | BR15_TS5_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017510](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L146) | BR15_TS5_TC24 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017511](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L147) | BR15_TS5_TC25 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017512](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L148) | BR15_TS5_TC26 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017513](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L149) | BR15_TS5_TC27 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017514](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L150) | BR15_TS5_TC28 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-017515](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L151) | BR15_TS5_TC29 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-017518](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L152) | BR15_TS5_TC30 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-017605](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L231) | BR15_TS11_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-017608](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L234) | BR15_TS11_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-017609](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L235) | BR15_TS11_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017610](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L236) | BR15_TS11_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017611](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L237) | BR15_TS11_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-017612](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L238) | BR15_TS11_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-017613](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L239) | BR15_TS11_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017614](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L240) | BR15_TS11_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017667](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L288) | BR15_TS17_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-017670](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L291) | BR15_TS17_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-017672](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L293) | BR15_TS17_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017673](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L294) | BR15_TS17_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p10"></a>

### 10. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 29 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 6](BUYPASS_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-017416** (BR15_TS2_TC27) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 63](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L63)) |
| **Test data** | step 1: [TD-TC-017416.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017416.step1.purchase.json) · **step 2: [TD-TC-017416.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017416.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-017416.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017416.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `FL  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'FL  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-017416.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-017377 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-017377.step1.purchase.json, TD-TC-017377.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 28 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017449](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L92) | BR15_TS3_TC28 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017482](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L121) | BR15_TS4_TC27 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017513](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L149) | BR15_TS5_TC27 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017548](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L179) | BR15_TS6_TC27 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017561](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L191) | BR15_TS7_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017562](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L192) | BR15_TS7_TC12 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017574](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L203) | BR15_TS8_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017575](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L204) | BR15_TS8_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017587](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L215) | BR15_TS9_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017588](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L216) | BR15_TS9_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017600](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L227) | BR15_TS10_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017601](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L228) | BR15_TS10_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017613](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L239) | BR15_TS11_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017614](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L240) | BR15_TS11_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017625](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L251) | BR15_TS12_TC10 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017626](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L252) | BR15_TS12_TC11 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017636](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L261) | BR15_TS13_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017637](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L262) | BR15_TS13_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017645](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L269) | BR15_TS14_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017646](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L270) | BR15_TS14_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017654](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L277) | BR15_TS15_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017655](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L278) | BR15_TS15_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017663](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L285) | BR15_TS16_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017664](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L286) | BR15_TS16_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017672](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L293) | BR15_TS17_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017673](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L294) | BR15_TS17_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017680](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L301) | BR15_TS18_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017681](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L302) | BR15_TS18_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 6](BUYPASS_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-017384** (BR15_TS1_TC35) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved ([test case line 34](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L34)) |
| **Test data** | **step 1: [TD-TC-017384.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017384.json)** |
| **Where is the issue** | step 1, [TD-TC-017384.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017384.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a cancellation. |

**The test data lines - actual, then expected** (`TD-TC-017384.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type 'S' = Cancellation; Card Type '001' = see Appendix E.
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
| [TC-017746](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L364) | BR15_TS19_TC4 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-017756](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L374) | BR15_TS89_TC4 | BUYPASS ATL105 BUYPASS Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p12"></a>

### 12. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 116 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 11](BUYPASS_Fleet_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-017369** (BR15_TS1_TC21) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 20](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L20)) |
| **Test data** | step 1: [TD-TC-017369.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017369.step1.purchase.json) · step 2: [TD-TC-017369.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017369.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 20](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L20)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-017347 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-017347.step1.purchase.json, TD-TC-017347.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 115 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017370](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L21) | BR15_TS1_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017371](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L22) | BR15_TS1_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017373](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L24) | BR15_TS1_TC25 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017374](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L25) | BR15_TS1_TC26 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017375](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L26) | BR15_TS1_TC27 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017376](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L27) | BR15_TS1_TC28 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017384](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L34) | BR15_TS1_TC35 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-017385](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L35) | BR15_TS1_TC36 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → approved |
| [TC-017386](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L36) | BR15_TS1_TC37 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-017408](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L55) | BR15_TS2_TC19 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-017409](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L56) | BR15_TS2_TC20 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017410](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L57) | BR15_TS2_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017412](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L59) | BR15_TS2_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017413](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L60) | BR15_TS2_TC24 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017414](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L61) | BR15_TS2_TC25 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017415](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L62) | BR15_TS2_TC26 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017441](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L84) | BR15_TS3_TC20 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-017442](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L85) | BR15_TS3_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017443](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L86) | BR15_TS3_TC22 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017445](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L88) | BR15_TS3_TC24 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017446](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L89) | BR15_TS3_TC25 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017447](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L90) | BR15_TS3_TC26 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017448](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L91) | BR15_TS3_TC27 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017474](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L113) | BR15_TS4_TC19 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-017475](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L114) | BR15_TS4_TC20 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017476](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L115) | BR15_TS4_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017478](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L117) | BR15_TS4_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017479](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L118) | BR15_TS4_TC24 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017480](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L119) | BR15_TS4_TC25 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017481](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L120) | BR15_TS4_TC26 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017505](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L141) | BR15_TS5_TC19 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-017506](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L142) | BR15_TS5_TC20 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017507](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L143) | BR15_TS5_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017509](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L145) | BR15_TS5_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017510](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L146) | BR15_TS5_TC24 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017511](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L147) | BR15_TS5_TC25 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017512](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L148) | BR15_TS5_TC26 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017540](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L171) | BR15_TS6_TC19 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-017541](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L172) | BR15_TS6_TC20 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017542](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L173) | BR15_TS6_TC21 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017544](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L175) | BR15_TS6_TC23 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017545](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L176) | BR15_TS6_TC24 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017546](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L177) | BR15_TS6_TC25 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017547](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L178) | BR15_TS6_TC26 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017557](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L187) | BR15_TS7_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017558](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L188) | BR15_TS7_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017570](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L199) | BR15_TS8_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017571](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L200) | BR15_TS8_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017583](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L211) | BR15_TS9_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017584](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L212) | BR15_TS9_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017596](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L223) | BR15_TS10_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017597](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L224) | BR15_TS10_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017609](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L235) | BR15_TS11_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017610](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L236) | BR15_TS11_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017621](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L247) | BR15_TS12_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017622](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L248) | BR15_TS12_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017630](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L255) | BR15_TS13_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-017631](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L256) | BR15_TS13_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-017632](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L257) | BR15_TS13_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017633](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L258) | BR15_TS13_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017634](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L259) | BR15_TS13_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-017635](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L260) | BR15_TS13_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017636](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L261) | BR15_TS13_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017637](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L262) | BR15_TS13_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017640](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L264) | BR15_TS14_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-017641](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L265) | BR15_TS14_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017642](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L266) | BR15_TS14_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017643](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L267) | BR15_TS14_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-017644](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L268) | BR15_TS14_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017645](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L269) | BR15_TS14_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017646](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L270) | BR15_TS14_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017649](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L272) | BR15_TS15_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-017650](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L273) | BR15_TS15_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017651](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L274) | BR15_TS15_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017652](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L275) | BR15_TS15_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-017653](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L276) | BR15_TS15_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017654](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L277) | BR15_TS15_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017655](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L278) | BR15_TS15_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017658](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L280) | BR15_TS16_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-017659](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L281) | BR15_TS16_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017660](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L282) | BR15_TS16_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017661](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L283) | BR15_TS16_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-017662](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L284) | BR15_TS16_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017663](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L285) | BR15_TS16_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017664](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L286) | BR15_TS16_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017667](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L288) | BR15_TS17_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-017668](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L289) | BR15_TS17_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017669](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L290) | BR15_TS17_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017670](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L291) | BR15_TS17_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-017671](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L292) | BR15_TS17_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017672](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L293) | BR15_TS17_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017673](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L294) | BR15_TS17_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017675](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L296) | BR15_TS18_TC3 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-017676](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L297) | BR15_TS18_TC4 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-017677](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L298) | BR15_TS18_TC5 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017678](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L299) | BR15_TS18_TC6 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-017679](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L300) | BR15_TS18_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017680](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L301) | BR15_TS18_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017681](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L302) | BR15_TS18_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017691](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L310) | BR15_TS74_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017694](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L313) | BR15_TS75_TC2 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017697](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L316) | BR15_TS76_TC2 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017700](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L319) | BR15_TS77_TC2 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017703](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L322) | BR15_TS78_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017720](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L339) | BR15_TS84_TC1 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-017721](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L340) | BR15_TS85_TC1 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-017722](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L341) | BR15_TS86_TC3 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-017723](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L342) | BR15_TS87_TC1 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-017724](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L343) | BR15_TS88_TC1 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-017746](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L364) | BR15_TS19_TC4 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-017747](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L365) | BR15_TS19_TC5 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Hospitality POS Magnetic Stripe Balance Inquiry (support to confirm) → approved |
| [TC-017748](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L366) | BR15_TS19_TC6 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Hospitality POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-017756](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L374) | BR15_TS89_TC4 | BUYPASS ATL105 BUYPASS Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-017757](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L375) | BR15_TS89_TC5 | BUYPASS ATL105 BUYPASS Fleet SAMPLE MCC 5542 POS Magnetic Stripe Balance Inquiry (support to confirm) → approved |
| [TC-017758](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L376) | BR15_TS89_TC6 | BUYPASS ATL105 BUYPASS Fleet SAMPLE MCC 5542 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |

</details>

<a id="p13"></a>

### 13. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 40 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 14](BUYPASS_Fleet_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-017348** (BR15_TS1_TC3) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-017348.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017348.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 39 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017355](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L8) | BR15_TS1_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-017364](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L16) | BR15_TS1_TC17 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-017387](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L37) | BR15_TS2_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-017394](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L43) | BR15_TS2_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-017395](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L44) | BR15_TS2_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved |
| [TC-017403](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L51) | BR15_TS2_TC15 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-017420](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L66) | BR15_TS3_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-017427](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L72) | BR15_TS3_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-017428](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L73) | BR15_TS3_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved |
| [TC-017436](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L80) | BR15_TS3_TC16 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-017453](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L95) | BR15_TS4_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-017460](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L101) | BR15_TS4_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-017461](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L102) | BR15_TS4_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved |
| [TC-017469](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L109) | BR15_TS4_TC15 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-017486](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L124) | BR15_TS5_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-017493](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L130) | BR15_TS5_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-017494](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L131) | BR15_TS5_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-017502](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L138) | BR15_TS5_TC16 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-017519](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L153) | BR15_TS6_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-017526](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L159) | BR15_TS6_TC7 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-017527](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L160) | BR15_TS6_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved |
| [TC-017535](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L167) | BR15_TS6_TC15 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-017726](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L344) | BR15_TS1_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-017727](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L345) | BR15_TS15_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Card Discretionary Block Data one byte over its documented maximum length (51) → declined |
| [TC-017728](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L346) | BR15_TS8_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-017729](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L347) | BR15_TS18_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Odometer one byte over its documented maximum length (8) → declined |
| [TC-017730](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L348) | BR15_TS18_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-017731](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L349) | BR15_TS12_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-017732](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L350) | BR15_TS7_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-017733](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L351) | BR15_TS14_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Department # one byte over its documented maximum length (12) → declined |
| [TC-017734](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L352) | BR15_TS3_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Vehicle ID# one byte over its documented maximum length (8) → declined |
| [TC-017735](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L353) | BR15_TS10_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Authorization Only Product Amount one byte over its documented maximum length (12) → declined |
| [TC-017736](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L354) | BR15_TS16_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-017737](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L355) | BR15_TS15_TC2 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-017738](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L356) | BR15_TS74_TC1 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-017739](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L357) | BR15_TS78_TC1 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture Required field Prompt Code omitted → declined |
| [TC-017740](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L358) | BR15_TS86_TC1 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |
| [TC-017741](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L359) | BR15_TS86_TC2 | BUYPASS ATL105 BUYPASS Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Customer Data contains a character outside its character type (AN) → declined |
| [TC-017742](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L360) | BR15_TS5_TC1 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p14"></a>

### 14. The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** Low · **Defect id:** Q-02 / QUOTE_PAGE_DRIFT · technical details: [BUYPASS_Fleet_Defect_Demo_Sheet.md - Defect 14](BUYPASS_Fleet_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-017395** (BR15_TS2_TC8) - BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved ([test case line 44](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L44)) |
| **Test data** | step 1: [TD-TC-017395.json](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_data/TD-TC-017395.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 44](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L44)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = p.583: "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." |
| **Expected** | Cite p.584 instead of p.583. |
| **What is the issue** | The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584). |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017428](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L73) | BR15_TS3_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved |
| [TC-017461](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L102) | BR15_TS4_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved |
| [TC-017494](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L131) | BR15_TS5_TC9 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-017527](../../../../../../../Downloads/65_BR_dump_27_11/buypass_fleet/test_cases/test_cases.jsonl#L160) | BR15_TS6_TC8 | BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `buypass_fleet:main:20261130-172005-310d76` (validated 2026-11-30T17:20, status `finalized`).
- Only defects are listed. Not listed here: 7 points to confirm with BUYPASS / SME (84 test cases), 3 kinds of value awaited from the client or at run time (379 test cases), 6 findings the AI review checked and rejected (6 test cases), 312 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [BUYPASS_Fleet_Defect_Demo_Sheet.md](BUYPASS_Fleet_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key buypass_fleet:main:20261130-172005-310d76`
