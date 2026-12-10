# Acormida (BP PayPoint) Fleet run 65BR-27-11 - defects explained simply

This is the easy-read version of [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `acormida_bp_paypoint_fleet`, main part, 378 test cases · run key `acormida_bp_paypoint_fleet:main:20261130-172244-390606` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-024577 | 1 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-024396 | 18 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-024268 | 58 | not reviewed - the same finding was sent to BUYPASS / SME on TC-024267 |
| 4 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-024196 | 115 | not reviewed - the same finding was rejected on TC-024195 |
| 5 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-024334 | 14 | not reviewed - the same finding was rejected on TC-024333 |
| 6 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-024567 | 2 | not reviewed |
| 7 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p7) | High | TC-024561 | 2 | not reviewed - the same finding was sent to BUYPASS / SME on TC-024218 |
| 8 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-024183 | 259 | not reviewed - the same finding was rejected on TC-024182 |
| 9 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-024322 | 34 | not reviewed - the same finding was rejected on TC-024321 |
| 10 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-024251 | 29 | not reviewed - the same finding was rejected on TC-024212 |
| 11 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-024219 | 3 | not reviewed |
| 12 | [Expected Response Code not stated for a step, or several codes accepted](#p12) | Medium | TC-024204 | 113 | not reviewed - the same finding was sent to BUYPASS / SME on TC-024182 |
| 13 | [ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#p13) | Low | TC-024183 | 35 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 2](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-024577** (BR29_TS5_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 360](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360)) |
| **Test data** | **step 1: [TD-TC-024577.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json)** |
| **Where is the issue** | step 1, [TD-TC-024577.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P6 (TABLE_030_MISSING, not in the worklist): opened TD-TC-024577.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.561 requires it') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-024577.json`):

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

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 18 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 3](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-024396** (BR29_TS7_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 191](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191)) |
| **Test data** | step 1: [TD-TC-024396.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json) · step 2: [TD-TC-024396.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json) · **step 3: [TD-TC-024396.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-024396.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-024396.step3.totals.json`):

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
| [TC-024397](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L192) | BR29_TS7_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024409](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) | BR29_TS8_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024410](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L204) | BR29_TS8_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024422](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L215) | BR29_TS9_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024423](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L216) | BR29_TS9_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024435](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L227) | BR29_TS10_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024436](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L228) | BR29_TS10_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024448](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239) | BR29_TS11_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024449](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240) | BR29_TS11_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024460](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L251) | BR29_TS12_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024461](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L252) | BR29_TS12_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024471](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L261) | BR29_TS13_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024480](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L269) | BR29_TS14_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024489](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277) | BR29_TS15_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024498](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285) | BR29_TS16_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293) | BR29_TS17_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024515](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L301) | BR29_TS18_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 58 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 1](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-024268** (BR29_TS3_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 77](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L77)) |
| **Test data** | step 1: [TD-TC-024268.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024268.step1.purchase.json) · **step 2: [TD-TC-024268.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024268.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-024268.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024268.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `1231` |
| **Expected** | `CardDiscretionaryBlockData` = `3112` - the expiry as YYMM (the original's MMYY `1231` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1231' (December 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3112'; the file repeats '1231', which read as YYMM is month '31' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-024268.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "1231",
// expected
"CardDiscretionaryBlockData": "3112",  // INFO: the wire message sends AccountNumber '=' this value: 5567783967307898=1231; D-16: expiry as YYMM - the original's MMYY 1231 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-024267 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-024267.step1.purchase.json and TD-TC-024267.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0229) and repeats 0229, which read in the storage format YYMM is month 29 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to Acormida (BP PayPoint) Fleet. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 57 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024269](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L78) | BR29_TS3_TC14 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024270](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L79) | BR29_TS3_TC15 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024276](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L84) | BR29_TS3_TC20 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-024277](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L85) | BR29_TS3_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024278](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L86) | BR29_TS3_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024279](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L87) | BR29_TS3_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024280](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L88) | BR29_TS3_TC24 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024281](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L89) | BR29_TS3_TC25 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024282](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L90) | BR29_TS3_TC26 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024283](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L91) | BR29_TS3_TC27 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024300](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105) | BR29_TS4_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024301](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L106) | BR29_TS4_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024302](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L107) | BR29_TS4_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024303](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L108) | BR29_TS4_TC14 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024309](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L113) | BR29_TS4_TC19 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-024310](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L114) | BR29_TS4_TC20 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024311](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L115) | BR29_TS4_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024312](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L116) | BR29_TS4_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024313](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L117) | BR29_TS4_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024314](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L118) | BR29_TS4_TC24 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024315](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L119) | BR29_TS4_TC25 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024316](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L120) | BR29_TS4_TC26 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024333](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) | BR29_TS5_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024334](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135) | BR29_TS5_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024335](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L136) | BR29_TS5_TC14 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024336](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137) | BR29_TS5_TC15 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024340](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141) | BR29_TS5_TC19 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-024341](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142) | BR29_TS5_TC20 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024342](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143) | BR29_TS5_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024343](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L144) | BR29_TS5_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024344](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145) | BR29_TS5_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024345](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146) | BR29_TS5_TC24 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024346](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147) | BR29_TS5_TC25 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024347](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148) | BR29_TS5_TC26 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024418](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L211) | BR29_TS9_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024419](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L212) | BR29_TS9_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024431](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L223) | BR29_TS10_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024432](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L224) | BR29_TS10_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024444](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235) | BR29_TS11_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024445](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236) | BR29_TS11_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024485](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L273) | BR29_TS15_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024486](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L274) | BR29_TS15_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024487](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L275) | BR29_TS15_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024488](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L276) | BR29_TS15_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024489](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277) | BR29_TS15_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024494](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L281) | BR29_TS16_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024495](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L282) | BR29_TS16_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024496](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L283) | BR29_TS16_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024497](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L284) | BR29_TS16_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024498](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285) | BR29_TS16_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024503](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289) | BR29_TS17_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024504](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290) | BR29_TS17_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024505](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L291) | BR29_TS17_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024506](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292) | BR29_TS17_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293) | BR29_TS17_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024532](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L316) | BR29_TS76_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024535](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L319) | BR29_TS77_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p4"></a>

### 4. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 115 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 2](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-024196** (BR29_TS1_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 13](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L13)) |
| **Test data** | **step 1: [TD-TC-024196.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step1.purchase.json)** · **step 2: [TD-TC-024196.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-024196.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-024196.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-024195 and rejected it (high confidence): Worklist main C2: Opened TD-TC-024195.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Acormida (BP PayPoint) Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 114 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024197](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L14) | BR29_TS1_TC15 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024198](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L15) | BR29_TS1_TC16 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024206](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L22) | BR29_TS1_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024207](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L23) | BR29_TS1_TC24 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024218](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33) | BR29_TS1_TC34 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-024220](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L35) | BR29_TS1_TC36 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-024234](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L47) | BR29_TS2_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024235](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L48) | BR29_TS2_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024236](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L49) | BR29_TS2_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024237](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L50) | BR29_TS2_TC14 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024245](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L57) | BR29_TS2_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024246](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L58) | BR29_TS2_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024267](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76) | BR29_TS3_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024268](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L77) | BR29_TS3_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024269](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L78) | BR29_TS3_TC14 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024270](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L79) | BR29_TS3_TC15 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024278](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L86) | BR29_TS3_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024279](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L87) | BR29_TS3_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024300](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105) | BR29_TS4_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024301](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L106) | BR29_TS4_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024302](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L107) | BR29_TS4_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024303](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L108) | BR29_TS4_TC14 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024311](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L115) | BR29_TS4_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024312](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L116) | BR29_TS4_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024333](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) | BR29_TS5_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024334](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135) | BR29_TS5_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024335](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L136) | BR29_TS5_TC14 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024336](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137) | BR29_TS5_TC15 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024342](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143) | BR29_TS5_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024343](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L144) | BR29_TS5_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024366](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L163) | BR29_TS6_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024367](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L164) | BR29_TS6_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024368](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L165) | BR29_TS6_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024369](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L166) | BR29_TS6_TC14 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024377](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L173) | BR29_TS6_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024378](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L174) | BR29_TS6_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024389](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L184) | BR29_TS7_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024390](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L185) | BR29_TS7_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024399](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L193) | BR29_TS7_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024400](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L194) | BR29_TS7_TC14 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-024402](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L196) | BR29_TS8_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024403](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L197) | BR29_TS8_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024412](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L205) | BR29_TS8_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024413](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L206) | BR29_TS8_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-024415](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L208) | BR29_TS9_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024416](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L209) | BR29_TS9_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024425](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L217) | BR29_TS9_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024426](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L218) | BR29_TS9_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-024428](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L220) | BR29_TS10_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024429](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L221) | BR29_TS10_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024438](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L229) | BR29_TS10_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024439](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L230) | BR29_TS10_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-024441](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L232) | BR29_TS11_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024442](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L233) | BR29_TS11_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024450](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L241) | BR29_TS11_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024451](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L242) | BR29_TS11_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-024453](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L244) | BR29_TS12_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024454](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L245) | BR29_TS12_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024463](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L253) | BR29_TS12_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024464](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L254) | BR29_TS12_TC13 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-024467](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L257) | BR29_TS13_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024468](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L258) | BR29_TS13_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024470](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L260) | BR29_TS13_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024474](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L263) | BR29_TS13_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-024476](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L265) | BR29_TS14_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024477](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L266) | BR29_TS14_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024479](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L268) | BR29_TS14_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024483](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L271) | BR29_TS14_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-024485](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L273) | BR29_TS15_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024486](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L274) | BR29_TS15_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024488](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L276) | BR29_TS15_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024492](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L279) | BR29_TS15_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-024494](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L281) | BR29_TS16_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024495](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L282) | BR29_TS16_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024497](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L284) | BR29_TS16_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024501](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L287) | BR29_TS16_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-024503](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289) | BR29_TS17_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024504](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290) | BR29_TS17_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024506](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292) | BR29_TS17_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024509](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L295) | BR29_TS17_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-024511](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L297) | BR29_TS18_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024512](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L298) | BR29_TS18_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024514](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L300) | BR29_TS18_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024518](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L303) | BR29_TS18_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-024526](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L310) | BR29_TS74_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024527](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L311) | BR29_TS74_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-024529](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L313) | BR29_TS75_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024530](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L314) | BR29_TS75_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-024532](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L316) | BR29_TS76_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024533](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L317) | BR29_TS76_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-024535](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L319) | BR29_TS77_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024536](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L320) | BR29_TS77_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-024538](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L322) | BR29_TS78_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024539](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L323) | BR29_TS78_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-024542](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L326) | BR29_TS79_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-024545](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L329) | BR29_TS80_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-024548](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L332) | BR29_TS81_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-024551](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L335) | BR29_TS82_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-024554](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L338) | BR29_TS83_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-024561](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344) | BR29_TS1_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-024562](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L345) | BR29_TS15_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Card Discretionary Block Data one byte over its documented maximum length (51) → declined |
| [TC-024563](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L346) | BR29_TS8_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-024564](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L347) | BR29_TS18_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Odometer one byte over its documented maximum length (8) → declined |
| [TC-024565](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L348) | BR29_TS18_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-024566](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L349) | BR29_TS12_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-024567](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) | BR29_TS7_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-024568](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L351) | BR29_TS14_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Department # one byte over its documented maximum length (12) → declined |
| [TC-024569](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L352) | BR29_TS3_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Vehicle ID# one byte over its documented maximum length (8) → declined |
| [TC-024570](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L353) | BR29_TS10_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only Product Amount one byte over its documented maximum length (12) → declined |
| [TC-024571](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L354) | BR29_TS16_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-024572](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L355) | BR29_TS15_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-024573](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L356) | BR29_TS74_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-024576](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L359) | BR29_TS86_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Customer Data contains a character outside its character type (AN) → declined |
| [TC-024577](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) | BR29_TS5_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p5"></a>

### 5. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 14 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 2](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-024334** (BR29_TS5_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 135](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135)) |
| **Test data** | **step 1: [TD-TC-024334.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024334.step1.purchase.json)** · **step 2: [TD-TC-024334.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024334.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-024334.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024334.step1.purchase.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-024334.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-024333 and rejected it (high confidence): Additional review of easy-read card P4 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-024333.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Acormida (BP PayPoint) Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 13 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024335](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L136) | BR29_TS5_TC14 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-024336](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137) | BR29_TS5_TC15 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024342](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143) | BR29_TS5_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024343](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L144) | BR29_TS5_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-024441](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L232) | BR29_TS11_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-024442](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L233) | BR29_TS11_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024450](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L241) | BR29_TS11_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-024451](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L242) | BR29_TS11_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-024503](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289) | BR29_TS17_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024504](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290) | BR29_TS17_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024506](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292) | BR29_TS17_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024509](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L295) | BR29_TS17_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-024577](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) | BR29_TS5_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p6"></a>

### 6. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 2](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-024567** (BR29_TS7_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined ([test case line 350](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350)) |
| **Test data** | **step 1: [TD-TC-024567.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json)** |
| **Where is the issue** | step 1, [TD-TC-024567.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-024567.json`):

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
| [TC-024573](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L356) | BR29_TS74_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |

</details>

<a id="p7"></a>

### 7. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 4](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d4)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-024561** (BR29_TS1_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 344](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344)) |
| **Test data** | step 1: [TD-TC-024561.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024561.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 344](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344)) → `test_objective` |
| **Actual** | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

**Note:** the AI review checked this same validator finding on TC-024218 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C4: Opened TD-TC-024218.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Acormida (BP PayPoint) Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024577](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) | BR29_TS5_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p8"></a>

### 8. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 259 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 6](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-024183** (BR29_TS1_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-024183.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024183.json)** |
| **Where is the issue** | step 1, [TD-TC-024183.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024183.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-024183.json`):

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

**Note:** the AI review checked this same validator finding on TC-024182 and rejected it (high confidence): Worklist main C5: Opened TD-TC-024182.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Acormida (BP PayPoint) Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 258 test cases with the same defect (ids only - click to open)</summary>

TC-024184 (BR29_TS1_TC4), TC-024185 (BR29_TS1_TC5), TC-024186 (BR29_TS1_TC6), TC-024187 (BR29_TS1_TC7), TC-024188 (BR29_TS1_TC8), TC-024190 (BR29_TS1_TC9), TC-024191 (BR29_TS1_TC10), TC-024192 (BR29_TS1_TC11), TC-024193 (BR29_TS1_TC12), TC-024199 (BR29_TS1_TC17), TC-024201 (BR29_TS1_TC18), TC-024202 (BR29_TS1_TC19), TC-024203 (BR29_TS1_TC20), TC-024204 (BR29_TS1_TC21), TC-024205 (BR29_TS1_TC22), TC-024208 (BR29_TS1_TC25), TC-024209 (BR29_TS1_TC26), TC-024210 (BR29_TS1_TC27), TC-024211 (BR29_TS1_TC28), TC-024212 (BR29_TS1_TC29), TC-024213 (BR29_TS1_TC30), TC-024214 (BR29_TS1_TC31), TC-024216 (BR29_TS1_TC32), TC-024217 (BR29_TS1_TC33), TC-024219 (BR29_TS1_TC35), TC-024221 (BR29_TS1_TC37), TC-024222 (BR29_TS2_TC1), TC-024223 (BR29_TS2_TC2), TC-024224 (BR29_TS2_TC3), TC-024225 (BR29_TS2_TC4), TC-024226 (BR29_TS2_TC5), TC-024227 (BR29_TS2_TC6), TC-024229 (BR29_TS2_TC7), TC-024230 (BR29_TS2_TC8), TC-024231 (BR29_TS2_TC9), TC-024232 (BR29_TS2_TC10), TC-024238 (BR29_TS2_TC15), TC-024240 (BR29_TS2_TC16), TC-024241 (BR29_TS2_TC17), TC-024242 (BR29_TS2_TC18), TC-024243 (BR29_TS2_TC19), TC-024244 (BR29_TS2_TC20), TC-024247 (BR29_TS2_TC23), TC-024248 (BR29_TS2_TC24), TC-024249 (BR29_TS2_TC25), TC-024250 (BR29_TS2_TC26), TC-024251 (BR29_TS2_TC27), TC-024252 (BR29_TS2_TC28), TC-024253 (BR29_TS2_TC29), TC-024255 (BR29_TS3_TC2), TC-024256 (BR29_TS3_TC3), TC-024257 (BR29_TS3_TC4), TC-024258 (BR29_TS3_TC5), TC-024259 (BR29_TS3_TC6), TC-024260 (BR29_TS3_TC7), TC-024262 (BR29_TS3_TC8), TC-024263 (BR29_TS3_TC9), TC-024264 (BR29_TS3_TC10), TC-024265 (BR29_TS3_TC11), TC-024271 (BR29_TS3_TC16), TC-024273 (BR29_TS3_TC17), TC-024274 (BR29_TS3_TC18), TC-024275 (BR29_TS3_TC19), TC-024276 (BR29_TS3_TC20), TC-024277 (BR29_TS3_TC21), TC-024280 (BR29_TS3_TC24), TC-024281 (BR29_TS3_TC25), TC-024282 (BR29_TS3_TC26), TC-024283 (BR29_TS3_TC27), TC-024284 (BR29_TS3_TC28), TC-024285 (BR29_TS3_TC29), TC-024286 (BR29_TS3_TC30), TC-024288 (BR29_TS4_TC1), TC-024289 (BR29_TS4_TC2), TC-024290 (BR29_TS4_TC3), TC-024291 (BR29_TS4_TC4), TC-024292 (BR29_TS4_TC5), TC-024293 (BR29_TS4_TC6), TC-024295 (BR29_TS4_TC7), TC-024296 (BR29_TS4_TC8), TC-024297 (BR29_TS4_TC9), TC-024298 (BR29_TS4_TC10), TC-024304 (BR29_TS4_TC15), TC-024306 (BR29_TS4_TC16), TC-024307 (BR29_TS4_TC17), TC-024308 (BR29_TS4_TC18), TC-024309 (BR29_TS4_TC19), TC-024310 (BR29_TS4_TC20), TC-024313 (BR29_TS4_TC23), TC-024314 (BR29_TS4_TC24), TC-024315 (BR29_TS4_TC25), TC-024316 (BR29_TS4_TC26), TC-024317 (BR29_TS4_TC27), TC-024318 (BR29_TS4_TC28), TC-024319 (BR29_TS4_TC29), TC-024321 (BR29_TS5_TC2), TC-024322 (BR29_TS5_TC3), TC-024323 (BR29_TS5_TC4), TC-024324 (BR29_TS5_TC5), TC-024325 (BR29_TS5_TC6), TC-024326 (BR29_TS5_TC7), TC-024328 (BR29_TS5_TC8), TC-024329 (BR29_TS5_TC9), TC-024330 (BR29_TS5_TC10), TC-024331 (BR29_TS5_TC11), TC-024337 (BR29_TS5_TC16), TC-024338 (BR29_TS5_TC17), TC-024339 (BR29_TS5_TC18), TC-024340 (BR29_TS5_TC19), TC-024341 (BR29_TS5_TC20), TC-024344 (BR29_TS5_TC23), TC-024345 (BR29_TS5_TC24), TC-024346 (BR29_TS5_TC25), TC-024347 (BR29_TS5_TC26), TC-024348 (BR29_TS5_TC27), TC-024349 (BR29_TS5_TC28), TC-024350 (BR29_TS5_TC29), TC-024353 (BR29_TS5_TC30), TC-024354 (BR29_TS6_TC1), TC-024355 (BR29_TS6_TC2), TC-024356 (BR29_TS6_TC3), TC-024357 (BR29_TS6_TC4), TC-024358 (BR29_TS6_TC5), TC-024359 (BR29_TS6_TC6), TC-024361 (BR29_TS6_TC7), TC-024362 (BR29_TS6_TC8), TC-024363 (BR29_TS6_TC9), TC-024364 (BR29_TS6_TC10), TC-024370 (BR29_TS6_TC15), TC-024372 (BR29_TS6_TC16), TC-024373 (BR29_TS6_TC17), TC-024374 (BR29_TS6_TC18), TC-024375 (BR29_TS6_TC19), TC-024376 (BR29_TS6_TC20), TC-024379 (BR29_TS6_TC23), TC-024380 (BR29_TS6_TC24), TC-024381 (BR29_TS6_TC25), TC-024382 (BR29_TS6_TC26), TC-024383 (BR29_TS6_TC27), TC-024384 (BR29_TS6_TC28), TC-024385 (BR29_TS6_TC29), TC-024387 (BR29_TS7_TC2), TC-024388 (BR29_TS7_TC3), TC-024391 (BR29_TS7_TC6), TC-024392 (BR29_TS7_TC7), TC-024393 (BR29_TS7_TC8), TC-024394 (BR29_TS7_TC9), TC-024395 (BR29_TS7_TC10), TC-024396 (BR29_TS7_TC11), TC-024397 (BR29_TS7_TC12), TC-024401 (BR29_TS8_TC2), TC-024404 (BR29_TS8_TC5), TC-024405 (BR29_TS8_TC6), TC-024406 (BR29_TS8_TC7), TC-024407 (BR29_TS8_TC8), TC-024408 (BR29_TS8_TC9), TC-024409 (BR29_TS8_TC10), TC-024410 (BR29_TS8_TC11), TC-024414 (BR29_TS9_TC1), TC-024417 (BR29_TS9_TC4), TC-024418 (BR29_TS9_TC5), TC-024419 (BR29_TS9_TC6), TC-024420 (BR29_TS9_TC7), TC-024421 (BR29_TS9_TC8), TC-024422 (BR29_TS9_TC9), TC-024423 (BR29_TS9_TC10), TC-024427 (BR29_TS10_TC2), TC-024430 (BR29_TS10_TC5), TC-024431 (BR29_TS10_TC6), TC-024432 (BR29_TS10_TC7), TC-024433 (BR29_TS10_TC8), TC-024434 (BR29_TS10_TC9), TC-024435 (BR29_TS10_TC10), TC-024436 (BR29_TS10_TC11), TC-024440 (BR29_TS11_TC1), TC-024443 (BR29_TS11_TC4), TC-024444 (BR29_TS11_TC5), TC-024445 (BR29_TS11_TC6), TC-024446 (BR29_TS11_TC7), TC-024447 (BR29_TS11_TC8), TC-024448 (BR29_TS11_TC9), TC-024449 (BR29_TS11_TC10), TC-024452 (BR29_TS12_TC2), TC-024455 (BR29_TS12_TC5), TC-024456 (BR29_TS12_TC6), TC-024457 (BR29_TS12_TC7), TC-024458 (BR29_TS12_TC8), TC-024459 (BR29_TS12_TC9), TC-024460 (BR29_TS12_TC10), TC-024461 (BR29_TS12_TC11), TC-024465 (BR29_TS13_TC1), TC-024466 (BR29_TS13_TC2), TC-024469 (BR29_TS13_TC5), TC-024471 (BR29_TS13_TC7), TC-024472 (BR29_TS13_TC8), TC-024475 (BR29_TS14_TC2), TC-024478 (BR29_TS14_TC5), TC-024480 (BR29_TS14_TC7), TC-024481 (BR29_TS14_TC8), TC-024484 (BR29_TS15_TC3), TC-024487 (BR29_TS15_TC6), TC-024489 (BR29_TS15_TC8), TC-024490 (BR29_TS15_TC9), TC-024493 (BR29_TS16_TC2), TC-024496 (BR29_TS16_TC5), TC-024498 (BR29_TS16_TC7), TC-024499 (BR29_TS16_TC8), TC-024502 (BR29_TS17_TC1), TC-024505 (BR29_TS17_TC4), TC-024507 (BR29_TS17_TC6), TC-024508 (BR29_TS17_TC7), TC-024510 (BR29_TS18_TC3), TC-024513 (BR29_TS18_TC6), TC-024515 (BR29_TS18_TC8), TC-024516 (BR29_TS18_TC9), TC-024519 (BR29_TS24_TC1), TC-024520 (BR29_TS25_TC1), TC-024521 (BR29_TS26_TC1), TC-024522 (BR29_TS27_TC1), TC-024523 (BR29_TS28_TC1), TC-024524 (BR29_TS74_TC2), TC-024528 (BR29_TS75_TC1), TC-024531 (BR29_TS76_TC1), TC-024534 (BR29_TS77_TC1), TC-024537 (BR29_TS78_TC2), TC-024540 (BR29_TS79_TC1), TC-024541 (BR29_TS79_TC2), TC-024543 (BR29_TS80_TC1), TC-024544 (BR29_TS80_TC2), TC-024546 (BR29_TS81_TC1), TC-024547 (BR29_TS81_TC2), TC-024549 (BR29_TS82_TC1), TC-024550 (BR29_TS82_TC2), TC-024552 (BR29_TS83_TC1), TC-024553 (BR29_TS83_TC2), TC-024555 (BR29_TS84_TC1), TC-024556 (BR29_TS85_TC1), TC-024557 (BR29_TS86_TC3), TC-024558 (BR29_TS87_TC1), TC-024559 (BR29_TS88_TC1), TC-024578 (BR29_TS19_TC1), TC-024579 (BR29_TS19_TC2), TC-024580 (BR29_TS19_TC3), TC-024581 (BR29_TS19_TC4), TC-024582 (BR29_TS19_TC5), TC-024583 (BR29_TS20_TC1), TC-024584 (BR29_TS21_TC1), TC-024585 (BR29_TS22_TC1), TC-024586 (BR29_TS23_TC1), TC-024587 (BR29_TS89_TC1), TC-024588 (BR29_TS89_TC2), TC-024589 (BR29_TS89_TC3), TC-024590 (BR29_TS89_TC4), TC-024591 (BR29_TS89_TC5), TC-024592 (BR29_TS90_TC1), TC-024593 (BR29_TS91_TC1), TC-024594 (BR29_TS92_TC1), TC-024595 (BR29_TS93_TC1)

</details>

<a id="p9"></a>

### 9. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 34 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 6](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-024322** (BR29_TS5_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L125)) |
| **Test data** | **step 1: [TD-TC-024322.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024322.json)** |
| **Where is the issue** | step 1, [TD-TC-024322.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024322.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-024322.json`):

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

**Note:** the AI review checked this same validator finding on TC-024321 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-024321.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Acormida (BP PayPoint) Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 33 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024323](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L126) | BR29_TS5_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved |
| [TC-024324](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L127) | BR29_TS5_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-024325](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L128) | BR29_TS5_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-024326](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L129) | BR29_TS5_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-024328](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L130) | BR29_TS5_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-024329](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L131) | BR29_TS5_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-024330](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L132) | BR29_TS5_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-024331](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L133) | BR29_TS5_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-024337](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L138) | BR29_TS5_TC16 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-024338](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L139) | BR29_TS5_TC17 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-024339](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L140) | BR29_TS5_TC18 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Fleet Data Segment sent → approved |
| [TC-024340](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141) | BR29_TS5_TC19 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-024341](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142) | BR29_TS5_TC20 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024344](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145) | BR29_TS5_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024345](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146) | BR29_TS5_TC24 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024346](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147) | BR29_TS5_TC25 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024347](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148) | BR29_TS5_TC26 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024348](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L149) | BR29_TS5_TC27 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024349](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L150) | BR29_TS5_TC28 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-024350](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L151) | BR29_TS5_TC29 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-024353](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L152) | BR29_TS5_TC30 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-024440](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L231) | BR29_TS11_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-024443](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L234) | BR29_TS11_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-024444](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235) | BR29_TS11_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024445](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236) | BR29_TS11_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024446](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L237) | BR29_TS11_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-024447](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L238) | BR29_TS11_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-024448](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239) | BR29_TS11_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024449](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240) | BR29_TS11_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024502](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L288) | BR29_TS17_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-024505](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L291) | BR29_TS17_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293) | BR29_TS17_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024508](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294) | BR29_TS17_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p10"></a>

### 10. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 29 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 6](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-024251** (BR29_TS2_TC27) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 63](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L63)) |
| **Test data** | step 1: [TD-TC-024251.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024251.step1.purchase.json) · **step 2: [TD-TC-024251.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024251.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-024251.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024251.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `FL  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'FL  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-024251.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-024212 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-024212.step1.purchase.json, TD-TC-024212.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 28 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024284](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L92) | BR29_TS3_TC28 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024317](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L121) | BR29_TS4_TC27 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024348](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L149) | BR29_TS5_TC27 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024383](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L179) | BR29_TS6_TC27 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024396](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) | BR29_TS7_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024397](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L192) | BR29_TS7_TC12 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024409](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) | BR29_TS8_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024410](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L204) | BR29_TS8_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024422](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L215) | BR29_TS9_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024423](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L216) | BR29_TS9_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024435](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L227) | BR29_TS10_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024436](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L228) | BR29_TS10_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024448](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239) | BR29_TS11_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024449](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240) | BR29_TS11_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024460](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L251) | BR29_TS12_TC10 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-024461](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L252) | BR29_TS12_TC11 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-024471](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L261) | BR29_TS13_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024472](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) | BR29_TS13_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024480](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L269) | BR29_TS14_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024481](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L270) | BR29_TS14_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024489](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277) | BR29_TS15_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024490](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L278) | BR29_TS15_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024498](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285) | BR29_TS16_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024499](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L286) | BR29_TS16_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293) | BR29_TS17_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024508](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294) | BR29_TS17_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024515](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L301) | BR29_TS18_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024516](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L302) | BR29_TS18_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 6](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-024219** (BR29_TS1_TC35) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved ([test case line 34](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34)) |
| **Test data** | **step 1: [TD-TC-024219.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json)** |
| **Where is the issue** | step 1, [TD-TC-024219.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a cancellation. |

**The test data lines - actual, then expected** (`TD-TC-024219.json`):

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
| [TC-024581](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L364) | BR29_TS19_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-024590](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L373) | BR29_TS89_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p12"></a>

### 12. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 113 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 11](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-024204** (BR29_TS1_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L20)) |
| **Test data** | step 1: [TD-TC-024204.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024204.step1.purchase.json) · step 2: [TD-TC-024204.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024204.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L20)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-024182 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-024182.step1.purchase.json, TD-TC-024182.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 112 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024205](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L21) | BR29_TS1_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024206](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L22) | BR29_TS1_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024208](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L24) | BR29_TS1_TC25 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024209](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L25) | BR29_TS1_TC26 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024210](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L26) | BR29_TS1_TC27 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024211](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L27) | BR29_TS1_TC28 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024219](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34) | BR29_TS1_TC35 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-024221](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L36) | BR29_TS1_TC37 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-024243](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L55) | BR29_TS2_TC19 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-024244](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L56) | BR29_TS2_TC20 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024245](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L57) | BR29_TS2_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024247](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L59) | BR29_TS2_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024248](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L60) | BR29_TS2_TC24 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024249](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L61) | BR29_TS2_TC25 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024250](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L62) | BR29_TS2_TC26 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024276](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L84) | BR29_TS3_TC20 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-024277](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L85) | BR29_TS3_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024278](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L86) | BR29_TS3_TC22 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024280](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L88) | BR29_TS3_TC24 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024281](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L89) | BR29_TS3_TC25 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024282](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L90) | BR29_TS3_TC26 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024283](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L91) | BR29_TS3_TC27 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024309](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L113) | BR29_TS4_TC19 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-024310](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L114) | BR29_TS4_TC20 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024311](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L115) | BR29_TS4_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024313](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L117) | BR29_TS4_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024314](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L118) | BR29_TS4_TC24 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024315](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L119) | BR29_TS4_TC25 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024316](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L120) | BR29_TS4_TC26 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024340](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141) | BR29_TS5_TC19 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-024341](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142) | BR29_TS5_TC20 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024342](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143) | BR29_TS5_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024344](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145) | BR29_TS5_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024345](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146) | BR29_TS5_TC24 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024346](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147) | BR29_TS5_TC25 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024347](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148) | BR29_TS5_TC26 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024375](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L171) | BR29_TS6_TC19 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-024376](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L172) | BR29_TS6_TC20 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-024377](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L173) | BR29_TS6_TC21 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024379](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L175) | BR29_TS6_TC23 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-024380](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L176) | BR29_TS6_TC24 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-024381](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L177) | BR29_TS6_TC25 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-024382](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L178) | BR29_TS6_TC26 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-024392](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L187) | BR29_TS7_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024393](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L188) | BR29_TS7_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024405](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L199) | BR29_TS8_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024406](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L200) | BR29_TS8_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024418](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L211) | BR29_TS9_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024419](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L212) | BR29_TS9_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024431](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L223) | BR29_TS10_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024432](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L224) | BR29_TS10_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024444](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235) | BR29_TS11_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024445](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236) | BR29_TS11_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024456](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L247) | BR29_TS12_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024457](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L248) | BR29_TS12_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-024465](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L255) | BR29_TS13_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-024466](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L256) | BR29_TS13_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-024467](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L257) | BR29_TS13_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024468](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L258) | BR29_TS13_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024469](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L259) | BR29_TS13_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024470](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L260) | BR29_TS13_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024471](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L261) | BR29_TS13_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024472](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) | BR29_TS13_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024475](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L264) | BR29_TS14_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-024476](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L265) | BR29_TS14_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024477](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L266) | BR29_TS14_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024478](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L267) | BR29_TS14_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024479](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L268) | BR29_TS14_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024480](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L269) | BR29_TS14_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024481](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L270) | BR29_TS14_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024484](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L272) | BR29_TS15_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-024485](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L273) | BR29_TS15_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024486](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L274) | BR29_TS15_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024487](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L275) | BR29_TS15_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024488](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L276) | BR29_TS15_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024489](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277) | BR29_TS15_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024490](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L278) | BR29_TS15_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024493](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L280) | BR29_TS16_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-024494](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L281) | BR29_TS16_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024495](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L282) | BR29_TS16_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024496](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L283) | BR29_TS16_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024497](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L284) | BR29_TS16_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024498](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285) | BR29_TS16_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024499](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L286) | BR29_TS16_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024502](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L288) | BR29_TS17_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-024503](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289) | BR29_TS17_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024504](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290) | BR29_TS17_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024505](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L291) | BR29_TS17_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024506](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292) | BR29_TS17_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293) | BR29_TS17_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024508](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294) | BR29_TS17_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024510](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L296) | BR29_TS18_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-024511](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L297) | BR29_TS18_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-024512](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L298) | BR29_TS18_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-024513](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L299) | BR29_TS18_TC6 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-024514](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L300) | BR29_TS18_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024515](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L301) | BR29_TS18_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024516](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L302) | BR29_TS18_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-024526](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L310) | BR29_TS74_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024529](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L313) | BR29_TS75_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024532](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L316) | BR29_TS76_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024535](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L319) | BR29_TS77_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024538](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L322) | BR29_TS78_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-024555](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L339) | BR29_TS84_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-024556](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L340) | BR29_TS85_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-024557](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L341) | BR29_TS86_TC3 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-024558](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L342) | BR29_TS87_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-024559](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L343) | BR29_TS88_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-024581](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L364) | BR29_TS19_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-024582](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L365) | BR29_TS19_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Hospitality POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-024590](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L373) | BR29_TS89_TC4 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-024591](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L374) | BR29_TS89_TC5 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE MCC 5542 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |

</details>

<a id="p13"></a>

### 13. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 35 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md - Defect 14](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-024183** (BR29_TS1_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-024183.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024183.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 34 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-024190](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L8) | BR29_TS1_TC9 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-024199](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L16) | BR29_TS1_TC17 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-024222](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L37) | BR29_TS2_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-024229](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L43) | BR29_TS2_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-024238](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L51) | BR29_TS2_TC15 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-024255](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L66) | BR29_TS3_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-024262](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L72) | BR29_TS3_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-024271](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L80) | BR29_TS3_TC16 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-024288](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L95) | BR29_TS4_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-024295](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L101) | BR29_TS4_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-024304](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L109) | BR29_TS4_TC15 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-024321](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124) | BR29_TS5_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-024328](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L130) | BR29_TS5_TC8 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-024337](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L138) | BR29_TS5_TC16 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-024354](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L153) | BR29_TS6_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-024361](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L159) | BR29_TS6_TC7 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-024370](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L167) | BR29_TS6_TC15 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-024561](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344) | BR29_TS1_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-024562](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L345) | BR29_TS15_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Card Discretionary Block Data one byte over its documented maximum length (51) → declined |
| [TC-024563](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L346) | BR29_TS8_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-024564](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L347) | BR29_TS18_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Odometer one byte over its documented maximum length (8) → declined |
| [TC-024565](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L348) | BR29_TS18_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-024566](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L349) | BR29_TS12_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-024567](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) | BR29_TS7_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-024568](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L351) | BR29_TS14_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Department # one byte over its documented maximum length (12) → declined |
| [TC-024569](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L352) | BR29_TS3_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Vehicle ID# one byte over its documented maximum length (8) → declined |
| [TC-024570](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L353) | BR29_TS10_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Authorization Only Product Amount one byte over its documented maximum length (12) → declined |
| [TC-024571](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L354) | BR29_TS16_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-024572](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L355) | BR29_TS15_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-024573](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L356) | BR29_TS74_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-024574](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L357) | BR29_TS78_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture Required field Prompt Code omitted → declined |
| [TC-024575](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L358) | BR29_TS86_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |
| [TC-024576](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L359) | BR29_TS86_TC2 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Customer Data contains a character outside its character type (AN) → declined |
| [TC-024577](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) | BR29_TS5_TC1 | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `acormida_bp_paypoint_fleet:main:20261130-172244-390606` (validated 2026-11-30T17:23, status `finalized`).
- Only defects are listed. Not listed here: 7 points to confirm with BUYPASS / SME (84 test cases), 3 kinds of value awaited from the client or at run time (377 test cases), 6 findings the AI review checked and rejected (6 test cases), 312 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md](Acormida_%28BP_PayPoint%29_Fleet_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key acormida_bp_paypoint_fleet:main:20261130-172244-390606`
