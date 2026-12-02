# Cardlock (BP PayPoint) Fleet run 65BR-27-11 - defects explained simply

This is the easy-read version of [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `cardlock_bp_paypoint_fleet`, main part, 378 test cases · run key `cardlock_bp_paypoint_fleet:main:20261130-172350-9db773` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**13 defects** in 376 test cases of the 378 test cases of this part · priority High 11 · Medium 1 · Low 1

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-024163 | 1 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-023982 | 18 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-023854 | 58 | not reviewed - the same finding was sent to BUYPASS / SME on TC-023853 |
| 4 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-023782 | 115 | not reviewed - the same finding was rejected on TC-023781 |
| 5 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-023920 | 14 | not reviewed - the same finding was rejected on TC-023919 |
| 6 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-024153 | 2 | not reviewed |
| 7 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p7) | High | TC-024147 | 2 | not reviewed - the same finding was sent to BUYPASS / SME on TC-023804 |
| 8 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-023769 | 259 | not reviewed - the same finding was rejected on TC-023768 |
| 9 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-023908 | 34 | not reviewed - the same finding was rejected on TC-023907 |
| 10 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-023837 | 29 | not reviewed - the same finding was rejected on TC-023798 |
| 11 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-023805 | 3 | not reviewed |
| 12 | [Expected Response Code not stated for a step, or several codes accepted](#p12) | Medium | TC-023790 | 113 | not reviewed - the same finding was sent to BUYPASS / SME on TC-023768 |
| 13 | [ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#p13) | Low | TC-023769 | 35 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 2](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-024163** (BR28_TS5_TC1) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 360](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360)) |
| **Test data** | **step 1: [TD-TC-024163.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-024163.json)** |
| **Where is the issue** | step 1, [TD-TC-024163.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-024163.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P5 (TABLE_030_MISSING, not in the worklist): opened TD-TC-024163.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.561 requires it') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-024163.json`):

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

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 18 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 3](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-023982** (BR28_TS7_TC11) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 191](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191)) |
| **Test data** | step 1: [TD-TC-023982.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023982.step1.auth-only.json) · step 2: [TD-TC-023982.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023982.step2.completion.json) · **step 3: [TD-TC-023982.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023982.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-023982.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023982.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-023982.step3.totals.json`):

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
| [TC-023983](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L192) | BR28_TS7_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-023995](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) | BR28_TS8_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-023996](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L204) | BR28_TS8_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024008](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L215) | BR28_TS9_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024009](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L216) | BR28_TS9_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024021](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L227) | BR28_TS10_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024022](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L228) | BR28_TS10_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024034](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239) | BR28_TS11_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024035](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240) | BR28_TS11_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024046](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L251) | BR28_TS12_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024047](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L252) | BR28_TS12_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024057](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L261) | BR28_TS13_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024066](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L269) | BR28_TS14_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024075](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277) | BR28_TS15_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024084](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285) | BR28_TS16_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024093](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293) | BR28_TS17_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024101](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L301) | BR28_TS18_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 58 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 1](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-023854** (BR28_TS3_TC13) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 77](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L77)) |
| **Test data** | step 1: [TD-TC-023854.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023854.step1.purchase.json) · **step 2: [TD-TC-023854.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023854.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-023854.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023854.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0127` |
| **Expected** | `CardDiscretionaryBlockData` = `2701` - the expiry as YYMM (the original's MMYY `0127` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0127' (January 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2701'; the file repeats '0127', which read as YYMM is month '27' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-023854.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0127",
// expected
"CardDiscretionaryBlockData": "2701",  // INFO: the wire message sends AccountNumber '=' this value: 5567879295034301=0127; D-16: expiry as YYMM - the original's MMYY 0127 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-023853 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-023853.step1.purchase.json and TD-TC-023853.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0732) and repeats 0732, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to Cardlock (BP PayPoint) Fleet. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 57 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-023855](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L78) | BR28_TS3_TC14 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023856](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L79) | BR28_TS3_TC15 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023862](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L84) | BR28_TS3_TC20 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-023863](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L85) | BR28_TS3_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-023864](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L86) | BR28_TS3_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023865](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L87) | BR28_TS3_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-023866](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L88) | BR28_TS3_TC24 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-023867](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L89) | BR28_TS3_TC25 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-023868](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L90) | BR28_TS3_TC26 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-023869](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L91) | BR28_TS3_TC27 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-023886](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105) | BR28_TS4_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023887](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L106) | BR28_TS4_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023888](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L107) | BR28_TS4_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023889](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L108) | BR28_TS4_TC14 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023895](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L113) | BR28_TS4_TC19 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-023896](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L114) | BR28_TS4_TC20 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-023897](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L115) | BR28_TS4_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023898](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L116) | BR28_TS4_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-023899](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L117) | BR28_TS4_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-023900](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L118) | BR28_TS4_TC24 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-023901](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L119) | BR28_TS4_TC25 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-023902](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L120) | BR28_TS4_TC26 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-023919](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) | BR28_TS5_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023920](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135) | BR28_TS5_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023921](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L136) | BR28_TS5_TC14 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023922](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137) | BR28_TS5_TC15 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023926](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141) | BR28_TS5_TC19 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-023927](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142) | BR28_TS5_TC20 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-023928](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143) | BR28_TS5_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023929](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L144) | BR28_TS5_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-023930](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145) | BR28_TS5_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-023931](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146) | BR28_TS5_TC24 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-023932](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147) | BR28_TS5_TC25 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-023933](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148) | BR28_TS5_TC26 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024004](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L211) | BR28_TS9_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024005](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L212) | BR28_TS9_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024017](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L223) | BR28_TS10_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024018](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L224) | BR28_TS10_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024030](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235) | BR28_TS11_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024031](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236) | BR28_TS11_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024071](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L273) | BR28_TS15_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024072](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L274) | BR28_TS15_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024073](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L275) | BR28_TS15_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024074](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L276) | BR28_TS15_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024075](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277) | BR28_TS15_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024080](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L281) | BR28_TS16_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024081](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L282) | BR28_TS16_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024082](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L283) | BR28_TS16_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024083](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L284) | BR28_TS16_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024084](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285) | BR28_TS16_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024089](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289) | BR28_TS17_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024090](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290) | BR28_TS17_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024091](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L291) | BR28_TS17_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024092](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292) | BR28_TS17_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024093](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293) | BR28_TS17_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024118](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L316) | BR28_TS76_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024121](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L319) | BR28_TS77_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p4"></a>

### 4. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 115 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 2](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-023782** (BR28_TS1_TC14) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 13](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L13)) |
| **Test data** | **step 1: [TD-TC-023782.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023782.step1.purchase.json)** · **step 2: [TD-TC-023782.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023782.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-023782.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023782.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-023782.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-023781 and rejected it (high confidence): Worklist main C2: Opened TD-TC-023781.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Cardlock (BP PayPoint) Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 114 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-023783](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L14) | BR28_TS1_TC15 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023784](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L15) | BR28_TS1_TC16 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023792](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L22) | BR28_TS1_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023793](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L23) | BR28_TS1_TC24 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-023804](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33) | BR28_TS1_TC34 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-023806](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L35) | BR28_TS1_TC36 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-023820](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L47) | BR28_TS2_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023821](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L48) | BR28_TS2_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023822](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L49) | BR28_TS2_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023823](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L50) | BR28_TS2_TC14 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023831](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L57) | BR28_TS2_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023832](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L58) | BR28_TS2_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-023853](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76) | BR28_TS3_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023854](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L77) | BR28_TS3_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023855](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L78) | BR28_TS3_TC14 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023856](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L79) | BR28_TS3_TC15 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023864](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L86) | BR28_TS3_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023865](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L87) | BR28_TS3_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-023886](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105) | BR28_TS4_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023887](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L106) | BR28_TS4_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023888](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L107) | BR28_TS4_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023889](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L108) | BR28_TS4_TC14 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023897](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L115) | BR28_TS4_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023898](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L116) | BR28_TS4_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-023919](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) | BR28_TS5_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023920](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135) | BR28_TS5_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023921](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L136) | BR28_TS5_TC14 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023922](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137) | BR28_TS5_TC15 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023928](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143) | BR28_TS5_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023929](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L144) | BR28_TS5_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-023952](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L163) | BR28_TS6_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023953](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L164) | BR28_TS6_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023954](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L165) | BR28_TS6_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023955](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L166) | BR28_TS6_TC14 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023963](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L173) | BR28_TS6_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023964](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L174) | BR28_TS6_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-023975](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L184) | BR28_TS7_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-023976](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L185) | BR28_TS7_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023985](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L193) | BR28_TS7_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-023986](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L194) | BR28_TS7_TC14 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-023988](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L196) | BR28_TS8_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-023989](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L197) | BR28_TS8_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023998](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L205) | BR28_TS8_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-023999](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L206) | BR28_TS8_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-024001](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L208) | BR28_TS9_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024002](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L209) | BR28_TS9_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024011](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L217) | BR28_TS9_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024012](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L218) | BR28_TS9_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-024014](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L220) | BR28_TS10_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024015](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L221) | BR28_TS10_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024024](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L229) | BR28_TS10_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024025](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L230) | BR28_TS10_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-024027](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L232) | BR28_TS11_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024028](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L233) | BR28_TS11_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024036](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L241) | BR28_TS11_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024037](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L242) | BR28_TS11_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-024039](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L244) | BR28_TS12_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024040](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L245) | BR28_TS12_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024049](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L253) | BR28_TS12_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024050](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L254) | BR28_TS12_TC13 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-024053](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L257) | BR28_TS13_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024054](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L258) | BR28_TS13_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024056](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L260) | BR28_TS13_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024060](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L263) | BR28_TS13_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-024062](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L265) | BR28_TS14_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024063](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L266) | BR28_TS14_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024065](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L268) | BR28_TS14_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024069](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L271) | BR28_TS14_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-024071](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L273) | BR28_TS15_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024072](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L274) | BR28_TS15_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024074](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L276) | BR28_TS15_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024078](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L279) | BR28_TS15_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-024080](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L281) | BR28_TS16_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024081](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L282) | BR28_TS16_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024083](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L284) | BR28_TS16_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024087](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L287) | BR28_TS16_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-024089](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289) | BR28_TS17_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024090](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290) | BR28_TS17_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024092](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292) | BR28_TS17_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024095](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L295) | BR28_TS17_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-024097](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L297) | BR28_TS18_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024098](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L298) | BR28_TS18_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024100](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L300) | BR28_TS18_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024104](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L303) | BR28_TS18_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-024112](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L310) | BR28_TS74_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024113](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L311) | BR28_TS74_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-024115](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L313) | BR28_TS75_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024116](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L314) | BR28_TS75_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-024118](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L316) | BR28_TS76_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024119](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L317) | BR28_TS76_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-024121](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L319) | BR28_TS77_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024122](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L320) | BR28_TS77_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-024124](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L322) | BR28_TS78_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024125](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L323) | BR28_TS78_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-024128](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L326) | BR28_TS79_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-024131](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L329) | BR28_TS80_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-024134](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L332) | BR28_TS81_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-024137](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L335) | BR28_TS82_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-024140](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L338) | BR28_TS83_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-024147](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344) | BR28_TS1_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-024148](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L345) | BR28_TS15_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Card Discretionary Block Data one byte over its documented maximum length (51) → declined |
| [TC-024149](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L346) | BR28_TS8_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-024150](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L347) | BR28_TS18_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Odometer one byte over its documented maximum length (8) → declined |
| [TC-024151](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L348) | BR28_TS18_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-024152](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L349) | BR28_TS12_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-024153](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) | BR28_TS7_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-024154](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L351) | BR28_TS14_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Department # one byte over its documented maximum length (12) → declined |
| [TC-024155](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L352) | BR28_TS3_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Vehicle ID# one byte over its documented maximum length (8) → declined |
| [TC-024156](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L353) | BR28_TS10_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only Product Amount one byte over its documented maximum length (12) → declined |
| [TC-024157](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L354) | BR28_TS16_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-024158](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L355) | BR28_TS15_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-024159](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L356) | BR28_TS74_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-024162](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L359) | BR28_TS86_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Customer Data contains a character outside its character type (AN) → declined |
| [TC-024163](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) | BR28_TS5_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p5"></a>

### 5. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 14 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 2](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-023920** (BR28_TS5_TC13) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 135](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135)) |
| **Test data** | **step 1: [TD-TC-023920.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023920.step1.purchase.json)** · **step 2: [TD-TC-023920.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023920.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-023920.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023920.step1.purchase.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-023920.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-023919 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-023919.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Cardlock (BP PayPoint) Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 13 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-023921](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L136) | BR28_TS5_TC14 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-023922](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137) | BR28_TS5_TC15 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-023928](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143) | BR28_TS5_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023929](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L144) | BR28_TS5_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024027](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L232) | BR28_TS11_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024028](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L233) | BR28_TS11_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024036](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L241) | BR28_TS11_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024037](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L242) | BR28_TS11_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-024089](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289) | BR28_TS17_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024090](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290) | BR28_TS17_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024092](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292) | BR28_TS17_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024095](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L295) | BR28_TS17_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-024163](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) | BR28_TS5_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p6"></a>

### 6. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 2](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-024153** (BR28_TS7_TC1) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined ([test case line 350](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350)) |
| **Test data** | **step 1: [TD-TC-024153.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-024153.json)** |
| **Where is the issue** | step 1, [TD-TC-024153.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-024153.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-024153.json`):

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
| [TC-024159](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L356) | BR28_TS74_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |

</details>

<a id="p7"></a>

### 7. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 4](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d4)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-024147** (BR28_TS1_TC1) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 344](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344)) |
| **Test data** | step 1: [TD-TC-024147.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-024147.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 344](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344)) → `test_objective` |
| **Actual** | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

**Note:** the AI review checked this same validator finding on TC-023804 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C4: Opened TD-TC-023804.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Cardlock (BP PayPoint) Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024163](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) | BR28_TS5_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p8"></a>

### 8. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 259 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 6](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-023769** (BR28_TS1_TC3) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-023769.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023769.json)** |
| **Where is the issue** | step 1, [TD-TC-023769.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023769.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-023769.json`):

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

**Note:** the AI review checked this same validator finding on TC-023768 and rejected it (high confidence): Worklist main C5: Opened TD-TC-023768.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Cardlock (BP PayPoint) Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 258 test cases with the same defect (ids only - click to open)</summary>

TC-023770 (BR28_TS1_TC4), TC-023771 (BR28_TS1_TC5), TC-023772 (BR28_TS1_TC6), TC-023773 (BR28_TS1_TC7), TC-023774 (BR28_TS1_TC8), TC-023776 (BR28_TS1_TC9), TC-023777 (BR28_TS1_TC10), TC-023778 (BR28_TS1_TC11), TC-023779 (BR28_TS1_TC12), TC-023785 (BR28_TS1_TC17), TC-023787 (BR28_TS1_TC18), TC-023788 (BR28_TS1_TC19), TC-023789 (BR28_TS1_TC20), TC-023790 (BR28_TS1_TC21), TC-023791 (BR28_TS1_TC22), TC-023794 (BR28_TS1_TC25), TC-023795 (BR28_TS1_TC26), TC-023796 (BR28_TS1_TC27), TC-023797 (BR28_TS1_TC28), TC-023798 (BR28_TS1_TC29), TC-023799 (BR28_TS1_TC30), TC-023800 (BR28_TS1_TC31), TC-023802 (BR28_TS1_TC32), TC-023803 (BR28_TS1_TC33), TC-023805 (BR28_TS1_TC35), TC-023807 (BR28_TS1_TC37), TC-023808 (BR28_TS2_TC1), TC-023809 (BR28_TS2_TC2), TC-023810 (BR28_TS2_TC3), TC-023811 (BR28_TS2_TC4), TC-023812 (BR28_TS2_TC5), TC-023813 (BR28_TS2_TC6), TC-023815 (BR28_TS2_TC7), TC-023816 (BR28_TS2_TC8), TC-023817 (BR28_TS2_TC9), TC-023818 (BR28_TS2_TC10), TC-023824 (BR28_TS2_TC15), TC-023826 (BR28_TS2_TC16), TC-023827 (BR28_TS2_TC17), TC-023828 (BR28_TS2_TC18), TC-023829 (BR28_TS2_TC19), TC-023830 (BR28_TS2_TC20), TC-023833 (BR28_TS2_TC23), TC-023834 (BR28_TS2_TC24), TC-023835 (BR28_TS2_TC25), TC-023836 (BR28_TS2_TC26), TC-023837 (BR28_TS2_TC27), TC-023838 (BR28_TS2_TC28), TC-023839 (BR28_TS2_TC29), TC-023841 (BR28_TS3_TC2), TC-023842 (BR28_TS3_TC3), TC-023843 (BR28_TS3_TC4), TC-023844 (BR28_TS3_TC5), TC-023845 (BR28_TS3_TC6), TC-023846 (BR28_TS3_TC7), TC-023848 (BR28_TS3_TC8), TC-023849 (BR28_TS3_TC9), TC-023850 (BR28_TS3_TC10), TC-023851 (BR28_TS3_TC11), TC-023857 (BR28_TS3_TC16), TC-023859 (BR28_TS3_TC17), TC-023860 (BR28_TS3_TC18), TC-023861 (BR28_TS3_TC19), TC-023862 (BR28_TS3_TC20), TC-023863 (BR28_TS3_TC21), TC-023866 (BR28_TS3_TC24), TC-023867 (BR28_TS3_TC25), TC-023868 (BR28_TS3_TC26), TC-023869 (BR28_TS3_TC27), TC-023870 (BR28_TS3_TC28), TC-023871 (BR28_TS3_TC29), TC-023872 (BR28_TS3_TC30), TC-023874 (BR28_TS4_TC1), TC-023875 (BR28_TS4_TC2), TC-023876 (BR28_TS4_TC3), TC-023877 (BR28_TS4_TC4), TC-023878 (BR28_TS4_TC5), TC-023879 (BR28_TS4_TC6), TC-023881 (BR28_TS4_TC7), TC-023882 (BR28_TS4_TC8), TC-023883 (BR28_TS4_TC9), TC-023884 (BR28_TS4_TC10), TC-023890 (BR28_TS4_TC15), TC-023892 (BR28_TS4_TC16), TC-023893 (BR28_TS4_TC17), TC-023894 (BR28_TS4_TC18), TC-023895 (BR28_TS4_TC19), TC-023896 (BR28_TS4_TC20), TC-023899 (BR28_TS4_TC23), TC-023900 (BR28_TS4_TC24), TC-023901 (BR28_TS4_TC25), TC-023902 (BR28_TS4_TC26), TC-023903 (BR28_TS4_TC27), TC-023904 (BR28_TS4_TC28), TC-023905 (BR28_TS4_TC29), TC-023907 (BR28_TS5_TC2), TC-023908 (BR28_TS5_TC3), TC-023909 (BR28_TS5_TC4), TC-023910 (BR28_TS5_TC5), TC-023911 (BR28_TS5_TC6), TC-023912 (BR28_TS5_TC7), TC-023914 (BR28_TS5_TC8), TC-023915 (BR28_TS5_TC9), TC-023916 (BR28_TS5_TC10), TC-023917 (BR28_TS5_TC11), TC-023923 (BR28_TS5_TC16), TC-023924 (BR28_TS5_TC17), TC-023925 (BR28_TS5_TC18), TC-023926 (BR28_TS5_TC19), TC-023927 (BR28_TS5_TC20), TC-023930 (BR28_TS5_TC23), TC-023931 (BR28_TS5_TC24), TC-023932 (BR28_TS5_TC25), TC-023933 (BR28_TS5_TC26), TC-023934 (BR28_TS5_TC27), TC-023935 (BR28_TS5_TC28), TC-023936 (BR28_TS5_TC29), TC-023939 (BR28_TS5_TC30), TC-023940 (BR28_TS6_TC1), TC-023941 (BR28_TS6_TC2), TC-023942 (BR28_TS6_TC3), TC-023943 (BR28_TS6_TC4), TC-023944 (BR28_TS6_TC5), TC-023945 (BR28_TS6_TC6), TC-023947 (BR28_TS6_TC7), TC-023948 (BR28_TS6_TC8), TC-023949 (BR28_TS6_TC9), TC-023950 (BR28_TS6_TC10), TC-023956 (BR28_TS6_TC15), TC-023958 (BR28_TS6_TC16), TC-023959 (BR28_TS6_TC17), TC-023960 (BR28_TS6_TC18), TC-023961 (BR28_TS6_TC19), TC-023962 (BR28_TS6_TC20), TC-023965 (BR28_TS6_TC23), TC-023966 (BR28_TS6_TC24), TC-023967 (BR28_TS6_TC25), TC-023968 (BR28_TS6_TC26), TC-023969 (BR28_TS6_TC27), TC-023970 (BR28_TS6_TC28), TC-023971 (BR28_TS6_TC29), TC-023973 (BR28_TS7_TC2), TC-023974 (BR28_TS7_TC3), TC-023977 (BR28_TS7_TC6), TC-023978 (BR28_TS7_TC7), TC-023979 (BR28_TS7_TC8), TC-023980 (BR28_TS7_TC9), TC-023981 (BR28_TS7_TC10), TC-023982 (BR28_TS7_TC11), TC-023983 (BR28_TS7_TC12), TC-023987 (BR28_TS8_TC2), TC-023990 (BR28_TS8_TC5), TC-023991 (BR28_TS8_TC6), TC-023992 (BR28_TS8_TC7), TC-023993 (BR28_TS8_TC8), TC-023994 (BR28_TS8_TC9), TC-023995 (BR28_TS8_TC10), TC-023996 (BR28_TS8_TC11), TC-024000 (BR28_TS9_TC1), TC-024003 (BR28_TS9_TC4), TC-024004 (BR28_TS9_TC5), TC-024005 (BR28_TS9_TC6), TC-024006 (BR28_TS9_TC7), TC-024007 (BR28_TS9_TC8), TC-024008 (BR28_TS9_TC9), TC-024009 (BR28_TS9_TC10), TC-024013 (BR28_TS10_TC2), TC-024016 (BR28_TS10_TC5), TC-024017 (BR28_TS10_TC6), TC-024018 (BR28_TS10_TC7), TC-024019 (BR28_TS10_TC8), TC-024020 (BR28_TS10_TC9), TC-024021 (BR28_TS10_TC10), TC-024022 (BR28_TS10_TC11), TC-024026 (BR28_TS11_TC1), TC-024029 (BR28_TS11_TC4), TC-024030 (BR28_TS11_TC5), TC-024031 (BR28_TS11_TC6), TC-024032 (BR28_TS11_TC7), TC-024033 (BR28_TS11_TC8), TC-024034 (BR28_TS11_TC9), TC-024035 (BR28_TS11_TC10), TC-024038 (BR28_TS12_TC2), TC-024041 (BR28_TS12_TC5), TC-024042 (BR28_TS12_TC6), TC-024043 (BR28_TS12_TC7), TC-024044 (BR28_TS12_TC8), TC-024045 (BR28_TS12_TC9), TC-024046 (BR28_TS12_TC10), TC-024047 (BR28_TS12_TC11), TC-024051 (BR28_TS13_TC1), TC-024052 (BR28_TS13_TC2), TC-024055 (BR28_TS13_TC5), TC-024057 (BR28_TS13_TC7), TC-024058 (BR28_TS13_TC8), TC-024061 (BR28_TS14_TC2), TC-024064 (BR28_TS14_TC5), TC-024066 (BR28_TS14_TC7), TC-024067 (BR28_TS14_TC8), TC-024070 (BR28_TS15_TC3), TC-024073 (BR28_TS15_TC6), TC-024075 (BR28_TS15_TC8), TC-024076 (BR28_TS15_TC9), TC-024079 (BR28_TS16_TC2), TC-024082 (BR28_TS16_TC5), TC-024084 (BR28_TS16_TC7), TC-024085 (BR28_TS16_TC8), TC-024088 (BR28_TS17_TC1), TC-024091 (BR28_TS17_TC4), TC-024093 (BR28_TS17_TC6), TC-024094 (BR28_TS17_TC7), TC-024096 (BR28_TS18_TC3), TC-024099 (BR28_TS18_TC6), TC-024101 (BR28_TS18_TC8), TC-024102 (BR28_TS18_TC9), TC-024105 (BR28_TS24_TC1), TC-024106 (BR28_TS25_TC1), TC-024107 (BR28_TS26_TC1), TC-024108 (BR28_TS27_TC1), TC-024109 (BR28_TS28_TC1), TC-024110 (BR28_TS74_TC2), TC-024114 (BR28_TS75_TC1), TC-024117 (BR28_TS76_TC1), TC-024120 (BR28_TS77_TC1), TC-024123 (BR28_TS78_TC2), TC-024126 (BR28_TS79_TC1), TC-024127 (BR28_TS79_TC2), TC-024129 (BR28_TS80_TC1), TC-024130 (BR28_TS80_TC2), TC-024132 (BR28_TS81_TC1), TC-024133 (BR28_TS81_TC2), TC-024135 (BR28_TS82_TC1), TC-024136 (BR28_TS82_TC2), TC-024138 (BR28_TS83_TC1), TC-024139 (BR28_TS83_TC2), TC-024141 (BR28_TS84_TC1), TC-024142 (BR28_TS85_TC1), TC-024143 (BR28_TS86_TC3), TC-024144 (BR28_TS87_TC1), TC-024145 (BR28_TS88_TC1), TC-024164 (BR28_TS19_TC1), TC-024165 (BR28_TS19_TC2), TC-024166 (BR28_TS19_TC3), TC-024167 (BR28_TS19_TC4), TC-024168 (BR28_TS19_TC5), TC-024169 (BR28_TS20_TC1), TC-024170 (BR28_TS21_TC1), TC-024171 (BR28_TS22_TC1), TC-024172 (BR28_TS23_TC1), TC-024173 (BR28_TS89_TC1), TC-024174 (BR28_TS89_TC2), TC-024175 (BR28_TS89_TC3), TC-024176 (BR28_TS89_TC4), TC-024177 (BR28_TS89_TC5), TC-024178 (BR28_TS90_TC1), TC-024179 (BR28_TS91_TC1), TC-024180 (BR28_TS92_TC1), TC-024181 (BR28_TS93_TC1)

</details>

<a id="p9"></a>

### 9. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 34 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 6](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-023908** (BR28_TS5_TC3) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L125)) |
| **Test data** | **step 1: [TD-TC-023908.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023908.json)** |
| **Where is the issue** | step 1, [TD-TC-023908.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023908.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-023908.json`):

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

**Note:** the AI review checked this same validator finding on TC-023907 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-023907.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Cardlock (BP PayPoint) Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 33 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-023909](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L126) | BR28_TS5_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved |
| [TC-023910](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L127) | BR28_TS5_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-023911](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L128) | BR28_TS5_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-023912](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L129) | BR28_TS5_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-023914](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L130) | BR28_TS5_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-023915](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L131) | BR28_TS5_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-023916](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L132) | BR28_TS5_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-023917](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L133) | BR28_TS5_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-023923](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L138) | BR28_TS5_TC16 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-023924](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L139) | BR28_TS5_TC17 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-023925](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L140) | BR28_TS5_TC18 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Fleet Data Segment sent → approved |
| [TC-023926](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141) | BR28_TS5_TC19 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-023927](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142) | BR28_TS5_TC20 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-023930](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145) | BR28_TS5_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-023931](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146) | BR28_TS5_TC24 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-023932](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147) | BR28_TS5_TC25 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-023933](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148) | BR28_TS5_TC26 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-023934](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L149) | BR28_TS5_TC27 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-023935](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L150) | BR28_TS5_TC28 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-023936](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L151) | BR28_TS5_TC29 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-023939](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L152) | BR28_TS5_TC30 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-024026](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L231) | BR28_TS11_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-024029](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L234) | BR28_TS11_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-024030](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235) | BR28_TS11_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024031](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236) | BR28_TS11_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024032](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L237) | BR28_TS11_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-024033](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L238) | BR28_TS11_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-024034](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239) | BR28_TS11_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024035](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240) | BR28_TS11_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024088](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L288) | BR28_TS17_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-024091](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L291) | BR28_TS17_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024093](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293) | BR28_TS17_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024094](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294) | BR28_TS17_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p10"></a>

### 10. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 29 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 6](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-023837** (BR28_TS2_TC27) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 63](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L63)) |
| **Test data** | step 1: [TD-TC-023837.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023837.step1.purchase.json) · **step 2: [TD-TC-023837.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023837.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-023837.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023837.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `FL  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'FL  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-023837.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-023798 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-023798.step1.purchase.json, TD-TC-023798.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 28 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-023870](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L92) | BR28_TS3_TC28 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-023903](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L121) | BR28_TS4_TC27 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-023934](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L149) | BR28_TS5_TC27 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-023969](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L179) | BR28_TS6_TC27 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-023982](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) | BR28_TS7_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-023983](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L192) | BR28_TS7_TC12 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-023995](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) | BR28_TS8_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-023996](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L204) | BR28_TS8_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024008](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L215) | BR28_TS9_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024009](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L216) | BR28_TS9_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024021](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L227) | BR28_TS10_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024022](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L228) | BR28_TS10_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024034](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239) | BR28_TS11_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024035](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240) | BR28_TS11_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024046](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L251) | BR28_TS12_TC10 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024047](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L252) | BR28_TS12_TC11 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024057](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L261) | BR28_TS13_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024058](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) | BR28_TS13_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024066](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L269) | BR28_TS14_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024067](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L270) | BR28_TS14_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024075](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277) | BR28_TS15_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024076](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L278) | BR28_TS15_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024084](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285) | BR28_TS16_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024085](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L286) | BR28_TS16_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024093](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293) | BR28_TS17_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024094](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294) | BR28_TS17_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024101](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L301) | BR28_TS18_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024102](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L302) | BR28_TS18_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 6](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-023805** (BR28_TS1_TC35) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved ([test case line 34](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34)) |
| **Test data** | **step 1: [TD-TC-023805.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023805.json)** |
| **Where is the issue** | step 1, [TD-TC-023805.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023805.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a cancellation. |

**The test data lines - actual, then expected** (`TD-TC-023805.json`):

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
| [TC-024167](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L364) | BR28_TS19_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-024176](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L373) | BR28_TS89_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p12"></a>

### 12. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 113 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 11](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-023790** (BR28_TS1_TC21) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 20](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L20)) |
| **Test data** | step 1: [TD-TC-023790.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023790.step1.purchase.json) · step 2: [TD-TC-023790.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023790.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 20](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L20)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-023768 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-023768.step1.purchase.json, TD-TC-023768.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 112 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-023791](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L21) | BR28_TS1_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-023792](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L22) | BR28_TS1_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023794](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L24) | BR28_TS1_TC25 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-023795](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L25) | BR28_TS1_TC26 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-023796](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L26) | BR28_TS1_TC27 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-023797](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L27) | BR28_TS1_TC28 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-023805](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34) | BR28_TS1_TC35 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-023807](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L36) | BR28_TS1_TC37 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-023829](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L55) | BR28_TS2_TC19 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-023830](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L56) | BR28_TS2_TC20 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-023831](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L57) | BR28_TS2_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023833](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L59) | BR28_TS2_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-023834](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L60) | BR28_TS2_TC24 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-023835](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L61) | BR28_TS2_TC25 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-023836](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L62) | BR28_TS2_TC26 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-023862](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L84) | BR28_TS3_TC20 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-023863](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L85) | BR28_TS3_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-023864](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L86) | BR28_TS3_TC22 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023866](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L88) | BR28_TS3_TC24 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-023867](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L89) | BR28_TS3_TC25 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-023868](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L90) | BR28_TS3_TC26 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-023869](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L91) | BR28_TS3_TC27 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-023895](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L113) | BR28_TS4_TC19 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-023896](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L114) | BR28_TS4_TC20 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-023897](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L115) | BR28_TS4_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023899](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L117) | BR28_TS4_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-023900](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L118) | BR28_TS4_TC24 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-023901](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L119) | BR28_TS4_TC25 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-023902](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L120) | BR28_TS4_TC26 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-023926](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141) | BR28_TS5_TC19 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-023927](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142) | BR28_TS5_TC20 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-023928](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143) | BR28_TS5_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023930](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145) | BR28_TS5_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-023931](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146) | BR28_TS5_TC24 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-023932](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147) | BR28_TS5_TC25 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-023933](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148) | BR28_TS5_TC26 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-023961](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L171) | BR28_TS6_TC19 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-023962](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L172) | BR28_TS6_TC20 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-023963](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L173) | BR28_TS6_TC21 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-023965](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L175) | BR28_TS6_TC23 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-023966](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L176) | BR28_TS6_TC24 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-023967](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L177) | BR28_TS6_TC25 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-023968](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L178) | BR28_TS6_TC26 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-023978](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L187) | BR28_TS7_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-023979](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L188) | BR28_TS7_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-023991](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L199) | BR28_TS8_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-023992](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L200) | BR28_TS8_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024004](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L211) | BR28_TS9_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024005](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L212) | BR28_TS9_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024017](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L223) | BR28_TS10_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024018](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L224) | BR28_TS10_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024030](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235) | BR28_TS11_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024031](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236) | BR28_TS11_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024042](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L247) | BR28_TS12_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024043](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L248) | BR28_TS12_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024051](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L255) | BR28_TS13_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-024052](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L256) | BR28_TS13_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-024053](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L257) | BR28_TS13_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024054](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L258) | BR28_TS13_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024055](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L259) | BR28_TS13_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024056](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L260) | BR28_TS13_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024057](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L261) | BR28_TS13_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024058](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) | BR28_TS13_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024061](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L264) | BR28_TS14_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-024062](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L265) | BR28_TS14_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024063](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L266) | BR28_TS14_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024064](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L267) | BR28_TS14_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024065](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L268) | BR28_TS14_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024066](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L269) | BR28_TS14_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024067](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L270) | BR28_TS14_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024070](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L272) | BR28_TS15_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-024071](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L273) | BR28_TS15_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024072](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L274) | BR28_TS15_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024073](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L275) | BR28_TS15_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024074](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L276) | BR28_TS15_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024075](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277) | BR28_TS15_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024076](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L278) | BR28_TS15_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024079](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L280) | BR28_TS16_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-024080](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L281) | BR28_TS16_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024081](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L282) | BR28_TS16_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024082](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L283) | BR28_TS16_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024083](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L284) | BR28_TS16_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024084](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285) | BR28_TS16_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024085](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L286) | BR28_TS16_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024088](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L288) | BR28_TS17_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-024089](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289) | BR28_TS17_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024090](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290) | BR28_TS17_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024091](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L291) | BR28_TS17_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024092](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292) | BR28_TS17_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024093](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293) | BR28_TS17_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024094](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294) | BR28_TS17_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024096](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L296) | BR28_TS18_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-024097](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L297) | BR28_TS18_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024098](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L298) | BR28_TS18_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024099](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L299) | BR28_TS18_TC6 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024100](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L300) | BR28_TS18_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024101](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L301) | BR28_TS18_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024102](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L302) | BR28_TS18_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024112](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L310) | BR28_TS74_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024115](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L313) | BR28_TS75_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024118](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L316) | BR28_TS76_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024121](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L319) | BR28_TS77_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024124](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L322) | BR28_TS78_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024141](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L339) | BR28_TS84_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-024142](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L340) | BR28_TS85_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-024143](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L341) | BR28_TS86_TC3 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-024144](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L342) | BR28_TS87_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-024145](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L343) | BR28_TS88_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-024167](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L364) | BR28_TS19_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-024168](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L365) | BR28_TS19_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Hospitality POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-024176](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L373) | BR28_TS89_TC4 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-024177](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L374) | BR28_TS89_TC5 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE MCC 5542 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |

</details>

<a id="p13"></a>

### 13. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 35 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 14](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-023769** (BR28_TS1_TC3) - BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-023769.json](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_data/TD-TC-023769.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 34 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-023776](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L8) | BR28_TS1_TC9 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-023785](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L16) | BR28_TS1_TC17 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-023808](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L37) | BR28_TS2_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-023815](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L43) | BR28_TS2_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-023824](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L51) | BR28_TS2_TC15 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-023841](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L66) | BR28_TS3_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-023848](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L72) | BR28_TS3_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-023857](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L80) | BR28_TS3_TC16 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-023874](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L95) | BR28_TS4_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-023881](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L101) | BR28_TS4_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-023890](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L109) | BR28_TS4_TC15 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-023907](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124) | BR28_TS5_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-023914](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L130) | BR28_TS5_TC8 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-023923](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L138) | BR28_TS5_TC16 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-023940](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L153) | BR28_TS6_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-023947](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L159) | BR28_TS6_TC7 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-023956](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L167) | BR28_TS6_TC15 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-024147](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344) | BR28_TS1_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-024148](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L345) | BR28_TS15_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Card Discretionary Block Data one byte over its documented maximum length (51) → declined |
| [TC-024149](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L346) | BR28_TS8_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-024150](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L347) | BR28_TS18_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Odometer one byte over its documented maximum length (8) → declined |
| [TC-024151](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L348) | BR28_TS18_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-024152](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L349) | BR28_TS12_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-024153](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) | BR28_TS7_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-024154](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L351) | BR28_TS14_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Department # one byte over its documented maximum length (12) → declined |
| [TC-024155](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L352) | BR28_TS3_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Vehicle ID# one byte over its documented maximum length (8) → declined |
| [TC-024156](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L353) | BR28_TS10_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only Product Amount one byte over its documented maximum length (12) → declined |
| [TC-024157](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L354) | BR28_TS16_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-024158](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L355) | BR28_TS15_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-024159](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L356) | BR28_TS74_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-024160](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L357) | BR28_TS78_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture Required field Prompt Code omitted → declined |
| [TC-024161](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L358) | BR28_TS86_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |
| [TC-024162](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L359) | BR28_TS86_TC2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Customer Data contains a character outside its character type (AN) → declined |
| [TC-024163](../../../../../../../Downloads/65_BR_dump_27_11/cardlock_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) | BR28_TS5_TC1 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `cardlock_bp_paypoint_fleet:main:20261130-172350-9db773` (validated 2026-11-30T17:24, status `finalized`).
- Only defects are listed. Not listed here: 7 points to confirm with BUYPASS / SME (84 test cases), 3 kinds of value awaited from the client or at run time (377 test cases), 6 findings the AI review checked and rejected (6 test cases), 312 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Cardlock_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md](Cardlock_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key cardlock_bp_paypoint_fleet:main:20261130-172350-9db773`
