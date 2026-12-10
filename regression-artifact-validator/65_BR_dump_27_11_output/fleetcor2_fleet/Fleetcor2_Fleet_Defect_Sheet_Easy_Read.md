# Fleetcor2 Fleet run 65BR-27-11 - defects explained simply

This is the easy-read version of [Fleetcor2_Fleet_Defect_Demo_Sheet.md](Fleetcor2_Fleet_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `fleetcor2_fleet`, main part, 378 test cases · run key `fleetcor2_fleet:main:20261130-172401-a20747` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-018158 | 1 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-017977 | 18 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-017849 | 58 | not reviewed - the same finding was sent to BUYPASS / SME on TC-017848 |
| 4 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-017777 | 115 | not reviewed - the same finding was rejected on TC-017776 |
| 5 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-017915 | 14 | not reviewed - the same finding was rejected on TC-017914 |
| 6 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-018148 | 2 | not reviewed |
| 7 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p7) | High | TC-018142 | 2 | not reviewed - the same finding was sent to BUYPASS / SME on TC-017799 |
| 8 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-017764 | 259 | not reviewed - the same finding was rejected on TC-017763 |
| 9 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-017903 | 34 | not reviewed - the same finding was rejected on TC-017902 |
| 10 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-017832 | 29 | not reviewed - the same finding was rejected on TC-017793 |
| 11 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-017800 | 3 | not reviewed |
| 12 | [Expected Response Code not stated for a step, or several codes accepted](#p12) | Medium | TC-017785 | 113 | not reviewed - the same finding was sent to BUYPASS / SME on TC-017763 |
| 13 | [ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#p13) | Low | TC-017764 | 35 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 2](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-018158** (BR16_TS5_TC1) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 360](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L360)) |
| **Test data** | **step 1: [TD-TC-018158.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-018158.json)** |
| **Where is the issue** | step 1, [TD-TC-018158.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-018158.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P5 (TABLE_030_MISSING, not in the worklist): opened TD-TC-018158.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.561 requires it') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-018158.json`):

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

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 18 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 3](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-017977** (BR16_TS7_TC11) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 191](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L191)) |
| **Test data** | step 1: [TD-TC-017977.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017977.step1.auth-only.json) · step 2: [TD-TC-017977.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017977.step2.completion.json) · **step 3: [TD-TC-017977.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017977.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-017977.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017977.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-017977.step3.totals.json`):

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
| [TC-017978](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L192) | BR16_TS7_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017990](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L203) | BR16_TS8_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017991](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L204) | BR16_TS8_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018003](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L215) | BR16_TS9_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018004](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L216) | BR16_TS9_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018016](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L227) | BR16_TS10_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018017](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L228) | BR16_TS10_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018029](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L239) | BR16_TS11_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018030](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L240) | BR16_TS11_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018041](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L251) | BR16_TS12_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018042](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L252) | BR16_TS12_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018052](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L261) | BR16_TS13_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018061](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L269) | BR16_TS14_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018070](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L277) | BR16_TS15_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018079](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L285) | BR16_TS16_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018088](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L293) | BR16_TS17_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018096](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L301) | BR16_TS18_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 58 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 1](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-017849** (BR16_TS3_TC13) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 77](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L77)) |
| **Test data** | step 1: [TD-TC-017849.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017849.step1.purchase.json) · **step 2: [TD-TC-017849.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017849.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-017849.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017849.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0730` |
| **Expected** | `CardDiscretionaryBlockData` = `3007` - the expiry as YYMM (the original's MMYY `0730` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0730' (July 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3007'; the file repeats '0730', which read as YYMM is month '30' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-017849.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0730",
// expected
"CardDiscretionaryBlockData": "3007",  // INFO: the wire message sends AccountNumber '=' this value: 5563299823614900=0730; D-16: expiry as YYMM - the original's MMYY 0730 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-017848 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-017848.step1.purchase.json and TD-TC-017848.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0829) and repeats 0829, which read in the storage format YYMM is month 29 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to Fleetcor2 Fleet. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 57 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017850](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L78) | BR16_TS3_TC14 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017851](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L79) | BR16_TS3_TC15 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017857](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L84) | BR16_TS3_TC20 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-017858](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L85) | BR16_TS3_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017859](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L86) | BR16_TS3_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017860](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L87) | BR16_TS3_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017861](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L88) | BR16_TS3_TC24 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017862](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L89) | BR16_TS3_TC25 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017863](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L90) | BR16_TS3_TC26 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017864](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L91) | BR16_TS3_TC27 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017881](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L105) | BR16_TS4_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017882](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L106) | BR16_TS4_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017883](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L107) | BR16_TS4_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017884](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L108) | BR16_TS4_TC14 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017890](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L113) | BR16_TS4_TC19 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-017891](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L114) | BR16_TS4_TC20 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017892](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L115) | BR16_TS4_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017893](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L116) | BR16_TS4_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017894](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L117) | BR16_TS4_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017895](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L118) | BR16_TS4_TC24 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017896](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L119) | BR16_TS4_TC25 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017897](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L120) | BR16_TS4_TC26 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017914](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L134) | BR16_TS5_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017915](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L135) | BR16_TS5_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017916](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L136) | BR16_TS5_TC14 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017917](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L137) | BR16_TS5_TC15 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017921](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L141) | BR16_TS5_TC19 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-017922](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L142) | BR16_TS5_TC20 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017923](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L143) | BR16_TS5_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017924](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L144) | BR16_TS5_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017925](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L145) | BR16_TS5_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017926](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L146) | BR16_TS5_TC24 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017927](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L147) | BR16_TS5_TC25 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017928](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L148) | BR16_TS5_TC26 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017999](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L211) | BR16_TS9_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018000](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L212) | BR16_TS9_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018012](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L223) | BR16_TS10_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018013](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L224) | BR16_TS10_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018025](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L235) | BR16_TS11_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018026](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L236) | BR16_TS11_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018066](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L273) | BR16_TS15_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018067](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L274) | BR16_TS15_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018068](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L275) | BR16_TS15_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-018069](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L276) | BR16_TS15_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018070](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L277) | BR16_TS15_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018075](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L281) | BR16_TS16_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018076](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L282) | BR16_TS16_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018077](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L283) | BR16_TS16_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-018078](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L284) | BR16_TS16_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018079](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L285) | BR16_TS16_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018084](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L289) | BR16_TS17_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018085](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L290) | BR16_TS17_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018086](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L291) | BR16_TS17_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-018087](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L292) | BR16_TS17_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018088](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L293) | BR16_TS17_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018113](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L316) | BR16_TS76_TC2 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018116](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L319) | BR16_TS77_TC2 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p4"></a>

### 4. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 115 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 2](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-017777** (BR16_TS1_TC14) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 13](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L13)) |
| **Test data** | **step 1: [TD-TC-017777.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017777.step1.purchase.json)** · **step 2: [TD-TC-017777.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017777.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-017777.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017777.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-017777.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-017776 and rejected it (high confidence): Worklist main C2: Opened TD-TC-017776.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Fleetcor2 Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 114 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017778](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L14) | BR16_TS1_TC15 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017779](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L15) | BR16_TS1_TC16 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017787](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L22) | BR16_TS1_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017788](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L23) | BR16_TS1_TC24 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017799](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L33) | BR16_TS1_TC34 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-017801](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L35) | BR16_TS1_TC36 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-017815](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L47) | BR16_TS2_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017816](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L48) | BR16_TS2_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017817](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L49) | BR16_TS2_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017818](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L50) | BR16_TS2_TC14 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017826](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L57) | BR16_TS2_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017827](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L58) | BR16_TS2_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017848](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L76) | BR16_TS3_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017849](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L77) | BR16_TS3_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017850](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L78) | BR16_TS3_TC14 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017851](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L79) | BR16_TS3_TC15 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017859](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L86) | BR16_TS3_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017860](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L87) | BR16_TS3_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017881](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L105) | BR16_TS4_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017882](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L106) | BR16_TS4_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017883](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L107) | BR16_TS4_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017884](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L108) | BR16_TS4_TC14 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017892](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L115) | BR16_TS4_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017893](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L116) | BR16_TS4_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017914](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L134) | BR16_TS5_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017915](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L135) | BR16_TS5_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017916](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L136) | BR16_TS5_TC14 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017917](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L137) | BR16_TS5_TC15 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017923](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L143) | BR16_TS5_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017924](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L144) | BR16_TS5_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017947](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L163) | BR16_TS6_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017948](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L164) | BR16_TS6_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017949](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L165) | BR16_TS6_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017950](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L166) | BR16_TS6_TC14 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017958](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L173) | BR16_TS6_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017959](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L174) | BR16_TS6_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-017970](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L184) | BR16_TS7_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-017971](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L185) | BR16_TS7_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017980](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L193) | BR16_TS7_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-017981](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L194) | BR16_TS7_TC14 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-017983](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L196) | BR16_TS8_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-017984](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L197) | BR16_TS8_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017993](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L205) | BR16_TS8_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-017994](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L206) | BR16_TS8_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-017996](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L208) | BR16_TS9_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-017997](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L209) | BR16_TS9_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018006](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L217) | BR16_TS9_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018007](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L218) | BR16_TS9_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-018009](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L220) | BR16_TS10_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018010](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L221) | BR16_TS10_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018019](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L229) | BR16_TS10_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018020](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L230) | BR16_TS10_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-018022](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L232) | BR16_TS11_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018023](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L233) | BR16_TS11_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018031](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L241) | BR16_TS11_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018032](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L242) | BR16_TS11_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-018034](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L244) | BR16_TS12_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018035](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L245) | BR16_TS12_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018044](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L253) | BR16_TS12_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018045](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L254) | BR16_TS12_TC13 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-018048](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L257) | BR16_TS13_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018049](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L258) | BR16_TS13_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018051](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L260) | BR16_TS13_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018055](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L263) | BR16_TS13_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-018057](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L265) | BR16_TS14_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018058](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L266) | BR16_TS14_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018060](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L268) | BR16_TS14_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018064](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L271) | BR16_TS14_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-018066](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L273) | BR16_TS15_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018067](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L274) | BR16_TS15_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018069](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L276) | BR16_TS15_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018073](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L279) | BR16_TS15_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-018075](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L281) | BR16_TS16_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018076](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L282) | BR16_TS16_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018078](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L284) | BR16_TS16_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018082](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L287) | BR16_TS16_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-018084](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L289) | BR16_TS17_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018085](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L290) | BR16_TS17_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018087](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L292) | BR16_TS17_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018090](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L295) | BR16_TS17_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-018092](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L297) | BR16_TS18_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018093](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L298) | BR16_TS18_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018095](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L300) | BR16_TS18_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018099](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L303) | BR16_TS18_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-018107](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L310) | BR16_TS74_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018108](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L311) | BR16_TS74_TC4 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-018110](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L313) | BR16_TS75_TC2 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018111](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L314) | BR16_TS75_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-018113](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L316) | BR16_TS76_TC2 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018114](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L317) | BR16_TS76_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-018116](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L319) | BR16_TS77_TC2 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018117](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L320) | BR16_TS77_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-018119](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L322) | BR16_TS78_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018120](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L323) | BR16_TS78_TC4 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-018123](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L326) | BR16_TS79_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-018126](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L329) | BR16_TS80_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-018129](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L332) | BR16_TS81_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-018132](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L335) | BR16_TS82_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-018135](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L338) | BR16_TS83_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-018142](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L344) | BR16_TS1_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-018143](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L345) | BR16_TS15_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Card Discretionary Block Data one byte over its documented maximum length (51) → declined |
| [TC-018144](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L346) | BR16_TS8_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-018145](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L347) | BR16_TS18_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Odometer one byte over its documented maximum length (8) → declined |
| [TC-018146](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L348) | BR16_TS18_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-018147](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L349) | BR16_TS12_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-018148](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L350) | BR16_TS7_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-018149](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L351) | BR16_TS14_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Department # one byte over its documented maximum length (12) → declined |
| [TC-018150](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L352) | BR16_TS3_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Vehicle ID# one byte over its documented maximum length (8) → declined |
| [TC-018151](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L353) | BR16_TS10_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only Product Amount one byte over its documented maximum length (12) → declined |
| [TC-018152](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L354) | BR16_TS16_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-018153](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L355) | BR16_TS15_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-018154](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L356) | BR16_TS74_TC1 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-018157](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L359) | BR16_TS86_TC2 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Customer Data contains a character outside its character type (AN) → declined |
| [TC-018158](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L360) | BR16_TS5_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p5"></a>

### 5. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 14 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 2](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-017915** (BR16_TS5_TC13) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 135](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L135)) |
| **Test data** | **step 1: [TD-TC-017915.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017915.step1.purchase.json)** · **step 2: [TD-TC-017915.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017915.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-017915.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017915.step1.purchase.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-017915.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-017914 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-017914.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Fleetcor2 Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 13 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017916](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L136) | BR16_TS5_TC14 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-017917](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L137) | BR16_TS5_TC15 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-017923](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L143) | BR16_TS5_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017924](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L144) | BR16_TS5_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018022](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L232) | BR16_TS11_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018023](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L233) | BR16_TS11_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018031](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L241) | BR16_TS11_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018032](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L242) | BR16_TS11_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-018084](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L289) | BR16_TS17_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018085](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L290) | BR16_TS17_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018087](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L292) | BR16_TS17_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018090](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L295) | BR16_TS17_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-018158](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L360) | BR16_TS5_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p6"></a>

### 6. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 2](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-018148** (BR16_TS7_TC1) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined ([test case line 350](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L350)) |
| **Test data** | **step 1: [TD-TC-018148.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-018148.json)** |
| **Where is the issue** | step 1, [TD-TC-018148.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-018148.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-018148.json`):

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
| [TC-018154](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L356) | BR16_TS74_TC1 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |

</details>

<a id="p7"></a>

### 7. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 4](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d4)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-018142** (BR16_TS1_TC1) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 344](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L344)) |
| **Test data** | step 1: [TD-TC-018142.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-018142.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 344](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L344)) → `test_objective` |
| **Actual** | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

**Note:** the AI review checked this same validator finding on TC-017799 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C4: Opened TD-TC-017799.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Fleetcor2 Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-018158](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L360) | BR16_TS5_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p8"></a>

### 8. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 259 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 6](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-017764** (BR16_TS1_TC3) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-017764.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017764.json)** |
| **Where is the issue** | step 1, [TD-TC-017764.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017764.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-017764.json`):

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

**Note:** the AI review checked this same validator finding on TC-017763 and rejected it (high confidence): Worklist main C5: Opened TD-TC-017763.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Fleetcor2 Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 258 test cases with the same defect (ids only - click to open)</summary>

TC-017765 (BR16_TS1_TC4), TC-017766 (BR16_TS1_TC5), TC-017767 (BR16_TS1_TC6), TC-017768 (BR16_TS1_TC7), TC-017769 (BR16_TS1_TC8), TC-017771 (BR16_TS1_TC9), TC-017772 (BR16_TS1_TC10), TC-017773 (BR16_TS1_TC11), TC-017774 (BR16_TS1_TC12), TC-017780 (BR16_TS1_TC17), TC-017782 (BR16_TS1_TC18), TC-017783 (BR16_TS1_TC19), TC-017784 (BR16_TS1_TC20), TC-017785 (BR16_TS1_TC21), TC-017786 (BR16_TS1_TC22), TC-017789 (BR16_TS1_TC25), TC-017790 (BR16_TS1_TC26), TC-017791 (BR16_TS1_TC27), TC-017792 (BR16_TS1_TC28), TC-017793 (BR16_TS1_TC29), TC-017794 (BR16_TS1_TC30), TC-017795 (BR16_TS1_TC31), TC-017797 (BR16_TS1_TC32), TC-017798 (BR16_TS1_TC33), TC-017800 (BR16_TS1_TC35), TC-017802 (BR16_TS1_TC37), TC-017803 (BR16_TS2_TC1), TC-017804 (BR16_TS2_TC2), TC-017805 (BR16_TS2_TC3), TC-017806 (BR16_TS2_TC4), TC-017807 (BR16_TS2_TC5), TC-017808 (BR16_TS2_TC6), TC-017810 (BR16_TS2_TC7), TC-017811 (BR16_TS2_TC8), TC-017812 (BR16_TS2_TC9), TC-017813 (BR16_TS2_TC10), TC-017819 (BR16_TS2_TC15), TC-017821 (BR16_TS2_TC16), TC-017822 (BR16_TS2_TC17), TC-017823 (BR16_TS2_TC18), TC-017824 (BR16_TS2_TC19), TC-017825 (BR16_TS2_TC20), TC-017828 (BR16_TS2_TC23), TC-017829 (BR16_TS2_TC24), TC-017830 (BR16_TS2_TC25), TC-017831 (BR16_TS2_TC26), TC-017832 (BR16_TS2_TC27), TC-017833 (BR16_TS2_TC28), TC-017834 (BR16_TS2_TC29), TC-017836 (BR16_TS3_TC2), TC-017837 (BR16_TS3_TC3), TC-017838 (BR16_TS3_TC4), TC-017839 (BR16_TS3_TC5), TC-017840 (BR16_TS3_TC6), TC-017841 (BR16_TS3_TC7), TC-017843 (BR16_TS3_TC8), TC-017844 (BR16_TS3_TC9), TC-017845 (BR16_TS3_TC10), TC-017846 (BR16_TS3_TC11), TC-017852 (BR16_TS3_TC16), TC-017854 (BR16_TS3_TC17), TC-017855 (BR16_TS3_TC18), TC-017856 (BR16_TS3_TC19), TC-017857 (BR16_TS3_TC20), TC-017858 (BR16_TS3_TC21), TC-017861 (BR16_TS3_TC24), TC-017862 (BR16_TS3_TC25), TC-017863 (BR16_TS3_TC26), TC-017864 (BR16_TS3_TC27), TC-017865 (BR16_TS3_TC28), TC-017866 (BR16_TS3_TC29), TC-017867 (BR16_TS3_TC30), TC-017869 (BR16_TS4_TC1), TC-017870 (BR16_TS4_TC2), TC-017871 (BR16_TS4_TC3), TC-017872 (BR16_TS4_TC4), TC-017873 (BR16_TS4_TC5), TC-017874 (BR16_TS4_TC6), TC-017876 (BR16_TS4_TC7), TC-017877 (BR16_TS4_TC8), TC-017878 (BR16_TS4_TC9), TC-017879 (BR16_TS4_TC10), TC-017885 (BR16_TS4_TC15), TC-017887 (BR16_TS4_TC16), TC-017888 (BR16_TS4_TC17), TC-017889 (BR16_TS4_TC18), TC-017890 (BR16_TS4_TC19), TC-017891 (BR16_TS4_TC20), TC-017894 (BR16_TS4_TC23), TC-017895 (BR16_TS4_TC24), TC-017896 (BR16_TS4_TC25), TC-017897 (BR16_TS4_TC26), TC-017898 (BR16_TS4_TC27), TC-017899 (BR16_TS4_TC28), TC-017900 (BR16_TS4_TC29), TC-017902 (BR16_TS5_TC2), TC-017903 (BR16_TS5_TC3), TC-017904 (BR16_TS5_TC4), TC-017905 (BR16_TS5_TC5), TC-017906 (BR16_TS5_TC6), TC-017907 (BR16_TS5_TC7), TC-017909 (BR16_TS5_TC8), TC-017910 (BR16_TS5_TC9), TC-017911 (BR16_TS5_TC10), TC-017912 (BR16_TS5_TC11), TC-017918 (BR16_TS5_TC16), TC-017919 (BR16_TS5_TC17), TC-017920 (BR16_TS5_TC18), TC-017921 (BR16_TS5_TC19), TC-017922 (BR16_TS5_TC20), TC-017925 (BR16_TS5_TC23), TC-017926 (BR16_TS5_TC24), TC-017927 (BR16_TS5_TC25), TC-017928 (BR16_TS5_TC26), TC-017929 (BR16_TS5_TC27), TC-017930 (BR16_TS5_TC28), TC-017931 (BR16_TS5_TC29), TC-017934 (BR16_TS5_TC30), TC-017935 (BR16_TS6_TC1), TC-017936 (BR16_TS6_TC2), TC-017937 (BR16_TS6_TC3), TC-017938 (BR16_TS6_TC4), TC-017939 (BR16_TS6_TC5), TC-017940 (BR16_TS6_TC6), TC-017942 (BR16_TS6_TC7), TC-017943 (BR16_TS6_TC8), TC-017944 (BR16_TS6_TC9), TC-017945 (BR16_TS6_TC10), TC-017951 (BR16_TS6_TC15), TC-017953 (BR16_TS6_TC16), TC-017954 (BR16_TS6_TC17), TC-017955 (BR16_TS6_TC18), TC-017956 (BR16_TS6_TC19), TC-017957 (BR16_TS6_TC20), TC-017960 (BR16_TS6_TC23), TC-017961 (BR16_TS6_TC24), TC-017962 (BR16_TS6_TC25), TC-017963 (BR16_TS6_TC26), TC-017964 (BR16_TS6_TC27), TC-017965 (BR16_TS6_TC28), TC-017966 (BR16_TS6_TC29), TC-017968 (BR16_TS7_TC2), TC-017969 (BR16_TS7_TC3), TC-017972 (BR16_TS7_TC6), TC-017973 (BR16_TS7_TC7), TC-017974 (BR16_TS7_TC8), TC-017975 (BR16_TS7_TC9), TC-017976 (BR16_TS7_TC10), TC-017977 (BR16_TS7_TC11), TC-017978 (BR16_TS7_TC12), TC-017982 (BR16_TS8_TC2), TC-017985 (BR16_TS8_TC5), TC-017986 (BR16_TS8_TC6), TC-017987 (BR16_TS8_TC7), TC-017988 (BR16_TS8_TC8), TC-017989 (BR16_TS8_TC9), TC-017990 (BR16_TS8_TC10), TC-017991 (BR16_TS8_TC11), TC-017995 (BR16_TS9_TC1), TC-017998 (BR16_TS9_TC4), TC-017999 (BR16_TS9_TC5), TC-018000 (BR16_TS9_TC6), TC-018001 (BR16_TS9_TC7), TC-018002 (BR16_TS9_TC8), TC-018003 (BR16_TS9_TC9), TC-018004 (BR16_TS9_TC10), TC-018008 (BR16_TS10_TC2), TC-018011 (BR16_TS10_TC5), TC-018012 (BR16_TS10_TC6), TC-018013 (BR16_TS10_TC7), TC-018014 (BR16_TS10_TC8), TC-018015 (BR16_TS10_TC9), TC-018016 (BR16_TS10_TC10), TC-018017 (BR16_TS10_TC11), TC-018021 (BR16_TS11_TC1), TC-018024 (BR16_TS11_TC4), TC-018025 (BR16_TS11_TC5), TC-018026 (BR16_TS11_TC6), TC-018027 (BR16_TS11_TC7), TC-018028 (BR16_TS11_TC8), TC-018029 (BR16_TS11_TC9), TC-018030 (BR16_TS11_TC10), TC-018033 (BR16_TS12_TC2), TC-018036 (BR16_TS12_TC5), TC-018037 (BR16_TS12_TC6), TC-018038 (BR16_TS12_TC7), TC-018039 (BR16_TS12_TC8), TC-018040 (BR16_TS12_TC9), TC-018041 (BR16_TS12_TC10), TC-018042 (BR16_TS12_TC11), TC-018046 (BR16_TS13_TC1), TC-018047 (BR16_TS13_TC2), TC-018050 (BR16_TS13_TC5), TC-018052 (BR16_TS13_TC7), TC-018053 (BR16_TS13_TC8), TC-018056 (BR16_TS14_TC2), TC-018059 (BR16_TS14_TC5), TC-018061 (BR16_TS14_TC7), TC-018062 (BR16_TS14_TC8), TC-018065 (BR16_TS15_TC3), TC-018068 (BR16_TS15_TC6), TC-018070 (BR16_TS15_TC8), TC-018071 (BR16_TS15_TC9), TC-018074 (BR16_TS16_TC2), TC-018077 (BR16_TS16_TC5), TC-018079 (BR16_TS16_TC7), TC-018080 (BR16_TS16_TC8), TC-018083 (BR16_TS17_TC1), TC-018086 (BR16_TS17_TC4), TC-018088 (BR16_TS17_TC6), TC-018089 (BR16_TS17_TC7), TC-018091 (BR16_TS18_TC3), TC-018094 (BR16_TS18_TC6), TC-018096 (BR16_TS18_TC8), TC-018097 (BR16_TS18_TC9), TC-018100 (BR16_TS24_TC1), TC-018101 (BR16_TS25_TC1), TC-018102 (BR16_TS26_TC1), TC-018103 (BR16_TS27_TC1), TC-018104 (BR16_TS28_TC1), TC-018105 (BR16_TS74_TC2), TC-018109 (BR16_TS75_TC1), TC-018112 (BR16_TS76_TC1), TC-018115 (BR16_TS77_TC1), TC-018118 (BR16_TS78_TC2), TC-018121 (BR16_TS79_TC1), TC-018122 (BR16_TS79_TC2), TC-018124 (BR16_TS80_TC1), TC-018125 (BR16_TS80_TC2), TC-018127 (BR16_TS81_TC1), TC-018128 (BR16_TS81_TC2), TC-018130 (BR16_TS82_TC1), TC-018131 (BR16_TS82_TC2), TC-018133 (BR16_TS83_TC1), TC-018134 (BR16_TS83_TC2), TC-018136 (BR16_TS84_TC1), TC-018137 (BR16_TS85_TC1), TC-018138 (BR16_TS86_TC3), TC-018139 (BR16_TS87_TC1), TC-018140 (BR16_TS88_TC1), TC-018159 (BR16_TS19_TC1), TC-018160 (BR16_TS19_TC2), TC-018161 (BR16_TS19_TC3), TC-018162 (BR16_TS19_TC4), TC-018163 (BR16_TS19_TC5), TC-018164 (BR16_TS20_TC1), TC-018165 (BR16_TS21_TC1), TC-018166 (BR16_TS22_TC1), TC-018167 (BR16_TS23_TC1), TC-018168 (BR16_TS89_TC1), TC-018169 (BR16_TS89_TC2), TC-018170 (BR16_TS89_TC3), TC-018171 (BR16_TS89_TC4), TC-018172 (BR16_TS89_TC5), TC-018173 (BR16_TS90_TC1), TC-018174 (BR16_TS91_TC1), TC-018175 (BR16_TS92_TC1), TC-018176 (BR16_TS93_TC1)

</details>

<a id="p9"></a>

### 9. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 34 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 6](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-017903** (BR16_TS5_TC3) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L125)) |
| **Test data** | **step 1: [TD-TC-017903.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017903.json)** |
| **Where is the issue** | step 1, [TD-TC-017903.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017903.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-017903.json`):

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

**Note:** the AI review checked this same validator finding on TC-017902 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-017902.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Fleetcor2 Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 33 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017904](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L126) | BR16_TS5_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved |
| [TC-017905](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L127) | BR16_TS5_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-017906](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L128) | BR16_TS5_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-017907](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L129) | BR16_TS5_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-017909](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L130) | BR16_TS5_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-017910](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L131) | BR16_TS5_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-017911](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L132) | BR16_TS5_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-017912](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L133) | BR16_TS5_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-017918](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L138) | BR16_TS5_TC16 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-017919](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L139) | BR16_TS5_TC17 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-017920](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L140) | BR16_TS5_TC18 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Fleet Data Segment sent → approved |
| [TC-017921](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L141) | BR16_TS5_TC19 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-017922](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L142) | BR16_TS5_TC20 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017925](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L145) | BR16_TS5_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017926](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L146) | BR16_TS5_TC24 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017927](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L147) | BR16_TS5_TC25 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017928](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L148) | BR16_TS5_TC26 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017929](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L149) | BR16_TS5_TC27 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017930](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L150) | BR16_TS5_TC28 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-017931](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L151) | BR16_TS5_TC29 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-017934](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L152) | BR16_TS5_TC30 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-018021](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L231) | BR16_TS11_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-018024](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L234) | BR16_TS11_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-018025](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L235) | BR16_TS11_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018026](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L236) | BR16_TS11_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018027](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L237) | BR16_TS11_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-018028](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L238) | BR16_TS11_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-018029](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L239) | BR16_TS11_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018030](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L240) | BR16_TS11_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018083](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L288) | BR16_TS17_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-018086](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L291) | BR16_TS17_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-018088](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L293) | BR16_TS17_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018089](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L294) | BR16_TS17_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p10"></a>

### 10. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 29 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 6](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-017832** (BR16_TS2_TC27) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 63](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L63)) |
| **Test data** | step 1: [TD-TC-017832.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017832.step1.purchase.json) · **step 2: [TD-TC-017832.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017832.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-017832.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017832.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `FL  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'FL  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-017832.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-017793 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-017793.step1.purchase.json, TD-TC-017793.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 28 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017865](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L92) | BR16_TS3_TC28 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017898](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L121) | BR16_TS4_TC27 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017929](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L149) | BR16_TS5_TC27 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017964](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L179) | BR16_TS6_TC27 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017977](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L191) | BR16_TS7_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017978](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L192) | BR16_TS7_TC12 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017990](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L203) | BR16_TS8_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017991](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L204) | BR16_TS8_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018003](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L215) | BR16_TS9_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018004](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L216) | BR16_TS9_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018016](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L227) | BR16_TS10_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018017](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L228) | BR16_TS10_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018029](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L239) | BR16_TS11_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018030](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L240) | BR16_TS11_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018041](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L251) | BR16_TS12_TC10 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018042](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L252) | BR16_TS12_TC11 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018052](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L261) | BR16_TS13_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018053](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L262) | BR16_TS13_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018061](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L269) | BR16_TS14_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018062](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L270) | BR16_TS14_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018070](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L277) | BR16_TS15_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018071](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L278) | BR16_TS15_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018079](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L285) | BR16_TS16_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018080](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L286) | BR16_TS16_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018088](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L293) | BR16_TS17_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018089](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L294) | BR16_TS17_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018096](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L301) | BR16_TS18_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018097](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L302) | BR16_TS18_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 6](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-017800** (BR16_TS1_TC35) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved ([test case line 34](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L34)) |
| **Test data** | **step 1: [TD-TC-017800.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017800.json)** |
| **Where is the issue** | step 1, [TD-TC-017800.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017800.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a cancellation. |

**The test data lines - actual, then expected** (`TD-TC-017800.json`):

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
| [TC-018162](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L364) | BR16_TS19_TC4 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-018171](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L373) | BR16_TS89_TC4 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p12"></a>

### 12. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 113 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 11](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-017785** (BR16_TS1_TC21) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 20](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L20)) |
| **Test data** | step 1: [TD-TC-017785.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017785.step1.purchase.json) · step 2: [TD-TC-017785.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017785.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 20](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L20)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-017763 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-017763.step1.purchase.json, TD-TC-017763.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 112 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017786](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L21) | BR16_TS1_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017787](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L22) | BR16_TS1_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017789](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L24) | BR16_TS1_TC25 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017790](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L25) | BR16_TS1_TC26 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017791](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L26) | BR16_TS1_TC27 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017792](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L27) | BR16_TS1_TC28 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017800](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L34) | BR16_TS1_TC35 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-017802](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L36) | BR16_TS1_TC37 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-017824](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L55) | BR16_TS2_TC19 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-017825](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L56) | BR16_TS2_TC20 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017826](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L57) | BR16_TS2_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017828](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L59) | BR16_TS2_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017829](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L60) | BR16_TS2_TC24 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017830](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L61) | BR16_TS2_TC25 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017831](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L62) | BR16_TS2_TC26 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017857](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L84) | BR16_TS3_TC20 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-017858](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L85) | BR16_TS3_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017859](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L86) | BR16_TS3_TC22 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017861](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L88) | BR16_TS3_TC24 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017862](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L89) | BR16_TS3_TC25 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017863](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L90) | BR16_TS3_TC26 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017864](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L91) | BR16_TS3_TC27 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017890](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L113) | BR16_TS4_TC19 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-017891](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L114) | BR16_TS4_TC20 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017892](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L115) | BR16_TS4_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017894](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L117) | BR16_TS4_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017895](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L118) | BR16_TS4_TC24 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017896](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L119) | BR16_TS4_TC25 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017897](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L120) | BR16_TS4_TC26 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017921](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L141) | BR16_TS5_TC19 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-017922](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L142) | BR16_TS5_TC20 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017923](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L143) | BR16_TS5_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017925](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L145) | BR16_TS5_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017926](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L146) | BR16_TS5_TC24 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017927](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L147) | BR16_TS5_TC25 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017928](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L148) | BR16_TS5_TC26 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017956](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L171) | BR16_TS6_TC19 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-017957](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L172) | BR16_TS6_TC20 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-017958](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L173) | BR16_TS6_TC21 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-017960](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L175) | BR16_TS6_TC23 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-017961](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L176) | BR16_TS6_TC24 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-017962](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L177) | BR16_TS6_TC25 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-017963](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L178) | BR16_TS6_TC26 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-017973](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L187) | BR16_TS7_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017974](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L188) | BR16_TS7_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017986](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L199) | BR16_TS8_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017987](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L200) | BR16_TS8_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-017999](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L211) | BR16_TS9_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018000](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L212) | BR16_TS9_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018012](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L223) | BR16_TS10_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018013](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L224) | BR16_TS10_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018025](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L235) | BR16_TS11_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018026](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L236) | BR16_TS11_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018037](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L247) | BR16_TS12_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018038](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L248) | BR16_TS12_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018046](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L255) | BR16_TS13_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-018047](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L256) | BR16_TS13_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-018048](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L257) | BR16_TS13_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018049](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L258) | BR16_TS13_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018050](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L259) | BR16_TS13_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-018051](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L260) | BR16_TS13_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018052](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L261) | BR16_TS13_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018053](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L262) | BR16_TS13_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018056](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L264) | BR16_TS14_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-018057](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L265) | BR16_TS14_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018058](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L266) | BR16_TS14_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018059](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L267) | BR16_TS14_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-018060](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L268) | BR16_TS14_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018061](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L269) | BR16_TS14_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018062](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L270) | BR16_TS14_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018065](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L272) | BR16_TS15_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-018066](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L273) | BR16_TS15_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018067](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L274) | BR16_TS15_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018068](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L275) | BR16_TS15_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-018069](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L276) | BR16_TS15_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018070](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L277) | BR16_TS15_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018071](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L278) | BR16_TS15_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018074](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L280) | BR16_TS16_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-018075](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L281) | BR16_TS16_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018076](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L282) | BR16_TS16_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018077](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L283) | BR16_TS16_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-018078](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L284) | BR16_TS16_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018079](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L285) | BR16_TS16_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018080](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L286) | BR16_TS16_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018083](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L288) | BR16_TS17_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-018084](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L289) | BR16_TS17_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018085](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L290) | BR16_TS17_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018086](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L291) | BR16_TS17_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-018087](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L292) | BR16_TS17_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018088](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L293) | BR16_TS17_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018089](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L294) | BR16_TS17_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018091](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L296) | BR16_TS18_TC3 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-018092](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L297) | BR16_TS18_TC4 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-018093](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L298) | BR16_TS18_TC5 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018094](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L299) | BR16_TS18_TC6 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-018095](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L300) | BR16_TS18_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018096](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L301) | BR16_TS18_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018097](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L302) | BR16_TS18_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018107](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L310) | BR16_TS74_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018110](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L313) | BR16_TS75_TC2 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018113](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L316) | BR16_TS76_TC2 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018116](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L319) | BR16_TS77_TC2 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018119](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L322) | BR16_TS78_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018136](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L339) | BR16_TS84_TC1 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-018137](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L340) | BR16_TS85_TC1 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-018138](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L341) | BR16_TS86_TC3 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-018139](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L342) | BR16_TS87_TC1 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-018140](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L343) | BR16_TS88_TC1 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-018162](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L364) | BR16_TS19_TC4 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-018163](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L365) | BR16_TS19_TC5 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Hospitality POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-018171](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L373) | BR16_TS89_TC4 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-018172](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L374) | BR16_TS89_TC5 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE MCC 5542 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |

</details>

<a id="p13"></a>

### 13. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 35 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Fleetcor2_Fleet_Defect_Demo_Sheet.md - Defect 14](Fleetcor2_Fleet_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-017764** (BR16_TS1_TC3) - BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-017764.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_data/TD-TC-017764.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 34 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017771](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L8) | BR16_TS1_TC9 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-017780](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L16) | BR16_TS1_TC17 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-017803](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L37) | BR16_TS2_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-017810](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L43) | BR16_TS2_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-017819](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L51) | BR16_TS2_TC15 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-017836](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L66) | BR16_TS3_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-017843](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L72) | BR16_TS3_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-017852](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L80) | BR16_TS3_TC16 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-017869](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L95) | BR16_TS4_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-017876](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L101) | BR16_TS4_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-017885](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L109) | BR16_TS4_TC15 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-017902](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L124) | BR16_TS5_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-017909](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L130) | BR16_TS5_TC8 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-017918](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L138) | BR16_TS5_TC16 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-017935](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L153) | BR16_TS6_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-017942](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L159) | BR16_TS6_TC7 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-017951](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L167) | BR16_TS6_TC15 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-018142](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L344) | BR16_TS1_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-018143](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L345) | BR16_TS15_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Card Discretionary Block Data one byte over its documented maximum length (51) → declined |
| [TC-018144](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L346) | BR16_TS8_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-018145](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L347) | BR16_TS18_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Odometer one byte over its documented maximum length (8) → declined |
| [TC-018146](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L348) | BR16_TS18_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-018147](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L349) | BR16_TS12_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-018148](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L350) | BR16_TS7_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-018149](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L351) | BR16_TS14_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Department # one byte over its documented maximum length (12) → declined |
| [TC-018150](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L352) | BR16_TS3_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Vehicle ID# one byte over its documented maximum length (8) → declined |
| [TC-018151](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L353) | BR16_TS10_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Authorization Only Product Amount one byte over its documented maximum length (12) → declined |
| [TC-018152](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L354) | BR16_TS16_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Chip Fallback Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-018153](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L355) | BR16_TS15_TC2 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-018154](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L356) | BR16_TS74_TC1 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-018155](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L357) | BR16_TS78_TC1 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture Required field Prompt Code omitted → declined |
| [TC-018156](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L358) | BR16_TS86_TC1 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |
| [TC-018157](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L359) | BR16_TS86_TC2 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Customer Data contains a character outside its character type (AN) → declined |
| [TC-018158](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor2_fleet/test_cases/test_cases.jsonl#L360) | BR16_TS5_TC1 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `fleetcor2_fleet:main:20261130-172401-a20747` (validated 2026-11-30T17:24, status `finalized`).
- Only defects are listed. Not listed here: 7 points to confirm with BUYPASS / SME (84 test cases), 3 kinds of value awaited from the client or at run time (377 test cases), 6 findings the AI review checked and rejected (6 test cases), 312 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Fleetcor2_Fleet_Defect_Demo_Sheet.md](Fleetcor2_Fleet_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key fleetcor2_fleet:main:20261130-172401-a20747`
