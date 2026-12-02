# FleetCor Fleet run 65BR-27-11 - defects explained simply

This is the easy-read version of [FleetCor_Fleet_Defect_Demo_Sheet.md](FleetCor_Fleet_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `fleetcor_fleet`, main part, 329 test cases · run key `fleetcor_fleet:main:20261130-172643-a9eb57` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**13 defects** in 327 test cases of the 329 test cases of this part · priority High 11 · Medium 1 · Low 1

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-021051 | 2 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-020939 | 12 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-020811 | 43 | not reviewed - the same finding was sent to BUYPASS / SME on TC-020810 |
| 4 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-020737 | 93 | not reviewed - the same finding was rejected on TC-020736 |
| 5 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-020877 | 11 | not reviewed - the same finding was rejected on TC-020876 |
| 6 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-021063 | 1 | not reviewed |
| 7 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p7) | High | TC-021045 | 2 | not reviewed - the same finding was sent to BUYPASS / SME on TC-020761 |
| 8 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-020724 | 232 | not reviewed - the same finding was rejected on TC-020723 |
| 9 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-020865 | 30 | not reviewed - the same finding was rejected on TC-020864 |
| 10 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-020794 | 17 | not reviewed - the same finding was rejected on TC-020753 |
| 11 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-020762 | 3 | not reviewed |
| 12 | [Expected Response Code not stated for a step, or several codes accepted](#p12) | Medium | TC-020745 | 68 | not reviewed - the same finding was sent to BUYPASS / SME on TC-020723 |
| 13 | [ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#p13) | Low | TC-020724 | 36 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 2](FleetCor_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-021051** (BR22_TS5_TC1) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture Partial Approval Indicator one byte over its documented maximum length (1) → declined ([test case line 298](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L298)) |
| **Test data** | **step 1: [TD-TC-021051.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-021051.json)** |
| **Where is the issue** | step 1, [TD-TC-021051.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-021051.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-021051.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Partial Approval Indicator one byte over its documented maximum length (1)') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-021051.json`):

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

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-021062](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L308) | BR22_TS5_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p2"></a>

### 2. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 12 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 3](FleetCor_Fleet_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-020939** (BR22_TS7_TC10) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 193](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L193)) |
| **Test data** | step 1: [TD-TC-020939.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020939.step1.auth-only.json) · step 2: [TD-TC-020939.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020939.step2.completion.json) · **step 3: [TD-TC-020939.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020939.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-020939.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020939.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-020939.step3.totals.json`):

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

<details><summary>The other 11 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020940](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L194) | BR22_TS7_TC11 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-020952](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L205) | BR22_TS8_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020953](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L206) | BR22_TS8_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-020965](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L217) | BR22_TS9_TC11 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020966](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L218) | BR22_TS9_TC12 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-020978](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L229) | BR22_TS10_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020979](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L230) | BR22_TS10_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-020991](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L241) | BR22_TS11_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020992](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L242) | BR22_TS11_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021003](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L253) | BR22_TS12_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021004](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L254) | BR22_TS12_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 43 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 1](FleetCor_Fleet_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-020811** (BR22_TS3_TC14) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 79](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L79)) |
| **Test data** | step 1: [TD-TC-020811.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020811.step1.purchase.json) · **step 2: [TD-TC-020811.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020811.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-020811.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020811.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0329` |
| **Expected** | `CardDiscretionaryBlockData` = `2903` - the expiry as YYMM (the original's MMYY `0329` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0329' (March 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2903'; the file repeats '0329', which read as YYMM is month '29' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-020811.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0329",
// expected
"CardDiscretionaryBlockData": "2903",  // INFO: the wire message sends AccountNumber '=' this value: 5562762017636295=0329; D-16: expiry as YYMM - the original's MMYY 0329 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-020810 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-020810.step1.purchase.json and TD-TC-020810.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1128) and repeats 1128, which read in the storage format YYMM is month 28 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to FleetCor Fleet. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 42 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020812](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L80) | BR22_TS3_TC15 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020813](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L81) | BR22_TS3_TC16 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020819](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L86) | BR22_TS3_TC21 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-020820](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L87) | BR22_TS3_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020821](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L88) | BR22_TS3_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020822](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L89) | BR22_TS3_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020823](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L90) | BR22_TS3_TC25 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020824](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L91) | BR22_TS3_TC26 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020825](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L92) | BR22_TS3_TC27 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020826](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L93) | BR22_TS3_TC28 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-020843](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L107) | BR22_TS4_TC13 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020844](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L108) | BR22_TS4_TC14 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020845](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L109) | BR22_TS4_TC15 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020846](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L110) | BR22_TS4_TC16 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020852](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L115) | BR22_TS4_TC21 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-020853](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L116) | BR22_TS4_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020854](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L117) | BR22_TS4_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020855](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L118) | BR22_TS4_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020856](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L119) | BR22_TS4_TC25 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020857](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L120) | BR22_TS4_TC26 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020858](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L121) | BR22_TS4_TC27 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020859](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L122) | BR22_TS4_TC28 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-020876](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L136) | BR22_TS5_TC13 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020877](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L137) | BR22_TS5_TC14 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020878](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L138) | BR22_TS5_TC15 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020879](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L139) | BR22_TS5_TC16 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020883](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L143) | BR22_TS5_TC20 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-020884](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L144) | BR22_TS5_TC21 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020885](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L145) | BR22_TS5_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020886](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L146) | BR22_TS5_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020887](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L147) | BR22_TS5_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020888](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L148) | BR22_TS5_TC25 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020889](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L149) | BR22_TS5_TC26 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020890](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L150) | BR22_TS5_TC27 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-020961](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L213) | BR22_TS9_TC7 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020962](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L214) | BR22_TS9_TC8 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020974](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L225) | BR22_TS10_TC5 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020975](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L226) | BR22_TS10_TC6 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020987](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L237) | BR22_TS11_TC5 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020988](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L238) | BR22_TS11_TC6 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021021](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L269) | BR22_TS55_TC4 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021024](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L272) | BR22_TS56_TC2 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p4"></a>

### 4. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 93 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 2](FleetCor_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-020737** (BR22_TS1_TC14) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 13](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L13)) |
| **Test data** | **step 1: [TD-TC-020737.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020737.step1.purchase.json)** · **step 2: [TD-TC-020737.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020737.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-020737.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020737.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-020737.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-020736 and rejected it (high confidence): Worklist main C2: Opened TD-TC-020736.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a FleetCor Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 92 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020738](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L14) | BR22_TS1_TC15 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020739](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L15) | BR22_TS1_TC16 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020747](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L22) | BR22_TS1_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020748](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L23) | BR22_TS1_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020760](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L34) | BR22_TS1_TC35 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-020761](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L35) | BR22_TS1_TC36 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-020763](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L37) | BR22_TS1_TC38 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-020777](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L49) | BR22_TS2_TC13 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020778](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L50) | BR22_TS2_TC14 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020779](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L51) | BR22_TS2_TC15 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020780](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L52) | BR22_TS2_TC16 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020788](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L59) | BR22_TS2_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020789](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L60) | BR22_TS2_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020810](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L78) | BR22_TS3_TC13 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020811](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L79) | BR22_TS3_TC14 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020812](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L80) | BR22_TS3_TC15 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020813](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L81) | BR22_TS3_TC16 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020821](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L88) | BR22_TS3_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020822](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L89) | BR22_TS3_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020843](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L107) | BR22_TS4_TC13 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020844](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L108) | BR22_TS4_TC14 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020845](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L109) | BR22_TS4_TC15 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020846](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L110) | BR22_TS4_TC16 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020854](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L117) | BR22_TS4_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020855](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L118) | BR22_TS4_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020876](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L136) | BR22_TS5_TC13 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020877](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L137) | BR22_TS5_TC14 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020878](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L138) | BR22_TS5_TC15 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020879](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L139) | BR22_TS5_TC16 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020885](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L145) | BR22_TS5_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020886](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L146) | BR22_TS5_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020909](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L165) | BR22_TS6_TC14 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020910](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L166) | BR22_TS6_TC15 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020911](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L167) | BR22_TS6_TC16 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020912](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L168) | BR22_TS6_TC17 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020920](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L175) | BR22_TS6_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020921](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L176) | BR22_TS6_TC25 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020932](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L186) | BR22_TS7_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-020933](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L187) | BR22_TS7_TC4 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020942](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L195) | BR22_TS7_TC12 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-020943](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L196) | BR22_TS7_TC13 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-020945](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L198) | BR22_TS8_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-020946](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L199) | BR22_TS8_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020955](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L207) | BR22_TS8_TC11 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-020956](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L208) | BR22_TS8_TC12 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-020958](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L210) | BR22_TS9_TC4 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-020959](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L211) | BR22_TS9_TC5 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020968](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L219) | BR22_TS9_TC13 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-020969](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L220) | BR22_TS9_TC14 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-020971](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L222) | BR22_TS10_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-020972](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L223) | BR22_TS10_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020981](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L231) | BR22_TS10_TC11 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-020982](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L232) | BR22_TS10_TC12 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-020984](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L234) | BR22_TS11_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-020985](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L235) | BR22_TS11_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020993](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L243) | BR22_TS11_TC11 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-020994](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L244) | BR22_TS11_TC12 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-020996](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L246) | BR22_TS12_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-020997](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L247) | BR22_TS12_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021006](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L255) | BR22_TS12_TC11 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-021007](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L256) | BR22_TS12_TC12 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-021015](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L263) | BR22_TS53_TC2 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021016](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L264) | BR22_TS53_TC3 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-021018](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L266) | BR22_TS54_TC2 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021019](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L267) | BR22_TS54_TC3 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-021021](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L269) | BR22_TS55_TC4 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021022](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L270) | BR22_TS55_TC5 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-021024](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L272) | BR22_TS56_TC2 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021025](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L273) | BR22_TS56_TC3 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-021027](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L275) | BR22_TS57_TC2 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021028](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L276) | BR22_TS57_TC3 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-021031](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L279) | BR22_TS58_TC4 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-021034](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L282) | BR22_TS59_TC3 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-021037](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L285) | BR22_TS60_TC3 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-021040](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L288) | BR22_TS61_TC4 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-021043](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L291) | BR22_TS62_TC3 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-021045](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L292) | BR22_TS1_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-021046](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L293) | BR22_TS2_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Fleet Employee Number one byte over its documented maximum length (10) → declined |
| [TC-021047](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L294) | BR22_TS4_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture Required field Sequence Number omitted → declined |
| [TC-021048](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L295) | BR22_TS3_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Required field Sequence Number sent empty → declined |
| [TC-021049](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L296) | BR22_TS9_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only Vehicle Number one byte over its documented maximum length (10) → declined |
| [TC-021050](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L297) | BR22_TS2_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-021051](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L298) | BR22_TS5_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-021052](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L299) | BR22_TS9_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only Department # one byte over its documented maximum length (12) → declined |
| [TC-021053](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L300) | BR22_TS4_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture Customer Data one byte over its documented maximum length (12) → declined |
| [TC-021054](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L301) | BR22_TS6_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture Product Amount one byte over its documented maximum length (12) → declined |
| [TC-021055](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L302) | BR22_TS3_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Required field Terminal Identifier omitted → declined |
| [TC-021056](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L303) | BR22_TS6_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture Required field Terminal Identifier sent empty → declined |
| [TC-021057](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L304) | BR22_TS6_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-021061](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L307) | BR22_TS61_TC1 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Chip Fallback Authorization Only Product Code contains a character outside its character type (N) → declined |
| [TC-021062](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L308) | BR22_TS5_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-021063](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L309) | BR22_TS58_TC1 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Service Level one byte over its documented maximum length (1) → declined |

</details>

<a id="p5"></a>

### 5. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 11 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 2](FleetCor_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-020877** (BR22_TS5_TC14) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 137](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L137)) |
| **Test data** | **step 1: [TD-TC-020877.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020877.step1.purchase.json)** · **step 2: [TD-TC-020877.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020877.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-020877.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020877.step1.purchase.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-020877.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-020876 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-020876.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a FleetCor Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 10 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020878](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L138) | BR22_TS5_TC15 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020879](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L139) | BR22_TS5_TC16 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020885](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L145) | BR22_TS5_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020886](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L146) | BR22_TS5_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020984](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L234) | BR22_TS11_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-020985](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L235) | BR22_TS11_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020993](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L243) | BR22_TS11_TC11 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-020994](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L244) | BR22_TS11_TC12 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-021051](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L298) | BR22_TS5_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-021062](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L308) | BR22_TS5_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p6"></a>

### 6. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 2](FleetCor_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-021063** (BR22_TS58_TC1) - BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Service Level one byte over its documented maximum length (1) → declined ([test case line 309](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L309)) |
| **Test data** | **step 1: [TD-TC-021063.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-021063.json)** |
| **Where is the issue** | step 1, [TD-TC-021063.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-021063.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-021063.json`):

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

Only this test case has this defect.

<a id="p7"></a>

### 7. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 4](FleetCor_Fleet_Defect_Demo_Sheet.md#d4)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-021045** (BR22_TS1_TC1) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 292](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L292)) |
| **Test data** | step 1: [TD-TC-021045.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-021045.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 292](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L292)) → `test_objective` |
| **Actual** | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

**Note:** the AI review checked this same validator finding on TC-020761 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C4: Opened TD-TC-020761.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of FleetCor Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-021062](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L308) | BR22_TS5_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p8"></a>

### 8. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 232 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 6](FleetCor_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-020724** (BR22_TS1_TC3) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-020724.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020724.json)** |
| **Where is the issue** | step 1, [TD-TC-020724.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020724.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-020724.json`):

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

**Note:** the AI review checked this same validator finding on TC-020723 and rejected it (high confidence): Worklist main C5: Opened TD-TC-020723.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a FleetCor Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 231 test cases with the same defect (ids only - click to open)</summary>

TC-020725 (BR22_TS1_TC4), TC-020726 (BR22_TS1_TC5), TC-020727 (BR22_TS1_TC6), TC-020728 (BR22_TS1_TC7), TC-020729 (BR22_TS1_TC8), TC-020731 (BR22_TS1_TC9), TC-020732 (BR22_TS1_TC10), TC-020733 (BR22_TS1_TC11), TC-020734 (BR22_TS1_TC12), TC-020740 (BR22_TS1_TC17), TC-020742 (BR22_TS1_TC18), TC-020743 (BR22_TS1_TC19), TC-020744 (BR22_TS1_TC20), TC-020745 (BR22_TS1_TC21), TC-020746 (BR22_TS1_TC22), TC-020749 (BR22_TS1_TC25), TC-020750 (BR22_TS1_TC26), TC-020751 (BR22_TS1_TC27), TC-020752 (BR22_TS1_TC28), TC-020753 (BR22_TS1_TC29), TC-020754 (BR22_TS1_TC30), TC-020755 (BR22_TS1_TC31), TC-020757 (BR22_TS1_TC32), TC-020758 (BR22_TS1_TC33), TC-020759 (BR22_TS1_TC34), TC-020762 (BR22_TS1_TC37), TC-020764 (BR22_TS1_TC39), TC-020765 (BR22_TS2_TC3), TC-020766 (BR22_TS2_TC4), TC-020767 (BR22_TS2_TC5), TC-020768 (BR22_TS2_TC6), TC-020769 (BR22_TS2_TC7), TC-020770 (BR22_TS2_TC8), TC-020772 (BR22_TS2_TC9), TC-020773 (BR22_TS2_TC10), TC-020774 (BR22_TS2_TC11), TC-020775 (BR22_TS2_TC12), TC-020781 (BR22_TS2_TC17), TC-020783 (BR22_TS2_TC18), TC-020784 (BR22_TS2_TC19), TC-020785 (BR22_TS2_TC20), TC-020786 (BR22_TS2_TC21), TC-020787 (BR22_TS2_TC22), TC-020790 (BR22_TS2_TC25), TC-020791 (BR22_TS2_TC26), TC-020792 (BR22_TS2_TC27), TC-020793 (BR22_TS2_TC28), TC-020794 (BR22_TS2_TC29), TC-020795 (BR22_TS2_TC30), TC-020796 (BR22_TS2_TC31), TC-020798 (BR22_TS3_TC3), TC-020799 (BR22_TS3_TC4), TC-020800 (BR22_TS3_TC5), TC-020801 (BR22_TS3_TC6), TC-020802 (BR22_TS3_TC7), TC-020803 (BR22_TS3_TC8), TC-020805 (BR22_TS3_TC9), TC-020806 (BR22_TS3_TC10), TC-020807 (BR22_TS3_TC11), TC-020808 (BR22_TS3_TC12), TC-020814 (BR22_TS3_TC17), TC-020816 (BR22_TS3_TC18), TC-020817 (BR22_TS3_TC19), TC-020818 (BR22_TS3_TC20), TC-020819 (BR22_TS3_TC21), TC-020820 (BR22_TS3_TC22), TC-020823 (BR22_TS3_TC25), TC-020824 (BR22_TS3_TC26), TC-020825 (BR22_TS3_TC27), TC-020826 (BR22_TS3_TC28), TC-020827 (BR22_TS3_TC29), TC-020828 (BR22_TS3_TC30), TC-020829 (BR22_TS3_TC31), TC-020831 (BR22_TS4_TC3), TC-020832 (BR22_TS4_TC4), TC-020833 (BR22_TS4_TC5), TC-020834 (BR22_TS4_TC6), TC-020835 (BR22_TS4_TC7), TC-020836 (BR22_TS4_TC8), TC-020838 (BR22_TS4_TC9), TC-020839 (BR22_TS4_TC10), TC-020840 (BR22_TS4_TC11), TC-020841 (BR22_TS4_TC12), TC-020847 (BR22_TS4_TC17), TC-020849 (BR22_TS4_TC18), TC-020850 (BR22_TS4_TC19), TC-020851 (BR22_TS4_TC20), TC-020852 (BR22_TS4_TC21), TC-020853 (BR22_TS4_TC22), TC-020856 (BR22_TS4_TC25), TC-020857 (BR22_TS4_TC26), TC-020858 (BR22_TS4_TC27), TC-020859 (BR22_TS4_TC28), TC-020860 (BR22_TS4_TC29), TC-020861 (BR22_TS4_TC30), TC-020862 (BR22_TS4_TC31), TC-020864 (BR22_TS5_TC3), TC-020865 (BR22_TS5_TC4), TC-020866 (BR22_TS5_TC5), TC-020867 (BR22_TS5_TC6), TC-020868 (BR22_TS5_TC7), TC-020869 (BR22_TS5_TC8), TC-020871 (BR22_TS5_TC9), TC-020872 (BR22_TS5_TC10), TC-020873 (BR22_TS5_TC11), TC-020874 (BR22_TS5_TC12), TC-020880 (BR22_TS5_TC17), TC-020881 (BR22_TS5_TC18), TC-020882 (BR22_TS5_TC19), TC-020883 (BR22_TS5_TC20), TC-020884 (BR22_TS5_TC21), TC-020887 (BR22_TS5_TC24), TC-020888 (BR22_TS5_TC25), TC-020889 (BR22_TS5_TC26), TC-020890 (BR22_TS5_TC27), TC-020891 (BR22_TS5_TC28), TC-020892 (BR22_TS5_TC29), TC-020893 (BR22_TS5_TC30), TC-020896 (BR22_TS5_TC31), TC-020897 (BR22_TS6_TC4), TC-020898 (BR22_TS6_TC5), TC-020899 (BR22_TS6_TC6), TC-020900 (BR22_TS6_TC7), TC-020901 (BR22_TS6_TC8), TC-020902 (BR22_TS6_TC9), TC-020904 (BR22_TS6_TC10), TC-020905 (BR22_TS6_TC11), TC-020906 (BR22_TS6_TC12), TC-020907 (BR22_TS6_TC13), TC-020913 (BR22_TS6_TC18), TC-020915 (BR22_TS6_TC19), TC-020916 (BR22_TS6_TC20), TC-020917 (BR22_TS6_TC21), TC-020918 (BR22_TS6_TC22), TC-020919 (BR22_TS6_TC23), TC-020922 (BR22_TS6_TC26), TC-020923 (BR22_TS6_TC27), TC-020924 (BR22_TS6_TC28), TC-020925 (BR22_TS6_TC29), TC-020926 (BR22_TS6_TC30), TC-020927 (BR22_TS6_TC31), TC-020928 (BR22_TS6_TC32), TC-020930 (BR22_TS7_TC1), TC-020931 (BR22_TS7_TC2), TC-020934 (BR22_TS7_TC5), TC-020935 (BR22_TS7_TC6), TC-020936 (BR22_TS7_TC7), TC-020937 (BR22_TS7_TC8), TC-020938 (BR22_TS7_TC9), TC-020939 (BR22_TS7_TC10), TC-020940 (BR22_TS7_TC11), TC-020944 (BR22_TS8_TC1), TC-020947 (BR22_TS8_TC4), TC-020948 (BR22_TS8_TC5), TC-020949 (BR22_TS8_TC6), TC-020950 (BR22_TS8_TC7), TC-020951 (BR22_TS8_TC8), TC-020952 (BR22_TS8_TC9), TC-020953 (BR22_TS8_TC10), TC-020957 (BR22_TS9_TC3), TC-020960 (BR22_TS9_TC6), TC-020961 (BR22_TS9_TC7), TC-020962 (BR22_TS9_TC8), TC-020963 (BR22_TS9_TC9), TC-020964 (BR22_TS9_TC10), TC-020965 (BR22_TS9_TC11), TC-020966 (BR22_TS9_TC12), TC-020970 (BR22_TS10_TC1), TC-020973 (BR22_TS10_TC4), TC-020974 (BR22_TS10_TC5), TC-020975 (BR22_TS10_TC6), TC-020976 (BR22_TS10_TC7), TC-020977 (BR22_TS10_TC8), TC-020978 (BR22_TS10_TC9), TC-020979 (BR22_TS10_TC10), TC-020983 (BR22_TS11_TC1), TC-020986 (BR22_TS11_TC4), TC-020987 (BR22_TS11_TC5), TC-020988 (BR22_TS11_TC6), TC-020989 (BR22_TS11_TC7), TC-020990 (BR22_TS11_TC8), TC-020991 (BR22_TS11_TC9), TC-020992 (BR22_TS11_TC10), TC-020995 (BR22_TS12_TC1), TC-020998 (BR22_TS12_TC4), TC-020999 (BR22_TS12_TC5), TC-021000 (BR22_TS12_TC6), TC-021001 (BR22_TS12_TC7), TC-021002 (BR22_TS12_TC8), TC-021003 (BR22_TS12_TC9), TC-021004 (BR22_TS12_TC10), TC-021008 (BR22_TS18_TC1), TC-021009 (BR22_TS19_TC1), TC-021010 (BR22_TS20_TC1), TC-021011 (BR22_TS21_TC1), TC-021012 (BR22_TS22_TC1), TC-021013 (BR22_TS53_TC1), TC-021017 (BR22_TS54_TC1), TC-021020 (BR22_TS55_TC3), TC-021023 (BR22_TS56_TC1), TC-021026 (BR22_TS57_TC1), TC-021029 (BR22_TS58_TC2), TC-021030 (BR22_TS58_TC3), TC-021032 (BR22_TS59_TC1), TC-021033 (BR22_TS59_TC2), TC-021035 (BR22_TS60_TC1), TC-021036 (BR22_TS60_TC2), TC-021038 (BR22_TS61_TC2), TC-021039 (BR22_TS61_TC3), TC-021041 (BR22_TS62_TC1), TC-021042 (BR22_TS62_TC2), TC-021064 (BR22_TS13_TC1), TC-021065 (BR22_TS13_TC2), TC-021066 (BR22_TS13_TC3), TC-021067 (BR22_TS13_TC4), TC-021068 (BR22_TS13_TC5), TC-021069 (BR22_TS13_TC6), TC-021070 (BR22_TS14_TC1), TC-021071 (BR22_TS15_TC1), TC-021072 (BR22_TS16_TC1), TC-021073 (BR22_TS17_TC1), TC-021074 (BR22_TS63_TC1), TC-021075 (BR22_TS63_TC2), TC-021076 (BR22_TS63_TC3), TC-021077 (BR22_TS63_TC4), TC-021078 (BR22_TS63_TC5), TC-021079 (BR22_TS63_TC6), TC-021080 (BR22_TS64_TC1), TC-021081 (BR22_TS65_TC1), TC-021082 (BR22_TS66_TC1), TC-021083 (BR22_TS67_TC1)

</details>

<a id="p9"></a>

### 9. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 30 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 6](FleetCor_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-020865** (BR22_TS5_TC4) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 127](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L127)) |
| **Test data** | **step 1: [TD-TC-020865.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020865.json)** |
| **Where is the issue** | step 1, [TD-TC-020865.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020865.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-020865.json`):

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

**Note:** the AI review checked this same validator finding on TC-020864 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-020864.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a FleetCor Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 29 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020866](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L128) | BR22_TS5_TC5 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved |
| [TC-020867](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L129) | BR22_TS5_TC6 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-020868](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L130) | BR22_TS5_TC7 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-020869](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L131) | BR22_TS5_TC8 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-020871](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L132) | BR22_TS5_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-020872](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L133) | BR22_TS5_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-020873](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L134) | BR22_TS5_TC11 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-020874](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L135) | BR22_TS5_TC12 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-020880](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L140) | BR22_TS5_TC17 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-020881](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L141) | BR22_TS5_TC18 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-020882](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L142) | BR22_TS5_TC19 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Fleet Data Segment sent → approved |
| [TC-020883](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L143) | BR22_TS5_TC20 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-020884](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L144) | BR22_TS5_TC21 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020887](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L147) | BR22_TS5_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020888](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L148) | BR22_TS5_TC25 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020889](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L149) | BR22_TS5_TC26 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020890](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L150) | BR22_TS5_TC27 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-020891](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L151) | BR22_TS5_TC28 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020892](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L152) | BR22_TS5_TC29 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-020893](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L153) | BR22_TS5_TC30 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-020896](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L154) | BR22_TS5_TC31 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-020983](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L233) | BR22_TS11_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-020986](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L236) | BR22_TS11_TC4 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-020987](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L237) | BR22_TS11_TC5 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020988](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L238) | BR22_TS11_TC6 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020989](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L239) | BR22_TS11_TC7 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-020990](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L240) | BR22_TS11_TC8 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-020991](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L241) | BR22_TS11_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020992](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L242) | BR22_TS11_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p10"></a>

### 10. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 17 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 6](FleetCor_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-020794** (BR22_TS2_TC29) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 65](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L65)) |
| **Test data** | step 1: [TD-TC-020794.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020794.step1.purchase.json) · **step 2: [TD-TC-020794.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020794.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-020794.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020794.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `FL  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'FL  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-020794.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-020753 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-020753.step1.purchase.json, TD-TC-020753.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 16 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020827](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L94) | BR22_TS3_TC29 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020860](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L123) | BR22_TS4_TC29 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020891](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L151) | BR22_TS5_TC28 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020926](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L181) | BR22_TS6_TC30 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020939](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L193) | BR22_TS7_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020940](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L194) | BR22_TS7_TC11 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-020952](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L205) | BR22_TS8_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020953](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L206) | BR22_TS8_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-020965](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L217) | BR22_TS9_TC11 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020966](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L218) | BR22_TS9_TC12 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-020978](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L229) | BR22_TS10_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020979](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L230) | BR22_TS10_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-020991](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L241) | BR22_TS11_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020992](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L242) | BR22_TS11_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021003](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L253) | BR22_TS12_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021004](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L254) | BR22_TS12_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 6](FleetCor_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-020762** (BR22_TS1_TC37) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved ([test case line 36](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L36)) |
| **Test data** | **step 1: [TD-TC-020762.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020762.json)** |
| **Where is the issue** | step 1, [TD-TC-020762.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020762.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a cancellation. |

**The test data lines - actual, then expected** (`TD-TC-020762.json`):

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
| [TC-021068](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L314) | BR22_TS13_TC5 | BUYPASS ATL105 FleetCor Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-021078](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L324) | BR22_TS63_TC5 | BUYPASS ATL105 FleetCor Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p12"></a>

### 12. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 68 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 11](FleetCor_Fleet_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-020745** (BR22_TS1_TC21) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 20](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L20)) |
| **Test data** | step 1: [TD-TC-020745.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020745.step1.purchase.json) · step 2: [TD-TC-020745.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020745.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 20](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L20)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-020723 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-020723.step1.purchase.json, TD-TC-020723.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 67 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020746](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L21) | BR22_TS1_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020747](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L22) | BR22_TS1_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020749](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L24) | BR22_TS1_TC25 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020750](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L25) | BR22_TS1_TC26 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020751](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L26) | BR22_TS1_TC27 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020752](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L27) | BR22_TS1_TC28 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-020759](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L33) | BR22_TS1_TC34 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved |
| [TC-020762](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L36) | BR22_TS1_TC37 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-020764](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L38) | BR22_TS1_TC39 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-020786](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L57) | BR22_TS2_TC21 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-020787](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L58) | BR22_TS2_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020788](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L59) | BR22_TS2_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020790](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L61) | BR22_TS2_TC25 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020791](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L62) | BR22_TS2_TC26 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020792](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L63) | BR22_TS2_TC27 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020793](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L64) | BR22_TS2_TC28 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-020819](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L86) | BR22_TS3_TC21 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-020820](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L87) | BR22_TS3_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020821](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L88) | BR22_TS3_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020823](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L90) | BR22_TS3_TC25 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020824](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L91) | BR22_TS3_TC26 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020825](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L92) | BR22_TS3_TC27 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020826](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L93) | BR22_TS3_TC28 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-020852](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L115) | BR22_TS4_TC21 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-020853](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L116) | BR22_TS4_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020854](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L117) | BR22_TS4_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020856](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L119) | BR22_TS4_TC25 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020857](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L120) | BR22_TS4_TC26 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020858](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L121) | BR22_TS4_TC27 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020859](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L122) | BR22_TS4_TC28 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-020883](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L143) | BR22_TS5_TC20 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-020884](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L144) | BR22_TS5_TC21 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020885](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L145) | BR22_TS5_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020887](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L147) | BR22_TS5_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020888](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L148) | BR22_TS5_TC25 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020889](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L149) | BR22_TS5_TC26 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020890](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L150) | BR22_TS5_TC27 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-020918](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L173) | BR22_TS6_TC22 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-020919](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L174) | BR22_TS6_TC23 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020920](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L175) | BR22_TS6_TC24 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020922](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L177) | BR22_TS6_TC26 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020923](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L178) | BR22_TS6_TC27 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020924](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L179) | BR22_TS6_TC28 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020925](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L180) | BR22_TS6_TC29 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-020935](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L189) | BR22_TS7_TC6 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020936](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L190) | BR22_TS7_TC7 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020948](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L201) | BR22_TS8_TC5 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020949](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L202) | BR22_TS8_TC6 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020961](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L213) | BR22_TS9_TC7 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020962](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L214) | BR22_TS9_TC8 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020974](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L225) | BR22_TS10_TC5 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020975](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L226) | BR22_TS10_TC6 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020987](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L237) | BR22_TS11_TC5 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020988](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L238) | BR22_TS11_TC6 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-020999](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L249) | BR22_TS12_TC5 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021000](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L250) | BR22_TS12_TC6 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021015](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L263) | BR22_TS53_TC2 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021018](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L266) | BR22_TS54_TC2 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021021](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L269) | BR22_TS55_TC4 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021024](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L272) | BR22_TS56_TC2 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021027](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L275) | BR22_TS57_TC2 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021067](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L313) | BR22_TS13_TC4 | BUYPASS ATL105 FleetCor Fleet SAMPLE Hospitality POS Magnetic Stripe Merchandise Return (support to confirm) → approved |
| [TC-021068](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L314) | BR22_TS13_TC5 | BUYPASS ATL105 FleetCor Fleet SAMPLE Hospitality POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-021069](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L315) | BR22_TS13_TC6 | BUYPASS ATL105 FleetCor Fleet SAMPLE Hospitality POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-021077](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L323) | BR22_TS63_TC4 | BUYPASS ATL105 FleetCor Fleet SAMPLE MCC 5542 POS Magnetic Stripe Merchandise Return (support to confirm) → approved |
| [TC-021078](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L324) | BR22_TS63_TC5 | BUYPASS ATL105 FleetCor Fleet SAMPLE MCC 5542 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-021079](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L325) | BR22_TS63_TC6 | BUYPASS ATL105 FleetCor Fleet SAMPLE MCC 5542 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |

</details>

<a id="p13"></a>

### 13. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 36 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [FleetCor_Fleet_Defect_Demo_Sheet.md - Defect 13](FleetCor_Fleet_Defect_Demo_Sheet.md#d13)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-020724** (BR22_TS1_TC3) - BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-020724.json](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_data/TD-TC-020724.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 35 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020731](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L8) | BR22_TS1_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-020740](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L16) | BR22_TS1_TC17 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-020765](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L39) | BR22_TS2_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-020772](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L45) | BR22_TS2_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-020781](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L53) | BR22_TS2_TC17 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-020798](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L68) | BR22_TS3_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-020805](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L74) | BR22_TS3_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-020814](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L82) | BR22_TS3_TC17 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-020831](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L97) | BR22_TS4_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-020838](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L103) | BR22_TS4_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-020847](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L111) | BR22_TS4_TC17 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-020864](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L126) | BR22_TS5_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-020871](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L132) | BR22_TS5_TC9 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-020880](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L140) | BR22_TS5_TC17 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-020897](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L155) | BR22_TS6_TC4 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-020904](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L161) | BR22_TS6_TC10 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-020913](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L169) | BR22_TS6_TC18 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-021045](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L292) | BR22_TS1_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-021046](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L293) | BR22_TS2_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Fleet Employee Number one byte over its documented maximum length (10) → declined |
| [TC-021047](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L294) | BR22_TS4_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture Required field Sequence Number omitted → declined |
| [TC-021048](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L295) | BR22_TS3_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Required field Sequence Number sent empty → declined |
| [TC-021049](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L296) | BR22_TS9_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only Vehicle Number one byte over its documented maximum length (10) → declined |
| [TC-021050](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L297) | BR22_TS2_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-021051](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L298) | BR22_TS5_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-021052](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L299) | BR22_TS9_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Authorization Only Department # one byte over its documented maximum length (12) → declined |
| [TC-021053](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L300) | BR22_TS4_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture Customer Data one byte over its documented maximum length (12) → declined |
| [TC-021054](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L301) | BR22_TS6_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture Product Amount one byte over its documented maximum length (12) → declined |
| [TC-021055](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L302) | BR22_TS3_TC1 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture Required field Terminal Identifier omitted → declined |
| [TC-021056](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L303) | BR22_TS6_TC3 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture Required field Terminal Identifier sent empty → declined |
| [TC-021057](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L304) | BR22_TS6_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-021059](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L305) | BR22_TS55_TC1 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture Required field Prompt Code omitted → declined |
| [TC-021060](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L306) | BR22_TS55_TC2 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-021061](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L307) | BR22_TS61_TC1 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Chip Fallback Authorization Only Product Code contains a character outside its character type (N) → declined |
| [TC-021062](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L308) | BR22_TS5_TC2 | BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-021063](../../../../../../../Downloads/65_BR_dump_27_11/fleetcor_fleet/test_cases/test_cases.jsonl#L309) | BR22_TS58_TC1 | BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Service Level one byte over its documented maximum length (1) → declined |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `fleetcor_fleet:main:20261130-172643-a9eb57` (validated 2026-11-30T17:27, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (68 test cases), 3 kinds of value awaited from the client or at run time (327 test cases), 6 findings the AI review checked and rejected (6 test cases), 267 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [FleetCor_Fleet_Defect_Demo_Sheet.md](FleetCor_Fleet_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key fleetcor_fleet:main:20261130-172643-a9eb57`
