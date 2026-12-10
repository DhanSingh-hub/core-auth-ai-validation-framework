# WEX ISO Fleet run 65BR-27-11 - defects explained simply

This is the easy-read version of [WEX_ISO_Fleet_Defect_Demo_Sheet.md](WEX_ISO_Fleet_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `wex_iso_fleet`, main part, 379 test cases · run key `wex_iso_fleet:main:20261130-172007-64519c` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**14 defects** in 377 test cases of the 379 test cases of this part · priority High 11 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-038116 | 1 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-037934 | 18 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-037806 | 58 | not reviewed - the same finding was sent to BUYPASS / SME on TC-037805 |
| 4 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-037734 | 116 | not reviewed - the same finding was rejected on TC-037733 |
| 5 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-037872 | 14 | not reviewed - the same finding was rejected on TC-037871 |
| 6 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-038105 | 2 | not reviewed |
| 7 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p7) | High | TC-038099 | 3 | not reviewed - the same finding was sent to BUYPASS / SME on TC-037756 |
| 8 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-037721 | 259 | not reviewed - the same finding was rejected on TC-037720 |
| 9 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-037860 | 34 | not reviewed - the same finding was rejected on TC-037859 |
| 10 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-037789 | 29 | not reviewed - the same finding was rejected on TC-037750 |
| 11 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-037757 | 3 | not reviewed |
| 12 | [Expected Response Code not stated for a step, or several codes accepted](#p12) | Medium | TC-037742 | 113 | not reviewed - the same finding was sent to BUYPASS / SME on TC-037720 |
| 13 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p13) | Low | TC-037721 | 40 | not reviewed |
| 14 | [The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p14) | Low | TC-037768 | 5 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 2](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-038116** (BR63_TS5_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 361](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L361)) |
| **Test data** | **step 1: [TD-TC-038116.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-038116.json)** |
| **Where is the issue** | step 1, [TD-TC-038116.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-038116.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P5 (TABLE_030_MISSING, not in the worklist): opened TD-TC-038116.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.561 requires it') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-038116.json`):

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

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 18 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 3](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-037934** (BR63_TS7_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 191](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L191)) |
| **Test data** | step 1: [TD-TC-037934.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037934.step1.auth-only.json) · step 2: [TD-TC-037934.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037934.step2.completion.json) · **step 3: [TD-TC-037934.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037934.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-037934.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037934.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-037934.step3.totals.json`):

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
| [TC-037935](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L192) | BR63_TS7_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-037947](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L203) | BR63_TS8_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037948](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L204) | BR63_TS8_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-037960](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L215) | BR63_TS9_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037961](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L216) | BR63_TS9_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-037973](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L227) | BR63_TS10_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037974](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L228) | BR63_TS10_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-037986](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L239) | BR63_TS11_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037987](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L240) | BR63_TS11_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-037998](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L251) | BR63_TS12_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037999](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L252) | BR63_TS12_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-038009](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L261) | BR63_TS13_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038018](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L269) | BR63_TS14_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038027](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L277) | BR63_TS15_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038036](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L285) | BR63_TS16_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038045](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L293) | BR63_TS17_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038053](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L301) | BR63_TS18_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 58 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 1](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-037806** (BR63_TS3_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 77](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L77)) |
| **Test data** | step 1: [TD-TC-037806.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037806.step1.purchase.json) · **step 2: [TD-TC-037806.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037806.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-037806.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037806.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0427` |
| **Expected** | `CardDiscretionaryBlockData` = `2704` - the expiry as YYMM (the original's MMYY `0427` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0427' (April 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2704'; the file repeats '0427', which read as YYMM is month '27' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-037806.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0427",
// expected
"CardDiscretionaryBlockData": "2704",  // INFO: the wire message sends AccountNumber '=' this value: 5563835429133579=0427; D-16: expiry as YYMM - the original's MMYY 0427 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-037805 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-037805.step1.purchase.json and TD-TC-037805.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0130) and repeats 0130, which read in the storage format YYMM is month 30 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to WEX ISO Fleet. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 57 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-037807](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L78) | BR63_TS3_TC14 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037808](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L79) | BR63_TS3_TC15 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037814](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L84) | BR63_TS3_TC20 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-037815](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L85) | BR63_TS3_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-037816](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L86) | BR63_TS3_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037817](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L87) | BR63_TS3_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-037818](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L88) | BR63_TS3_TC24 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-037819](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L89) | BR63_TS3_TC25 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-037820](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L90) | BR63_TS3_TC26 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-037821](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L91) | BR63_TS3_TC27 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-037838](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L105) | BR63_TS4_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037839](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L106) | BR63_TS4_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037840](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L107) | BR63_TS4_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037841](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L108) | BR63_TS4_TC14 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037847](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L113) | BR63_TS4_TC19 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-037848](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L114) | BR63_TS4_TC20 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-037849](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L115) | BR63_TS4_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037850](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L116) | BR63_TS4_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-037851](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L117) | BR63_TS4_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-037852](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L118) | BR63_TS4_TC24 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-037853](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L119) | BR63_TS4_TC25 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-037854](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L120) | BR63_TS4_TC26 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-037871](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L134) | BR63_TS5_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037872](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L135) | BR63_TS5_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037873](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L136) | BR63_TS5_TC14 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037874](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L137) | BR63_TS5_TC15 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037878](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L141) | BR63_TS5_TC19 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-037879](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L142) | BR63_TS5_TC20 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-037880](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L143) | BR63_TS5_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037881](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L144) | BR63_TS5_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-037882](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L145) | BR63_TS5_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-037883](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L146) | BR63_TS5_TC24 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-037884](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L147) | BR63_TS5_TC25 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-037885](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L148) | BR63_TS5_TC26 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-037956](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L211) | BR63_TS9_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037957](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L212) | BR63_TS9_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037969](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L223) | BR63_TS10_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037970](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L224) | BR63_TS10_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037982](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L235) | BR63_TS11_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037983](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L236) | BR63_TS11_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-038023](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L273) | BR63_TS15_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038024](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L274) | BR63_TS15_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038025](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L275) | BR63_TS15_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-038026](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L276) | BR63_TS15_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038027](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L277) | BR63_TS15_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038032](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L281) | BR63_TS16_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038033](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L282) | BR63_TS16_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038034](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L283) | BR63_TS16_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-038035](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L284) | BR63_TS16_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038036](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L285) | BR63_TS16_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038041](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L289) | BR63_TS17_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038042](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L290) | BR63_TS17_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038043](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L291) | BR63_TS17_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-038044](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L292) | BR63_TS17_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038045](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L293) | BR63_TS17_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038070](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L316) | BR63_TS76_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038073](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L319) | BR63_TS77_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p4"></a>

### 4. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 116 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 2](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-037734** (BR63_TS1_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 13](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L13)) |
| **Test data** | **step 1: [TD-TC-037734.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037734.step1.purchase.json)** · **step 2: [TD-TC-037734.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037734.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-037734.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037734.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-037734.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-037733 and rejected it (high confidence): Worklist main C2: Opened TD-TC-037733.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a WEX ISO Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 115 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-037735](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L14) | BR63_TS1_TC15 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037736](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L15) | BR63_TS1_TC16 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037744](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L22) | BR63_TS1_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037745](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L23) | BR63_TS1_TC24 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-037756](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L33) | BR63_TS1_TC34 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-037758](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L35) | BR63_TS1_TC36 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-037772](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L47) | BR63_TS2_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037773](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L48) | BR63_TS2_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037774](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L49) | BR63_TS2_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037775](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L50) | BR63_TS2_TC14 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037783](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L57) | BR63_TS2_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037784](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L58) | BR63_TS2_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-037805](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L76) | BR63_TS3_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037806](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L77) | BR63_TS3_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037807](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L78) | BR63_TS3_TC14 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037808](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L79) | BR63_TS3_TC15 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037816](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L86) | BR63_TS3_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037817](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L87) | BR63_TS3_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-037838](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L105) | BR63_TS4_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037839](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L106) | BR63_TS4_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037840](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L107) | BR63_TS4_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037841](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L108) | BR63_TS4_TC14 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037849](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L115) | BR63_TS4_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037850](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L116) | BR63_TS4_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-037871](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L134) | BR63_TS5_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037872](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L135) | BR63_TS5_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037873](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L136) | BR63_TS5_TC14 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037874](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L137) | BR63_TS5_TC15 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037880](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L143) | BR63_TS5_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037881](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L144) | BR63_TS5_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-037904](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L163) | BR63_TS6_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037905](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L164) | BR63_TS6_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037906](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L165) | BR63_TS6_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037907](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L166) | BR63_TS6_TC14 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037915](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L173) | BR63_TS6_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037916](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L174) | BR63_TS6_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-037927](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L184) | BR63_TS7_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-037928](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L185) | BR63_TS7_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037937](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L193) | BR63_TS7_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-037938](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L194) | BR63_TS7_TC14 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-037940](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L196) | BR63_TS8_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-037941](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L197) | BR63_TS8_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037950](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L205) | BR63_TS8_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-037951](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L206) | BR63_TS8_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-037953](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L208) | BR63_TS9_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-037954](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L209) | BR63_TS9_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037963](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L217) | BR63_TS9_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-037964](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L218) | BR63_TS9_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-037966](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L220) | BR63_TS10_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-037967](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L221) | BR63_TS10_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037976](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L229) | BR63_TS10_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-037977](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L230) | BR63_TS10_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-037979](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L232) | BR63_TS11_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-037980](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L233) | BR63_TS11_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037988](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L241) | BR63_TS11_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-037989](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L242) | BR63_TS11_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-037991](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L244) | BR63_TS12_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-037992](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L245) | BR63_TS12_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038001](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L253) | BR63_TS12_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-038002](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L254) | BR63_TS12_TC13 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-038005](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L257) | BR63_TS13_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038006](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L258) | BR63_TS13_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038008](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L260) | BR63_TS13_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038012](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L263) | BR63_TS13_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-038014](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L265) | BR63_TS14_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038015](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L266) | BR63_TS14_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038017](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L268) | BR63_TS14_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038021](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L271) | BR63_TS14_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-038023](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L273) | BR63_TS15_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038024](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L274) | BR63_TS15_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038026](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L276) | BR63_TS15_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038030](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L279) | BR63_TS15_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-038032](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L281) | BR63_TS16_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038033](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L282) | BR63_TS16_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038035](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L284) | BR63_TS16_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038039](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L287) | BR63_TS16_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-038041](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L289) | BR63_TS17_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038042](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L290) | BR63_TS17_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038044](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L292) | BR63_TS17_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038047](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L295) | BR63_TS17_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-038049](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L297) | BR63_TS18_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038050](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L298) | BR63_TS18_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038052](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L300) | BR63_TS18_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038056](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L303) | BR63_TS18_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-038064](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L310) | BR63_TS74_TC4 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038065](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L311) | BR63_TS74_TC5 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-038067](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L313) | BR63_TS75_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038068](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L314) | BR63_TS75_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-038070](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L316) | BR63_TS76_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038071](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L317) | BR63_TS76_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-038073](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L319) | BR63_TS77_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038074](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L320) | BR63_TS77_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-038076](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L322) | BR63_TS78_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038077](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L323) | BR63_TS78_TC4 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-038080](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L326) | BR63_TS79_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-038083](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L329) | BR63_TS80_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-038086](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L332) | BR63_TS81_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-038089](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L335) | BR63_TS82_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-038092](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L338) | BR63_TS83_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-038099](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L344) | BR63_TS1_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-038100](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L345) | BR63_TS15_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Card Discretionary Block Data one byte over its documented maximum length (51) → declined |
| [TC-038101](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L346) | BR63_TS8_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-038102](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L347) | BR63_TS18_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Odometer one byte over its documented maximum length (8) → declined |
| [TC-038103](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L348) | BR63_TS18_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-038104](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L349) | BR63_TS12_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-038105](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L350) | BR63_TS7_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-038106](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L351) | BR63_TS14_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Department # one byte over its documented maximum length (12) → declined |
| [TC-038107](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L352) | BR63_TS3_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Vehicle ID# one byte over its documented maximum length (8) → declined |
| [TC-038108](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L353) | BR63_TS10_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only Product Amount one byte over its documented maximum length (12) → declined |
| [TC-038109](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L354) | BR63_TS16_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-038110](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L355) | BR63_TS15_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-038111](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L356) | BR63_TS74_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Purchase Card Data Segment omitted where requires it → declined |
| [TC-038112](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L357) | BR63_TS74_TC1 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-038115](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L360) | BR63_TS86_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Customer Data contains a character outside its character type (AN) → declined |
| [TC-038116](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L361) | BR63_TS5_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p5"></a>

### 5. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 14 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 2](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-037872** (BR63_TS5_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 135](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L135)) |
| **Test data** | **step 1: [TD-TC-037872.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037872.step1.purchase.json)** · **step 2: [TD-TC-037872.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037872.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-037872.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037872.step1.purchase.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-037872.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-037871 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-037871.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a WEX ISO Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 13 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-037873](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L136) | BR63_TS5_TC14 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-037874](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L137) | BR63_TS5_TC15 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037880](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L143) | BR63_TS5_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037881](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L144) | BR63_TS5_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-037979](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L232) | BR63_TS11_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-037980](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L233) | BR63_TS11_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-037988](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L241) | BR63_TS11_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-037989](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L242) | BR63_TS11_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-038041](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L289) | BR63_TS17_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038042](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L290) | BR63_TS17_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038044](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L292) | BR63_TS17_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038047](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L295) | BR63_TS17_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-038116](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L361) | BR63_TS5_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p6"></a>

### 6. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 2](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-038105** (BR63_TS7_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined ([test case line 350](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L350)) |
| **Test data** | **step 1: [TD-TC-038105.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-038105.json)** |
| **Where is the issue** | step 1, [TD-TC-038105.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-038105.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-038105.json`):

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
| [TC-038112](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L357) | BR63_TS74_TC1 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |

</details>

<a id="p7"></a>

### 7. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 4](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d4)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-038099** (BR63_TS1_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 344](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L344)) |
| **Test data** | step 1: [TD-TC-038099.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-038099.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 344](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L344)) → `test_objective` |
| **Actual** | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

**Note:** the AI review checked this same validator finding on TC-037756 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C4: Opened TD-TC-037756.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of WEX ISO Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-038111](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L356) | BR63_TS74_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Purchase Card Data Segment omitted where requires it → declined |
| [TC-038116](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L361) | BR63_TS5_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p8"></a>

### 8. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 259 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 6](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-037721** (BR63_TS1_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-037721.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037721.json)** |
| **Where is the issue** | step 1, [TD-TC-037721.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037721.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-037721.json`):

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

**Note:** the AI review checked this same validator finding on TC-037720 and rejected it (high confidence): Worklist main C5: Opened TD-TC-037720.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a WEX ISO Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 258 test cases with the same defect (ids only - click to open)</summary>

TC-037722 (BR63_TS1_TC4), TC-037723 (BR63_TS1_TC5), TC-037724 (BR63_TS1_TC6), TC-037725 (BR63_TS1_TC7), TC-037726 (BR63_TS1_TC8), TC-037728 (BR63_TS1_TC9), TC-037729 (BR63_TS1_TC10), TC-037730 (BR63_TS1_TC11), TC-037731 (BR63_TS1_TC12), TC-037737 (BR63_TS1_TC17), TC-037739 (BR63_TS1_TC18), TC-037740 (BR63_TS1_TC19), TC-037741 (BR63_TS1_TC20), TC-037742 (BR63_TS1_TC21), TC-037743 (BR63_TS1_TC22), TC-037746 (BR63_TS1_TC25), TC-037747 (BR63_TS1_TC26), TC-037748 (BR63_TS1_TC27), TC-037749 (BR63_TS1_TC28), TC-037750 (BR63_TS1_TC29), TC-037751 (BR63_TS1_TC30), TC-037752 (BR63_TS1_TC31), TC-037754 (BR63_TS1_TC32), TC-037755 (BR63_TS1_TC33), TC-037757 (BR63_TS1_TC35), TC-037759 (BR63_TS1_TC37), TC-037760 (BR63_TS2_TC1), TC-037761 (BR63_TS2_TC2), TC-037762 (BR63_TS2_TC3), TC-037763 (BR63_TS2_TC4), TC-037764 (BR63_TS2_TC5), TC-037765 (BR63_TS2_TC6), TC-037767 (BR63_TS2_TC7), TC-037768 (BR63_TS2_TC8), TC-037769 (BR63_TS2_TC9), TC-037770 (BR63_TS2_TC10), TC-037776 (BR63_TS2_TC15), TC-037778 (BR63_TS2_TC16), TC-037779 (BR63_TS2_TC17), TC-037780 (BR63_TS2_TC18), TC-037781 (BR63_TS2_TC19), TC-037782 (BR63_TS2_TC20), TC-037785 (BR63_TS2_TC23), TC-037786 (BR63_TS2_TC24), TC-037787 (BR63_TS2_TC25), TC-037788 (BR63_TS2_TC26), TC-037789 (BR63_TS2_TC27), TC-037790 (BR63_TS2_TC28), TC-037791 (BR63_TS2_TC29), TC-037793 (BR63_TS3_TC2), TC-037794 (BR63_TS3_TC3), TC-037795 (BR63_TS3_TC4), TC-037796 (BR63_TS3_TC5), TC-037797 (BR63_TS3_TC6), TC-037798 (BR63_TS3_TC7), TC-037800 (BR63_TS3_TC8), TC-037801 (BR63_TS3_TC9), TC-037802 (BR63_TS3_TC10), TC-037803 (BR63_TS3_TC11), TC-037809 (BR63_TS3_TC16), TC-037811 (BR63_TS3_TC17), TC-037812 (BR63_TS3_TC18), TC-037813 (BR63_TS3_TC19), TC-037814 (BR63_TS3_TC20), TC-037815 (BR63_TS3_TC21), TC-037818 (BR63_TS3_TC24), TC-037819 (BR63_TS3_TC25), TC-037820 (BR63_TS3_TC26), TC-037821 (BR63_TS3_TC27), TC-037822 (BR63_TS3_TC28), TC-037823 (BR63_TS3_TC29), TC-037824 (BR63_TS3_TC30), TC-037826 (BR63_TS4_TC1), TC-037827 (BR63_TS4_TC2), TC-037828 (BR63_TS4_TC3), TC-037829 (BR63_TS4_TC4), TC-037830 (BR63_TS4_TC5), TC-037831 (BR63_TS4_TC6), TC-037833 (BR63_TS4_TC7), TC-037834 (BR63_TS4_TC8), TC-037835 (BR63_TS4_TC9), TC-037836 (BR63_TS4_TC10), TC-037842 (BR63_TS4_TC15), TC-037844 (BR63_TS4_TC16), TC-037845 (BR63_TS4_TC17), TC-037846 (BR63_TS4_TC18), TC-037847 (BR63_TS4_TC19), TC-037848 (BR63_TS4_TC20), TC-037851 (BR63_TS4_TC23), TC-037852 (BR63_TS4_TC24), TC-037853 (BR63_TS4_TC25), TC-037854 (BR63_TS4_TC26), TC-037855 (BR63_TS4_TC27), TC-037856 (BR63_TS4_TC28), TC-037857 (BR63_TS4_TC29), TC-037859 (BR63_TS5_TC2), TC-037860 (BR63_TS5_TC3), TC-037861 (BR63_TS5_TC4), TC-037862 (BR63_TS5_TC5), TC-037863 (BR63_TS5_TC6), TC-037864 (BR63_TS5_TC7), TC-037866 (BR63_TS5_TC8), TC-037867 (BR63_TS5_TC9), TC-037868 (BR63_TS5_TC10), TC-037869 (BR63_TS5_TC11), TC-037875 (BR63_TS5_TC16), TC-037876 (BR63_TS5_TC17), TC-037877 (BR63_TS5_TC18), TC-037878 (BR63_TS5_TC19), TC-037879 (BR63_TS5_TC20), TC-037882 (BR63_TS5_TC23), TC-037883 (BR63_TS5_TC24), TC-037884 (BR63_TS5_TC25), TC-037885 (BR63_TS5_TC26), TC-037886 (BR63_TS5_TC27), TC-037887 (BR63_TS5_TC28), TC-037888 (BR63_TS5_TC29), TC-037891 (BR63_TS5_TC30), TC-037892 (BR63_TS6_TC1), TC-037893 (BR63_TS6_TC2), TC-037894 (BR63_TS6_TC3), TC-037895 (BR63_TS6_TC4), TC-037896 (BR63_TS6_TC5), TC-037897 (BR63_TS6_TC6), TC-037899 (BR63_TS6_TC7), TC-037900 (BR63_TS6_TC8), TC-037901 (BR63_TS6_TC9), TC-037902 (BR63_TS6_TC10), TC-037908 (BR63_TS6_TC15), TC-037910 (BR63_TS6_TC16), TC-037911 (BR63_TS6_TC17), TC-037912 (BR63_TS6_TC18), TC-037913 (BR63_TS6_TC19), TC-037914 (BR63_TS6_TC20), TC-037917 (BR63_TS6_TC23), TC-037918 (BR63_TS6_TC24), TC-037919 (BR63_TS6_TC25), TC-037920 (BR63_TS6_TC26), TC-037921 (BR63_TS6_TC27), TC-037922 (BR63_TS6_TC28), TC-037923 (BR63_TS6_TC29), TC-037925 (BR63_TS7_TC2), TC-037926 (BR63_TS7_TC3), TC-037929 (BR63_TS7_TC6), TC-037930 (BR63_TS7_TC7), TC-037931 (BR63_TS7_TC8), TC-037932 (BR63_TS7_TC9), TC-037933 (BR63_TS7_TC10), TC-037934 (BR63_TS7_TC11), TC-037935 (BR63_TS7_TC12), TC-037939 (BR63_TS8_TC2), TC-037942 (BR63_TS8_TC5), TC-037943 (BR63_TS8_TC6), TC-037944 (BR63_TS8_TC7), TC-037945 (BR63_TS8_TC8), TC-037946 (BR63_TS8_TC9), TC-037947 (BR63_TS8_TC10), TC-037948 (BR63_TS8_TC11), TC-037952 (BR63_TS9_TC1), TC-037955 (BR63_TS9_TC4), TC-037956 (BR63_TS9_TC5), TC-037957 (BR63_TS9_TC6), TC-037958 (BR63_TS9_TC7), TC-037959 (BR63_TS9_TC8), TC-037960 (BR63_TS9_TC9), TC-037961 (BR63_TS9_TC10), TC-037965 (BR63_TS10_TC2), TC-037968 (BR63_TS10_TC5), TC-037969 (BR63_TS10_TC6), TC-037970 (BR63_TS10_TC7), TC-037971 (BR63_TS10_TC8), TC-037972 (BR63_TS10_TC9), TC-037973 (BR63_TS10_TC10), TC-037974 (BR63_TS10_TC11), TC-037978 (BR63_TS11_TC1), TC-037981 (BR63_TS11_TC4), TC-037982 (BR63_TS11_TC5), TC-037983 (BR63_TS11_TC6), TC-037984 (BR63_TS11_TC7), TC-037985 (BR63_TS11_TC8), TC-037986 (BR63_TS11_TC9), TC-037987 (BR63_TS11_TC10), TC-037990 (BR63_TS12_TC2), TC-037993 (BR63_TS12_TC5), TC-037994 (BR63_TS12_TC6), TC-037995 (BR63_TS12_TC7), TC-037996 (BR63_TS12_TC8), TC-037997 (BR63_TS12_TC9), TC-037998 (BR63_TS12_TC10), TC-037999 (BR63_TS12_TC11), TC-038003 (BR63_TS13_TC1), TC-038004 (BR63_TS13_TC2), TC-038007 (BR63_TS13_TC5), TC-038009 (BR63_TS13_TC7), TC-038010 (BR63_TS13_TC8), TC-038013 (BR63_TS14_TC2), TC-038016 (BR63_TS14_TC5), TC-038018 (BR63_TS14_TC7), TC-038019 (BR63_TS14_TC8), TC-038022 (BR63_TS15_TC3), TC-038025 (BR63_TS15_TC6), TC-038027 (BR63_TS15_TC8), TC-038028 (BR63_TS15_TC9), TC-038031 (BR63_TS16_TC2), TC-038034 (BR63_TS16_TC5), TC-038036 (BR63_TS16_TC7), TC-038037 (BR63_TS16_TC8), TC-038040 (BR63_TS17_TC1), TC-038043 (BR63_TS17_TC4), TC-038045 (BR63_TS17_TC6), TC-038046 (BR63_TS17_TC7), TC-038048 (BR63_TS18_TC3), TC-038051 (BR63_TS18_TC6), TC-038053 (BR63_TS18_TC8), TC-038054 (BR63_TS18_TC9), TC-038057 (BR63_TS24_TC1), TC-038058 (BR63_TS25_TC1), TC-038059 (BR63_TS26_TC1), TC-038060 (BR63_TS27_TC1), TC-038061 (BR63_TS28_TC1), TC-038062 (BR63_TS74_TC3), TC-038066 (BR63_TS75_TC1), TC-038069 (BR63_TS76_TC1), TC-038072 (BR63_TS77_TC1), TC-038075 (BR63_TS78_TC2), TC-038078 (BR63_TS79_TC1), TC-038079 (BR63_TS79_TC2), TC-038081 (BR63_TS80_TC1), TC-038082 (BR63_TS80_TC2), TC-038084 (BR63_TS81_TC1), TC-038085 (BR63_TS81_TC2), TC-038087 (BR63_TS82_TC1), TC-038088 (BR63_TS82_TC2), TC-038090 (BR63_TS83_TC1), TC-038091 (BR63_TS83_TC2), TC-038093 (BR63_TS84_TC1), TC-038094 (BR63_TS85_TC1), TC-038095 (BR63_TS86_TC3), TC-038096 (BR63_TS87_TC1), TC-038097 (BR63_TS88_TC1), TC-038117 (BR63_TS19_TC1), TC-038118 (BR63_TS19_TC2), TC-038119 (BR63_TS19_TC3), TC-038120 (BR63_TS19_TC4), TC-038121 (BR63_TS19_TC5), TC-038122 (BR63_TS20_TC1), TC-038123 (BR63_TS21_TC1), TC-038124 (BR63_TS22_TC1), TC-038125 (BR63_TS23_TC1), TC-038126 (BR63_TS89_TC1), TC-038127 (BR63_TS89_TC2), TC-038128 (BR63_TS89_TC3), TC-038129 (BR63_TS89_TC4), TC-038130 (BR63_TS89_TC5), TC-038131 (BR63_TS90_TC1), TC-038132 (BR63_TS91_TC1), TC-038133 (BR63_TS92_TC1), TC-038134 (BR63_TS93_TC1)

</details>

<a id="p9"></a>

### 9. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 34 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 6](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-037860** (BR63_TS5_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L125)) |
| **Test data** | **step 1: [TD-TC-037860.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037860.json)** |
| **Where is the issue** | step 1, [TD-TC-037860.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037860.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-037860.json`):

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

**Note:** the AI review checked this same validator finding on TC-037859 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-037859.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a WEX ISO Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 33 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-037861](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L126) | BR63_TS5_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved |
| [TC-037862](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L127) | BR63_TS5_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-037863](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L128) | BR63_TS5_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-037864](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L129) | BR63_TS5_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-037866](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L130) | BR63_TS5_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-037867](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L131) | BR63_TS5_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-037868](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L132) | BR63_TS5_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-037869](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L133) | BR63_TS5_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-037875](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L138) | BR63_TS5_TC16 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-037876](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L139) | BR63_TS5_TC17 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-037877](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L140) | BR63_TS5_TC18 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Fleet Data Segment sent → approved |
| [TC-037878](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L141) | BR63_TS5_TC19 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-037879](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L142) | BR63_TS5_TC20 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-037882](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L145) | BR63_TS5_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-037883](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L146) | BR63_TS5_TC24 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-037884](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L147) | BR63_TS5_TC25 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-037885](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L148) | BR63_TS5_TC26 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-037886](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L149) | BR63_TS5_TC27 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037887](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L150) | BR63_TS5_TC28 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-037888](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L151) | BR63_TS5_TC29 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-037891](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L152) | BR63_TS5_TC30 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-037978](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L231) | BR63_TS11_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-037981](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L234) | BR63_TS11_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-037982](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L235) | BR63_TS11_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037983](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L236) | BR63_TS11_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037984](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L237) | BR63_TS11_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-037985](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L238) | BR63_TS11_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-037986](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L239) | BR63_TS11_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037987](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L240) | BR63_TS11_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-038040](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L288) | BR63_TS17_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-038043](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L291) | BR63_TS17_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-038045](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L293) | BR63_TS17_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038046](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L294) | BR63_TS17_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p10"></a>

### 10. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 29 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 6](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-037789** (BR63_TS2_TC27) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 63](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L63)) |
| **Test data** | step 1: [TD-TC-037789.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037789.step1.purchase.json) · **step 2: [TD-TC-037789.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037789.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-037789.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037789.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `FL  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'FL  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-037789.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-037750 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-037750.step1.purchase.json, TD-TC-037750.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 28 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-037822](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L92) | BR63_TS3_TC28 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037855](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L121) | BR63_TS4_TC27 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037886](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L149) | BR63_TS5_TC27 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037921](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L179) | BR63_TS6_TC27 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037934](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L191) | BR63_TS7_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037935](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L192) | BR63_TS7_TC12 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-037947](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L203) | BR63_TS8_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037948](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L204) | BR63_TS8_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-037960](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L215) | BR63_TS9_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037961](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L216) | BR63_TS9_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-037973](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L227) | BR63_TS10_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037974](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L228) | BR63_TS10_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-037986](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L239) | BR63_TS11_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037987](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L240) | BR63_TS11_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-037998](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L251) | BR63_TS12_TC10 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-037999](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L252) | BR63_TS12_TC11 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-038009](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L261) | BR63_TS13_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038010](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L262) | BR63_TS13_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038018](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L269) | BR63_TS14_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038019](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L270) | BR63_TS14_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038027](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L277) | BR63_TS15_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038028](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L278) | BR63_TS15_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038036](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L285) | BR63_TS16_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038037](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L286) | BR63_TS16_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038045](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L293) | BR63_TS17_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038046](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L294) | BR63_TS17_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038053](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L301) | BR63_TS18_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038054](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L302) | BR63_TS18_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 6](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-037757** (BR63_TS1_TC35) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved ([test case line 34](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L34)) |
| **Test data** | **step 1: [TD-TC-037757.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037757.json)** |
| **Where is the issue** | step 1, [TD-TC-037757.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037757.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a cancellation. |

**The test data lines - actual, then expected** (`TD-TC-037757.json`):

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
| [TC-038120](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L365) | BR63_TS19_TC4 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-038129](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L374) | BR63_TS89_TC4 | BUYPASS ATL105 WEX ISO Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p12"></a>

### 12. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 113 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 11](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-037742** (BR63_TS1_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 20](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L20)) |
| **Test data** | step 1: [TD-TC-037742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037742.step1.purchase.json) · step 2: [TD-TC-037742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037742.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 20](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L20)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-037720 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-037720.step1.purchase.json, TD-TC-037720.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 112 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-037743](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L21) | BR63_TS1_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-037744](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L22) | BR63_TS1_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037746](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L24) | BR63_TS1_TC25 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-037747](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L25) | BR63_TS1_TC26 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-037748](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L26) | BR63_TS1_TC27 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-037749](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L27) | BR63_TS1_TC28 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-037757](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L34) | BR63_TS1_TC35 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-037759](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L36) | BR63_TS1_TC37 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-037781](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L55) | BR63_TS2_TC19 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-037782](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L56) | BR63_TS2_TC20 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-037783](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L57) | BR63_TS2_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037785](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L59) | BR63_TS2_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-037786](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L60) | BR63_TS2_TC24 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-037787](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L61) | BR63_TS2_TC25 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-037788](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L62) | BR63_TS2_TC26 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-037814](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L84) | BR63_TS3_TC20 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-037815](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L85) | BR63_TS3_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-037816](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L86) | BR63_TS3_TC22 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037818](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L88) | BR63_TS3_TC24 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-037819](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L89) | BR63_TS3_TC25 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-037820](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L90) | BR63_TS3_TC26 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-037821](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L91) | BR63_TS3_TC27 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-037847](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L113) | BR63_TS4_TC19 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-037848](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L114) | BR63_TS4_TC20 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-037849](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L115) | BR63_TS4_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037851](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L117) | BR63_TS4_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-037852](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L118) | BR63_TS4_TC24 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-037853](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L119) | BR63_TS4_TC25 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-037854](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L120) | BR63_TS4_TC26 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-037878](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L141) | BR63_TS5_TC19 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-037879](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L142) | BR63_TS5_TC20 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-037880](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L143) | BR63_TS5_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037882](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L145) | BR63_TS5_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-037883](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L146) | BR63_TS5_TC24 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-037884](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L147) | BR63_TS5_TC25 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-037885](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L148) | BR63_TS5_TC26 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-037913](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L171) | BR63_TS6_TC19 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-037914](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L172) | BR63_TS6_TC20 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-037915](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L173) | BR63_TS6_TC21 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-037917](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L175) | BR63_TS6_TC23 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-037918](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L176) | BR63_TS6_TC24 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-037919](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L177) | BR63_TS6_TC25 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-037920](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L178) | BR63_TS6_TC26 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-037930](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L187) | BR63_TS7_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037931](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L188) | BR63_TS7_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037943](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L199) | BR63_TS8_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037944](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L200) | BR63_TS8_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037956](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L211) | BR63_TS9_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037957](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L212) | BR63_TS9_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037969](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L223) | BR63_TS10_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037970](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L224) | BR63_TS10_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037982](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L235) | BR63_TS11_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037983](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L236) | BR63_TS11_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037994](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L247) | BR63_TS12_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-037995](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L248) | BR63_TS12_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-038003](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L255) | BR63_TS13_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-038004](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L256) | BR63_TS13_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-038005](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L257) | BR63_TS13_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038006](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L258) | BR63_TS13_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038007](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L259) | BR63_TS13_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-038008](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L260) | BR63_TS13_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038009](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L261) | BR63_TS13_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038010](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L262) | BR63_TS13_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038013](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L264) | BR63_TS14_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-038014](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L265) | BR63_TS14_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038015](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L266) | BR63_TS14_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038016](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L267) | BR63_TS14_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-038017](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L268) | BR63_TS14_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038018](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L269) | BR63_TS14_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038019](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L270) | BR63_TS14_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038022](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L272) | BR63_TS15_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-038023](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L273) | BR63_TS15_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038024](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L274) | BR63_TS15_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038025](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L275) | BR63_TS15_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-038026](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L276) | BR63_TS15_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038027](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L277) | BR63_TS15_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038028](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L278) | BR63_TS15_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038031](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L280) | BR63_TS16_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-038032](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L281) | BR63_TS16_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038033](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L282) | BR63_TS16_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038034](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L283) | BR63_TS16_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-038035](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L284) | BR63_TS16_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038036](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L285) | BR63_TS16_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038037](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L286) | BR63_TS16_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038040](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L288) | BR63_TS17_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-038041](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L289) | BR63_TS17_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038042](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L290) | BR63_TS17_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038043](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L291) | BR63_TS17_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-038044](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L292) | BR63_TS17_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038045](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L293) | BR63_TS17_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038046](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L294) | BR63_TS17_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038048](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L296) | BR63_TS18_TC3 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-038049](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L297) | BR63_TS18_TC4 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-038050](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L298) | BR63_TS18_TC5 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038051](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L299) | BR63_TS18_TC6 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-038052](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L300) | BR63_TS18_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038053](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L301) | BR63_TS18_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038054](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L302) | BR63_TS18_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038064](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L310) | BR63_TS74_TC4 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038067](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L313) | BR63_TS75_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038070](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L316) | BR63_TS76_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038073](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L319) | BR63_TS77_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038076](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L322) | BR63_TS78_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038093](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L339) | BR63_TS84_TC1 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-038094](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L340) | BR63_TS85_TC1 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-038095](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L341) | BR63_TS86_TC3 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-038096](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L342) | BR63_TS87_TC1 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-038097](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L343) | BR63_TS88_TC1 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-038120](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L365) | BR63_TS19_TC4 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-038121](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L366) | BR63_TS19_TC5 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Hospitality POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-038129](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L374) | BR63_TS89_TC4 | BUYPASS ATL105 WEX ISO Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-038130](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L375) | BR63_TS89_TC5 | BUYPASS ATL105 WEX ISO Fleet SAMPLE MCC 5542 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |

</details>

<a id="p13"></a>

### 13. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 40 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 14](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-037721** (BR63_TS1_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-037721.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037721.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 39 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-037728](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L8) | BR63_TS1_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-037737](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L16) | BR63_TS1_TC17 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-037760](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L37) | BR63_TS2_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-037767](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L43) | BR63_TS2_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-037768](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L44) | BR63_TS2_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved |
| [TC-037776](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L51) | BR63_TS2_TC15 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-037793](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L66) | BR63_TS3_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-037800](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L72) | BR63_TS3_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-037801](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L73) | BR63_TS3_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved |
| [TC-037809](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L80) | BR63_TS3_TC16 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-037826](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L95) | BR63_TS4_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-037833](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L101) | BR63_TS4_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-037834](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L102) | BR63_TS4_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved |
| [TC-037842](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L109) | BR63_TS4_TC15 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-037859](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L124) | BR63_TS5_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-037866](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L130) | BR63_TS5_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-037867](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L131) | BR63_TS5_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-037875](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L138) | BR63_TS5_TC16 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-037892](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L153) | BR63_TS6_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-037899](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L159) | BR63_TS6_TC7 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-037900](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L160) | BR63_TS6_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved |
| [TC-037908](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L167) | BR63_TS6_TC15 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-038099](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L344) | BR63_TS1_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-038100](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L345) | BR63_TS15_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Card Discretionary Block Data one byte over its documented maximum length (51) → declined |
| [TC-038101](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L346) | BR63_TS8_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-038102](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L347) | BR63_TS18_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Odometer one byte over its documented maximum length (8) → declined |
| [TC-038103](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L348) | BR63_TS18_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Sequence Number sent empty → declined |
| [TC-038104](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L349) | BR63_TS12_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-038105](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L350) | BR63_TS7_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-038106](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L351) | BR63_TS14_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Department # one byte over its documented maximum length (12) → declined |
| [TC-038107](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L352) | BR63_TS3_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Vehicle ID# one byte over its documented maximum length (8) → declined |
| [TC-038108](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L353) | BR63_TS10_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Authorization Only Product Amount one byte over its documented maximum length (12) → declined |
| [TC-038109](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L354) | BR63_TS16_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-038110](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L355) | BR63_TS15_TC2 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-038112](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L357) | BR63_TS74_TC1 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-038113](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L358) | BR63_TS78_TC1 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture Required field Prompt Code omitted → declined |
| [TC-038114](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L359) | BR63_TS86_TC1 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |
| [TC-038115](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L360) | BR63_TS86_TC2 | BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Manual / Keyed Merchandise Return Customer Data contains a character outside its character type (AN) → declined |
| [TC-038116](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L361) | BR63_TS5_TC1 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p14"></a>

### 14. The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** Low · **Defect id:** Q-02 / QUOTE_PAGE_DRIFT · technical details: [WEX_ISO_Fleet_Defect_Demo_Sheet.md - Defect 14](WEX_ISO_Fleet_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-037768** (BR63_TS2_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved ([test case line 44](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L44)) |
| **Test data** | step 1: [TD-TC-037768.json](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_data/TD-TC-037768.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 44](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L44)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = p.583: "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." |
| **Expected** | Cite p.584 instead of p.583. |
| **What is the issue** | The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584). |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-037801](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L73) | BR63_TS3_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved |
| [TC-037834](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L102) | BR63_TS4_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved |
| [TC-037867](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L131) | BR63_TS5_TC9 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-037900](../../../../../../../Downloads/65_BR_dump_27_11/wex_iso_fleet/test_cases/test_cases.jsonl#L160) | BR63_TS6_TC8 | BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `wex_iso_fleet:main:20261130-172007-64519c` (validated 2026-11-30T17:21, status `finalized`).
- Only defects are listed. Not listed here: 7 points to confirm with BUYPASS / SME (84 test cases), 3 kinds of value awaited from the client or at run time (378 test cases), 6 findings the AI review checked and rejected (6 test cases), 312 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [WEX_ISO_Fleet_Defect_Demo_Sheet.md](WEX_ISO_Fleet_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key wex_iso_fleet:main:20261130-172007-64519c`
