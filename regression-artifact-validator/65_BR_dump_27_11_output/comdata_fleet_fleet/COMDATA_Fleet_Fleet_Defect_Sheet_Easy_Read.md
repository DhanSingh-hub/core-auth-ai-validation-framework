# COMDATA Fleet Fleet run 65BR-27-11 - defects explained simply

This is the easy-read version of [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `comdata_fleet_fleet`, main part, 368 test cases · run key `comdata_fleet_fleet:main:20261130-172403-1545dd` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**12 defects** in 366 test cases of the 368 test cases of this part · priority High 10 · Medium 1 · Low 1

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-025421 | 3 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-025264 | 12 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-025126 | 58 | not reviewed - the same finding was sent to BUYPASS / SME on TC-025125 |
| 4 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-025052 | 114 | not reviewed - the same finding was rejected on TC-025051 |
| 5 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-025194 | 16 | not reviewed - the same finding was rejected on TC-025193 |
| 6 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-025419 | 2 | not reviewed |
| 7 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p7) | High | TC-025418 | 2 | not reviewed - the same finding was sent to BUYPASS / SME on TC-025077 |
| 8 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-025039 | 251 | not reviewed - the same finding was rejected on TC-025038 |
| 9 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-025182 | 34 | not reviewed - the same finding was rejected on TC-025181 |
| 10 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-025109 | 23 | not reviewed - the same finding was rejected on TC-025069 |
| 11 | [Expected Response Code not stated for a step, or several codes accepted](#p11) | Medium | TC-025061 | 93 | not reviewed - the same finding was sent to BUYPASS / SME on TC-025038 |
| 12 | [ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#p12) | Low | TC-025039 | 32 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 2](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-025421** (BR31_TS17_TC1) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined ([test case line 343](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343)) |
| **Test data** | **step 1: [TD-TC-025421.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json)** |
| **Where is the issue** | step 1, [TD-TC-025421.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025421.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-025421.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number omitted') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-025421.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type 'A' = Account Verification; Card Type '001' = see Appendix E.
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

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-025423](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L345) | BR31_TS11_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-025430](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352) | BR31_TS5_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p2"></a>

### 2. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 12 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 3](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-025264** (BR31_TS7_TC16) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 197](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197)) |
| **Test data** | step 1: [TD-TC-025264.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step1.auth-only.json) · step 2: [TD-TC-025264.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step2.completion.json) · **step 3: [TD-TC-025264.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-025264.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-025264.step3.totals.json`):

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
| [TC-025265](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L198) | BR31_TS7_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025282](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L214) | BR31_TS8_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025283](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L215) | BR31_TS8_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025300](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L231) | BR31_TS9_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025301](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L232) | BR31_TS9_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025318](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L248) | BR31_TS10_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025319](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L249) | BR31_TS10_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025336](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L265) | BR31_TS11_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025337](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L266) | BR31_TS11_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025353](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L282) | BR31_TS12_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025354](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L283) | BR31_TS12_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 58 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 1](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-025126** (BR31_TS3_TC12) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 77](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L77)) |
| **Test data** | step 1: [TD-TC-025126.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025126.step1.purchase.json) · **step 2: [TD-TC-025126.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025126.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-025126.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025126.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0528` |
| **Expected** | `CardDiscretionaryBlockData` = `2805` - the expiry as YYMM (the original's MMYY `0528` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0528' (May 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2805'; the file repeats '0528', which read as YYMM is month '28' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-025126.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0528",
// expected
"CardDiscretionaryBlockData": "2805",  // INFO: the wire message sends AccountNumber '=' this value: 5533434409461478=0528; D-16: expiry as YYMM - the original's MMYY 0528 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-025125 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-025125.step1.purchase.json and TD-TC-025125.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1028) and repeats 1028, which read in the storage format YYMM is month 28 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for fleet card processing; that statement is not generalized to COMDATA Fleet Fleet. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 57 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-025127](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L78) | BR31_TS3_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025128](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L79) | BR31_TS3_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025135](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L84) | BR31_TS3_TC19 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-025136](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L85) | BR31_TS3_TC20 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-025137](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L86) | BR31_TS3_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025138](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L87) | BR31_TS3_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-025139](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L88) | BR31_TS3_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-025140](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L89) | BR31_TS3_TC24 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-025141](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L90) | BR31_TS3_TC25 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-025142](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L91) | BR31_TS3_TC26 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-025159](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L105) | BR31_TS4_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025160](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L106) | BR31_TS4_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025161](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L107) | BR31_TS4_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025162](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L108) | BR31_TS4_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025169](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L113) | BR31_TS4_TC20 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-025170](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L114) | BR31_TS4_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-025171](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L115) | BR31_TS4_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025172](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L116) | BR31_TS4_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-025173](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L117) | BR31_TS4_TC24 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-025174](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L118) | BR31_TS4_TC25 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-025175](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L119) | BR31_TS4_TC26 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-025176](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L120) | BR31_TS4_TC27 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-025193](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L134) | BR31_TS5_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025194](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L135) | BR31_TS5_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025195](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L136) | BR31_TS5_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025196](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L137) | BR31_TS5_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025201](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L141) | BR31_TS5_TC19 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-025202](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L142) | BR31_TS5_TC20 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-025203](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L143) | BR31_TS5_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025204](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L144) | BR31_TS5_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-025205](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L145) | BR31_TS5_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-025206](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L146) | BR31_TS5_TC24 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-025207](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L147) | BR31_TS5_TC25 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-025208](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L148) | BR31_TS5_TC26 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-025288](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L219) | BR31_TS9_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-025289](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L220) | BR31_TS9_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025292](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L223) | BR31_TS9_TC6 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved |
| [TC-025294](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L225) | BR31_TS9_TC8 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025295](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L226) | BR31_TS9_TC9 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025298](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L229) | BR31_TS9_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025299](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L230) | BR31_TS9_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-025306](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L236) | BR31_TS10_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-025307](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L237) | BR31_TS10_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025310](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L240) | BR31_TS10_TC6 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-025312](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L242) | BR31_TS10_TC8 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025313](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L243) | BR31_TS10_TC9 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025316](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L246) | BR31_TS10_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025317](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L247) | BR31_TS10_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-025324](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L253) | BR31_TS11_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-025325](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L254) | BR31_TS11_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025328](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L257) | BR31_TS11_TC7 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-025330](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L259) | BR31_TS11_TC9 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025331](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L260) | BR31_TS11_TC10 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025334](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L263) | BR31_TS11_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025335](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L264) | BR31_TS11_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-025394](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L316) | BR31_TS76_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025397](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L319) | BR31_TS77_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p4"></a>

### 4. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 114 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 2](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-025052** (BR31_TS1_TC14) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 13](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L13)) |
| **Test data** | **step 1: [TD-TC-025052.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step1.purchase.json)** · **step 2: [TD-TC-025052.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-025052.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025052.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-025052.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-025051 and rejected it (high confidence): Worklist main C2: Opened TD-TC-025051.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a COMDATA Fleet Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 113 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-025053](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L14) | BR31_TS1_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025054](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L15) | BR31_TS1_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025063](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L22) | BR31_TS1_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025064](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L23) | BR31_TS1_TC24 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-025076](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L34) | BR31_TS1_TC35 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-025077](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L35) | BR31_TS1_TC36 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-025078](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L36) | BR31_TS1_TC37 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-025091](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L47) | BR31_TS2_TC11 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025092](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L48) | BR31_TS2_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025093](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L49) | BR31_TS2_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025094](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L50) | BR31_TS2_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025103](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L57) | BR31_TS2_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025104](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L58) | BR31_TS2_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-025125](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L76) | BR31_TS3_TC11 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025126](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L77) | BR31_TS3_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025127](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L78) | BR31_TS3_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025128](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L79) | BR31_TS3_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025137](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L86) | BR31_TS3_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025138](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L87) | BR31_TS3_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-025159](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L105) | BR31_TS4_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025160](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L106) | BR31_TS4_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025161](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L107) | BR31_TS4_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025162](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L108) | BR31_TS4_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025171](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L115) | BR31_TS4_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025172](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L116) | BR31_TS4_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-025193](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L134) | BR31_TS5_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025194](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L135) | BR31_TS5_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025195](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L136) | BR31_TS5_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025196](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L137) | BR31_TS5_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025203](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L143) | BR31_TS5_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025204](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L144) | BR31_TS5_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-025227](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L163) | BR31_TS6_TC11 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025228](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L164) | BR31_TS6_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025229](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L165) | BR31_TS6_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025230](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L166) | BR31_TS6_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025239](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L173) | BR31_TS6_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025240](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L174) | BR31_TS6_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-025252](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L185) | BR31_TS7_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-025253](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L186) | BR31_TS7_TC5 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025254](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L187) | BR31_TS7_TC6 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-025255](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L188) | BR31_TS7_TC7 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025262](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L195) | BR31_TS7_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025267](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L199) | BR31_TS7_TC18 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-025268](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L200) | BR31_TS7_TC19 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-025270](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L202) | BR31_TS8_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-025271](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L203) | BR31_TS8_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025272](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L204) | BR31_TS8_TC5 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-025273](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L205) | BR31_TS8_TC6 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025280](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L212) | BR31_TS8_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025285](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L216) | BR31_TS8_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-025286](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L217) | BR31_TS8_TC18 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-025288](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L219) | BR31_TS9_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-025289](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L220) | BR31_TS9_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025290](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L221) | BR31_TS9_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-025291](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L222) | BR31_TS9_TC5 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025298](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L229) | BR31_TS9_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025303](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L233) | BR31_TS9_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-025304](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L234) | BR31_TS9_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-025306](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L236) | BR31_TS10_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-025307](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L237) | BR31_TS10_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025308](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L238) | BR31_TS10_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-025309](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L239) | BR31_TS10_TC5 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025316](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L246) | BR31_TS10_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025321](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L250) | BR31_TS10_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-025322](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L251) | BR31_TS10_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-025324](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L253) | BR31_TS11_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-025325](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L254) | BR31_TS11_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025326](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L255) | BR31_TS11_TC5 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-025327](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L256) | BR31_TS11_TC6 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025334](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L263) | BR31_TS11_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025338](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L267) | BR31_TS11_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-025339](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L268) | BR31_TS11_TC18 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-025341](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L270) | BR31_TS12_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-025342](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L271) | BR31_TS12_TC5 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025343](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L272) | BR31_TS12_TC6 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-025344](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L273) | BR31_TS12_TC7 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025351](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L280) | BR31_TS12_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025356](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L284) | BR31_TS12_TC18 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-025357](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L285) | BR31_TS12_TC19 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-025361](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L288) | BR31_TS13_TC5 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (card issuer declines) → declined |
| [TC-025365](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L291) | BR31_TS14_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Account Verification (card issuer declines) → declined |
| [TC-025369](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L294) | BR31_TS15_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Account Verification (card issuer declines) → declined |
| [TC-025373](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L297) | BR31_TS16_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Account Verification (card issuer declines) → declined |
| [TC-025376](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L300) | BR31_TS17_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification (card issuer declines) → declined |
| [TC-025380](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L303) | BR31_TS18_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification (card issuer declines) → declined |
| [TC-025388](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L310) | BR31_TS74_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025389](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L311) | BR31_TS74_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-025391](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L313) | BR31_TS75_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025392](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L314) | BR31_TS75_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-025394](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L316) | BR31_TS76_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025395](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L317) | BR31_TS76_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-025397](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L319) | BR31_TS77_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025398](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L320) | BR31_TS77_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-025400](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L322) | BR31_TS78_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025401](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L323) | BR31_TS78_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-025404](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L326) | BR31_TS79_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-025407](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L329) | BR31_TS80_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined |
| [TC-025410](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L332) | BR31_TS81_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Manual / Keyed Authorization Only (card issuer declines) → declined |
| [TC-025413](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L335) | BR31_TS82_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Chip Fallback Authorization Only (card issuer declines) → declined |
| [TC-025416](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L338) | BR31_TS83_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined |
| [TC-025417](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L339) | BR31_TS12_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Product Code contains a character outside its character type (N) → declined |
| [TC-025418](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L340) | BR31_TS1_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-025419](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341) | BR31_TS13_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Approval Number one byte over its documented maximum length (6) → declined |
| [TC-025420](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L342) | BR31_TS14_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Account Verification Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-025421](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343) | BR31_TS17_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined |
| [TC-025422](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L344) | BR31_TS8_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Sequence Number one byte over its documented maximum length (6) → declined |
| [TC-025423](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L345) | BR31_TS11_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-025424](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L346) | BR31_TS4_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture Product Amount one byte over its documented maximum length (12) → declined |
| [TC-025425](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L347) | BR31_TS13_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Required field Terminal Identifier omitted → declined |
| [TC-025426](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L348) | BR31_TS12_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-025427](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L349) | BR31_TS78_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-025428](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L350) | BR31_TS77_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture Unit Price value not in its documented valid values → declined |
| [TC-025430](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352) | BR31_TS5_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p5"></a>

### 5. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 16 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 2](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-025194** (BR31_TS5_TC13) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 135](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L135)) |
| **Test data** | **step 1: [TD-TC-025194.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025194.step1.purchase.json)** · **step 2: [TD-TC-025194.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025194.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-025194.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025194.step1.purchase.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-025194.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-025193 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-025193.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a COMDATA Fleet Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 15 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-025195](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L136) | BR31_TS5_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-025196](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L137) | BR31_TS5_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025203](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L143) | BR31_TS5_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025204](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L144) | BR31_TS5_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-025324](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L253) | BR31_TS11_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-025325](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L254) | BR31_TS11_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025326](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L255) | BR31_TS11_TC5 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-025327](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L256) | BR31_TS11_TC6 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-025334](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L263) | BR31_TS11_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025338](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L267) | BR31_TS11_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-025339](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L268) | BR31_TS11_TC18 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-025376](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L300) | BR31_TS17_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification (card issuer declines) → declined |
| [TC-025421](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343) | BR31_TS17_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined |
| [TC-025423](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L345) | BR31_TS11_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-025430](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352) | BR31_TS5_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p6"></a>

### 6. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 2](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-025419** (BR31_TS13_TC2) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Approval Number one byte over its documented maximum length (6) → declined ([test case line 341](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341)) |
| **Test data** | **step 1: [TD-TC-025419.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json)** |
| **Where is the issue** | step 1, [TD-TC-025419.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025419.json#L58) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-025419.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type 'A' = Account Verification; Card Type '001' = see Appendix E.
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
| [TC-025425](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L347) | BR31_TS13_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Required field Terminal Identifier omitted → declined |

</details>

<a id="p7"></a>

### 7. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 4](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d4)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-025418** (BR31_TS1_TC1) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined ([test case line 340](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L340)) |
| **Test data** | step 1: [TD-TC-025418.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025418.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 340](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L340)) → `test_objective` |
| **Actual** | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

**Note:** the AI review checked this same validator finding on TC-025077 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C4: Opened TD-TC-025077.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of COMDATA Fleet Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject that the transaction is unsupported. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-025430](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352) | BR31_TS5_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

<a id="p8"></a>

### 8. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 251 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 6](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-025039** (BR31_TS1_TC3) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-025039.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025039.json)** |
| **Where is the issue** | step 1, [TD-TC-025039.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025039.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-025039.json`):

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

**Note:** the AI review checked this same validator finding on TC-025038 and rejected it (high confidence): Worklist main C5: Opened TD-TC-025038.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a COMDATA Fleet Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 250 test cases with the same defect (ids only - click to open)</summary>

TC-025040 (BR31_TS1_TC4), TC-025041 (BR31_TS1_TC5), TC-025042 (BR31_TS1_TC6), TC-025043 (BR31_TS1_TC7), TC-025044 (BR31_TS1_TC8), TC-025046 (BR31_TS1_TC9), TC-025047 (BR31_TS1_TC10), TC-025048 (BR31_TS1_TC11), TC-025049 (BR31_TS1_TC12), TC-025055 (BR31_TS1_TC17), TC-025057 (BR31_TS1_TC18), TC-025058 (BR31_TS1_TC19), TC-025059 (BR31_TS1_TC20), TC-025061 (BR31_TS1_TC21), TC-025062 (BR31_TS1_TC22), TC-025065 (BR31_TS1_TC25), TC-025066 (BR31_TS1_TC26), TC-025067 (BR31_TS1_TC27), TC-025068 (BR31_TS1_TC28), TC-025069 (BR31_TS1_TC29), TC-025070 (BR31_TS1_TC30), TC-025071 (BR31_TS1_TC31), TC-025073 (BR31_TS1_TC32), TC-025074 (BR31_TS1_TC33), TC-025075 (BR31_TS1_TC34), TC-025079 (BR31_TS2_TC1), TC-025080 (BR31_TS2_TC2), TC-025081 (BR31_TS2_TC3), TC-025082 (BR31_TS2_TC4), TC-025083 (BR31_TS2_TC5), TC-025084 (BR31_TS2_TC6), TC-025086 (BR31_TS2_TC7), TC-025087 (BR31_TS2_TC8), TC-025088 (BR31_TS2_TC9), TC-025089 (BR31_TS2_TC10), TC-025095 (BR31_TS2_TC15), TC-025097 (BR31_TS2_TC16), TC-025098 (BR31_TS2_TC17), TC-025099 (BR31_TS2_TC18), TC-025101 (BR31_TS2_TC19), TC-025102 (BR31_TS2_TC20), TC-025105 (BR31_TS2_TC23), TC-025106 (BR31_TS2_TC24), TC-025107 (BR31_TS2_TC25), TC-025108 (BR31_TS2_TC26), TC-025109 (BR31_TS2_TC27), TC-025110 (BR31_TS2_TC28), TC-025111 (BR31_TS2_TC29), TC-025113 (BR31_TS3_TC1), TC-025114 (BR31_TS3_TC2), TC-025115 (BR31_TS3_TC3), TC-025116 (BR31_TS3_TC4), TC-025117 (BR31_TS3_TC5), TC-025118 (BR31_TS3_TC6), TC-025120 (BR31_TS3_TC7), TC-025121 (BR31_TS3_TC8), TC-025122 (BR31_TS3_TC9), TC-025123 (BR31_TS3_TC10), TC-025129 (BR31_TS3_TC15), TC-025131 (BR31_TS3_TC16), TC-025132 (BR31_TS3_TC17), TC-025133 (BR31_TS3_TC18), TC-025135 (BR31_TS3_TC19), TC-025136 (BR31_TS3_TC20), TC-025139 (BR31_TS3_TC23), TC-025140 (BR31_TS3_TC24), TC-025141 (BR31_TS3_TC25), TC-025142 (BR31_TS3_TC26), TC-025143 (BR31_TS3_TC27), TC-025144 (BR31_TS3_TC28), TC-025145 (BR31_TS3_TC29), TC-025147 (BR31_TS4_TC2), TC-025148 (BR31_TS4_TC3), TC-025149 (BR31_TS4_TC4), TC-025150 (BR31_TS4_TC5), TC-025151 (BR31_TS4_TC6), TC-025152 (BR31_TS4_TC7), TC-025154 (BR31_TS4_TC8), TC-025155 (BR31_TS4_TC9), TC-025156 (BR31_TS4_TC10), TC-025157 (BR31_TS4_TC11), TC-025163 (BR31_TS4_TC16), TC-025165 (BR31_TS4_TC17), TC-025166 (BR31_TS4_TC18), TC-025167 (BR31_TS4_TC19), TC-025169 (BR31_TS4_TC20), TC-025170 (BR31_TS4_TC21), TC-025173 (BR31_TS4_TC24), TC-025174 (BR31_TS4_TC25), TC-025175 (BR31_TS4_TC26), TC-025176 (BR31_TS4_TC27), TC-025177 (BR31_TS4_TC28), TC-025178 (BR31_TS4_TC29), TC-025179 (BR31_TS4_TC30), TC-025181 (BR31_TS5_TC2), TC-025182 (BR31_TS5_TC3), TC-025183 (BR31_TS5_TC4), TC-025184 (BR31_TS5_TC5), TC-025185 (BR31_TS5_TC6), TC-025186 (BR31_TS5_TC7), TC-025188 (BR31_TS5_TC8), TC-025189 (BR31_TS5_TC9), TC-025190 (BR31_TS5_TC10), TC-025191 (BR31_TS5_TC11), TC-025197 (BR31_TS5_TC16), TC-025198 (BR31_TS5_TC17), TC-025199 (BR31_TS5_TC18), TC-025201 (BR31_TS5_TC19), TC-025202 (BR31_TS5_TC20), TC-025205 (BR31_TS5_TC23), TC-025206 (BR31_TS5_TC24), TC-025207 (BR31_TS5_TC25), TC-025208 (BR31_TS5_TC26), TC-025209 (BR31_TS5_TC27), TC-025210 (BR31_TS5_TC28), TC-025211 (BR31_TS5_TC29), TC-025214 (BR31_TS5_TC30), TC-025215 (BR31_TS6_TC1), TC-025216 (BR31_TS6_TC2), TC-025217 (BR31_TS6_TC3), TC-025218 (BR31_TS6_TC4), TC-025219 (BR31_TS6_TC5), TC-025220 (BR31_TS6_TC6), TC-025222 (BR31_TS6_TC7), TC-025223 (BR31_TS6_TC8), TC-025224 (BR31_TS6_TC9), TC-025225 (BR31_TS6_TC10), TC-025231 (BR31_TS6_TC15), TC-025233 (BR31_TS6_TC16), TC-025234 (BR31_TS6_TC17), TC-025235 (BR31_TS6_TC18), TC-025237 (BR31_TS6_TC19), TC-025238 (BR31_TS6_TC20), TC-025241 (BR31_TS6_TC23), TC-025242 (BR31_TS6_TC24), TC-025243 (BR31_TS6_TC25), TC-025244 (BR31_TS6_TC26), TC-025245 (BR31_TS6_TC27), TC-025246 (BR31_TS6_TC28), TC-025247 (BR31_TS6_TC29), TC-025249 (BR31_TS7_TC1), TC-025250 (BR31_TS7_TC2), TC-025251 (BR31_TS7_TC3), TC-025256 (BR31_TS7_TC8), TC-025257 (BR31_TS7_TC9), TC-025258 (BR31_TS7_TC10), TC-025259 (BR31_TS7_TC11), TC-025260 (BR31_TS7_TC12), TC-025261 (BR31_TS7_TC13), TC-025263 (BR31_TS7_TC15), TC-025264 (BR31_TS7_TC16), TC-025265 (BR31_TS7_TC17), TC-025269 (BR31_TS8_TC2), TC-025274 (BR31_TS8_TC7), TC-025275 (BR31_TS8_TC8), TC-025276 (BR31_TS8_TC9), TC-025277 (BR31_TS8_TC10), TC-025278 (BR31_TS8_TC11), TC-025279 (BR31_TS8_TC12), TC-025281 (BR31_TS8_TC14), TC-025282 (BR31_TS8_TC15), TC-025283 (BR31_TS8_TC16), TC-025287 (BR31_TS9_TC1), TC-025292 (BR31_TS9_TC6), TC-025293 (BR31_TS9_TC7), TC-025294 (BR31_TS9_TC8), TC-025295 (BR31_TS9_TC9), TC-025296 (BR31_TS9_TC10), TC-025297 (BR31_TS9_TC11), TC-025299 (BR31_TS9_TC13), TC-025300 (BR31_TS9_TC14), TC-025301 (BR31_TS9_TC15), TC-025305 (BR31_TS10_TC1), TC-025310 (BR31_TS10_TC6), TC-025311 (BR31_TS10_TC7), TC-025312 (BR31_TS10_TC8), TC-025313 (BR31_TS10_TC9), TC-025314 (BR31_TS10_TC10), TC-025315 (BR31_TS10_TC11), TC-025317 (BR31_TS10_TC13), TC-025318 (BR31_TS10_TC14), TC-025319 (BR31_TS10_TC15), TC-025323 (BR31_TS11_TC2), TC-025328 (BR31_TS11_TC7), TC-025329 (BR31_TS11_TC8), TC-025330 (BR31_TS11_TC9), TC-025331 (BR31_TS11_TC10), TC-025332 (BR31_TS11_TC11), TC-025333 (BR31_TS11_TC12), TC-025335 (BR31_TS11_TC14), TC-025336 (BR31_TS11_TC15), TC-025337 (BR31_TS11_TC16), TC-025340 (BR31_TS12_TC3), TC-025345 (BR31_TS12_TC8), TC-025346 (BR31_TS12_TC9), TC-025347 (BR31_TS12_TC10), TC-025348 (BR31_TS12_TC11), TC-025349 (BR31_TS12_TC12), TC-025350 (BR31_TS12_TC13), TC-025352 (BR31_TS12_TC15), TC-025353 (BR31_TS12_TC16), TC-025354 (BR31_TS12_TC17), TC-025358 (BR31_TS13_TC3), TC-025359 (BR31_TS13_TC4), TC-025362 (BR31_TS14_TC2), TC-025363 (BR31_TS14_TC3), TC-025366 (BR31_TS15_TC1), TC-025367 (BR31_TS15_TC2), TC-025370 (BR31_TS16_TC1), TC-025371 (BR31_TS16_TC2), TC-025374 (BR31_TS17_TC2), TC-025375 (BR31_TS17_TC3), TC-025377 (BR31_TS18_TC1), TC-025378 (BR31_TS18_TC2), TC-025381 (BR31_TS24_TC1), TC-025382 (BR31_TS25_TC1), TC-025383 (BR31_TS26_TC1), TC-025384 (BR31_TS27_TC1), TC-025385 (BR31_TS28_TC1), TC-025386 (BR31_TS74_TC1), TC-025390 (BR31_TS75_TC1), TC-025393 (BR31_TS76_TC2), TC-025396 (BR31_TS77_TC2), TC-025399 (BR31_TS78_TC2), TC-025402 (BR31_TS79_TC1), TC-025403 (BR31_TS79_TC2), TC-025405 (BR31_TS80_TC1), TC-025406 (BR31_TS80_TC2), TC-025408 (BR31_TS81_TC1), TC-025409 (BR31_TS81_TC2), TC-025411 (BR31_TS82_TC1), TC-025412 (BR31_TS82_TC2), TC-025414 (BR31_TS83_TC1), TC-025415 (BR31_TS83_TC2), TC-025431 (BR31_TS19_TC1), TC-025432 (BR31_TS19_TC2), TC-025433 (BR31_TS19_TC3), TC-025434 (BR31_TS19_TC4), TC-025435 (BR31_TS20_TC1), TC-025436 (BR31_TS21_TC1), TC-025437 (BR31_TS22_TC1), TC-025438 (BR31_TS23_TC1), TC-025439 (BR31_TS84_TC1), TC-025440 (BR31_TS84_TC2), TC-025441 (BR31_TS84_TC3), TC-025442 (BR31_TS84_TC4), TC-025443 (BR31_TS85_TC1), TC-025444 (BR31_TS86_TC1), TC-025445 (BR31_TS87_TC1), TC-025446 (BR31_TS88_TC1)

</details>

<a id="p9"></a>

### 9. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 34 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 6](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-025182** (BR31_TS5_TC3) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L125)) |
| **Test data** | **step 1: [TD-TC-025182.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025182.json)** |
| **Where is the issue** | step 1, [TD-TC-025182.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025182.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-025182.json`):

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

**Note:** the AI review checked this same validator finding on TC-025181 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-025181.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a COMDATA Fleet Fleet test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 33 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-025183](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L126) | BR31_TS5_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved |
| [TC-025184](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L127) | BR31_TS5_TC5 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-025185](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L128) | BR31_TS5_TC6 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-025186](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L129) | BR31_TS5_TC7 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-025188](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L130) | BR31_TS5_TC8 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-025189](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L131) | BR31_TS5_TC9 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-025190](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L132) | BR31_TS5_TC10 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-025191](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L133) | BR31_TS5_TC11 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-025197](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L138) | BR31_TS5_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-025198](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L139) | BR31_TS5_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-025199](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L140) | BR31_TS5_TC18 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Fleet Data Segment sent → approved |
| [TC-025201](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L141) | BR31_TS5_TC19 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-025202](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L142) | BR31_TS5_TC20 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-025205](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L145) | BR31_TS5_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-025206](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L146) | BR31_TS5_TC24 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-025207](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L147) | BR31_TS5_TC25 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-025208](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L148) | BR31_TS5_TC26 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-025209](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L149) | BR31_TS5_TC27 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025210](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L150) | BR31_TS5_TC28 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-025211](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L151) | BR31_TS5_TC29 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-025214](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L152) | BR31_TS5_TC30 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-025323](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L252) | BR31_TS11_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-025328](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L257) | BR31_TS11_TC7 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-025329](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L258) | BR31_TS11_TC8 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-025330](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L259) | BR31_TS11_TC9 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025331](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L260) | BR31_TS11_TC10 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025332](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L261) | BR31_TS11_TC11 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-025333](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L262) | BR31_TS11_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-025335](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L264) | BR31_TS11_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-025336](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L265) | BR31_TS11_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025337](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L266) | BR31_TS11_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025374](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L298) | BR31_TS17_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification → approved |
| [TC-025375](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L299) | BR31_TS17_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification, then Totals Request (totals include it) → approved |

</details>

<a id="p10"></a>

### 10. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 23 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 6](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-025109** (BR31_TS2_TC27) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 63](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L63)) |
| **Test data** | step 1: [TD-TC-025109.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025109.step1.purchase.json) · **step 2: [TD-TC-025109.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025109.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-025109.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025109.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `FL  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'FL  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-025109.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-025069 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-025069.step1.purchase.json, TD-TC-025069.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 22 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-025143](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L92) | BR31_TS3_TC27 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025177](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L121) | BR31_TS4_TC28 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025209](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L149) | BR31_TS5_TC27 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025245](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L179) | BR31_TS6_TC27 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025264](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L197) | BR31_TS7_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025265](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L198) | BR31_TS7_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025282](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L214) | BR31_TS8_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025283](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L215) | BR31_TS8_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025300](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L231) | BR31_TS9_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025301](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L232) | BR31_TS9_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025318](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L248) | BR31_TS10_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025319](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L249) | BR31_TS10_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025336](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L265) | BR31_TS11_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025337](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L266) | BR31_TS11_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025353](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L282) | BR31_TS12_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-025354](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L283) | BR31_TS12_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-025359](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L287) | BR31_TS13_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals include it) → approved |
| [TC-025363](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L290) | BR31_TS14_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals include it) → approved |
| [TC-025367](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L293) | BR31_TS15_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals include it) → approved |
| [TC-025371](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L296) | BR31_TS16_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Account Verification, then Totals Request (totals include it) → approved |
| [TC-025375](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L299) | BR31_TS17_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification, then Totals Request (totals include it) → approved |
| [TC-025378](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L302) | BR31_TS18_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 93 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 11](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-025061** (BR31_TS1_TC21) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 20](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L20)) |
| **Test data** | step 1: [TD-TC-025061.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025061.step1.purchase.json) · step 2: [TD-TC-025061.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025061.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 20](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L20)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-025038 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-025038.step1.purchase.json, TD-TC-025038.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 92 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-025062](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L21) | BR31_TS1_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-025063](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L22) | BR31_TS1_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025065](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L24) | BR31_TS1_TC25 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-025066](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L25) | BR31_TS1_TC26 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-025067](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L26) | BR31_TS1_TC27 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-025068](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L27) | BR31_TS1_TC28 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-025075](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L33) | BR31_TS1_TC34 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved |
| [TC-025101](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L55) | BR31_TS2_TC19 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-025102](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L56) | BR31_TS2_TC20 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-025103](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L57) | BR31_TS2_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025105](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L59) | BR31_TS2_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-025106](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L60) | BR31_TS2_TC24 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-025107](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L61) | BR31_TS2_TC25 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-025108](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L62) | BR31_TS2_TC26 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-025135](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L84) | BR31_TS3_TC19 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-025136](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L85) | BR31_TS3_TC20 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-025137](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L86) | BR31_TS3_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025139](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L88) | BR31_TS3_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-025140](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L89) | BR31_TS3_TC24 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-025141](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L90) | BR31_TS3_TC25 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-025142](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L91) | BR31_TS3_TC26 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-025169](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L113) | BR31_TS4_TC20 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-025170](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L114) | BR31_TS4_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-025171](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L115) | BR31_TS4_TC22 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025173](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L117) | BR31_TS4_TC24 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-025174](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L118) | BR31_TS4_TC25 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-025175](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L119) | BR31_TS4_TC26 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-025176](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L120) | BR31_TS4_TC27 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-025201](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L141) | BR31_TS5_TC19 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-025202](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L142) | BR31_TS5_TC20 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-025203](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L143) | BR31_TS5_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025205](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L145) | BR31_TS5_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-025206](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L146) | BR31_TS5_TC24 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-025207](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L147) | BR31_TS5_TC25 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-025208](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L148) | BR31_TS5_TC26 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-025237](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L171) | BR31_TS6_TC19 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-025238](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L172) | BR31_TS6_TC20 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-025239](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L173) | BR31_TS6_TC21 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025241](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L175) | BR31_TS6_TC23 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-025242](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L176) | BR31_TS6_TC24 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-025243](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L177) | BR31_TS6_TC25 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-025244](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L178) | BR31_TS6_TC26 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-025249](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L182) | BR31_TS7_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (Cancellation with Universal Unique Identifier) → approved |
| [TC-025256](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L189) | BR31_TS7_TC8 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved |
| [TC-025258](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L191) | BR31_TS7_TC10 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025259](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L192) | BR31_TS7_TC11 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025262](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L195) | BR31_TS7_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025263](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L196) | BR31_TS7_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-025274](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L206) | BR31_TS8_TC7 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved |
| [TC-025276](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L208) | BR31_TS8_TC9 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025277](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L209) | BR31_TS8_TC10 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025280](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L212) | BR31_TS8_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025281](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L213) | BR31_TS8_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-025292](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L223) | BR31_TS9_TC6 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved |
| [TC-025294](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L225) | BR31_TS9_TC8 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025295](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L226) | BR31_TS9_TC9 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025298](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L229) | BR31_TS9_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025299](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L230) | BR31_TS9_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-025310](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L240) | BR31_TS10_TC6 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-025312](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L242) | BR31_TS10_TC8 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025313](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L243) | BR31_TS10_TC9 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025316](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L246) | BR31_TS10_TC12 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025317](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L247) | BR31_TS10_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-025328](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L257) | BR31_TS11_TC7 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-025330](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L259) | BR31_TS11_TC9 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025331](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L260) | BR31_TS11_TC10 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025334](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L263) | BR31_TS11_TC13 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025335](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L264) | BR31_TS11_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-025345](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L274) | BR31_TS12_TC8 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved |
| [TC-025347](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L276) | BR31_TS12_TC10 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025348](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L277) | BR31_TS12_TC11 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-025351](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L280) | BR31_TS12_TC14 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025352](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L281) | BR31_TS12_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-025358](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L286) | BR31_TS13_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification → approved |
| [TC-025359](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L287) | BR31_TS13_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals include it) → approved |
| [TC-025362](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L289) | BR31_TS14_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved |
| [TC-025363](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L290) | BR31_TS14_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals include it) → approved |
| [TC-025366](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L292) | BR31_TS15_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Account Verification → approved |
| [TC-025367](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L293) | BR31_TS15_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals include it) → approved |
| [TC-025370](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L295) | BR31_TS16_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Account Verification → approved |
| [TC-025371](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L296) | BR31_TS16_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Account Verification, then Totals Request (totals include it) → approved |
| [TC-025374](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L298) | BR31_TS17_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification → approved |
| [TC-025375](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L299) | BR31_TS17_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification, then Totals Request (totals include it) → approved |
| [TC-025377](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L301) | BR31_TS18_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved |
| [TC-025378](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L302) | BR31_TS18_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals include it) → approved |
| [TC-025388](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L310) | BR31_TS74_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025391](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L313) | BR31_TS75_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025394](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L316) | BR31_TS76_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025397](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L319) | BR31_TS77_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025400](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L322) | BR31_TS78_TC3 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-025434](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L356) | BR31_TS19_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Hospitality POS Magnetic Stripe Merchandise Return (support to confirm) → approved |
| [TC-025442](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L364) | BR31_TS84_TC4 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE MCC 5542 POS Magnetic Stripe Merchandise Return (support to confirm) → approved |

</details>

<a id="p12"></a>

### 12. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 32 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md - Defect 13](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#d13)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-025039** (BR31_TS1_TC3) - BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-025039.json](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_data/TD-TC-025039.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 31 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-025046](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L8) | BR31_TS1_TC9 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-025055](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L16) | BR31_TS1_TC17 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-025079](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L37) | BR31_TS2_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-025086](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L43) | BR31_TS2_TC7 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-025095](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L51) | BR31_TS2_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-025113](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L66) | BR31_TS3_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-025120](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L72) | BR31_TS3_TC7 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-025129](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L80) | BR31_TS3_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-025147](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L95) | BR31_TS4_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-025154](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L101) | BR31_TS4_TC8 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-025163](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L109) | BR31_TS4_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-025181](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L124) | BR31_TS5_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-025188](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L130) | BR31_TS5_TC8 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-025197](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L138) | BR31_TS5_TC16 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-025215](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L153) | BR31_TS6_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-025222](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L159) | BR31_TS6_TC7 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-025231](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L167) | BR31_TS6_TC15 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-025417](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L339) | BR31_TS12_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Product Code contains a character outside its character type (N) → declined |
| [TC-025418](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L340) | BR31_TS1_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |
| [TC-025419](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L341) | BR31_TS13_TC2 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Approval Number one byte over its documented maximum length (6) → declined |
| [TC-025420](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L342) | BR31_TS14_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Account Verification Driver/Identification Number one byte over its documented maximum length (10) → declined |
| [TC-025421](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L343) | BR31_TS17_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined |
| [TC-025422](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L344) | BR31_TS8_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Sequence Number one byte over its documented maximum length (6) → declined |
| [TC-025423](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L345) | BR31_TS11_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-025424](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L346) | BR31_TS4_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture Product Amount one byte over its documented maximum length (12) → declined |
| [TC-025425](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L347) | BR31_TS13_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Required field Terminal Identifier omitted → declined |
| [TC-025426](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L348) | BR31_TS12_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Terminal Identifier one byte over its documented maximum length (22) → declined |
| [TC-025427](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L349) | BR31_TS78_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |
| [TC-025428](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L350) | BR31_TS77_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Chip Fallback Purchase/Capture Unit Price value not in its documented valid values → declined |
| [TC-025429](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L351) | BR31_TS76_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Manual / Keyed Purchase/Capture Prompt Code one byte over its documented maximum length (4) → declined |
| [TC-025430](../../../../../../../Downloads/65_BR_dump_27_11/comdata_fleet_fleet/test_cases/test_cases.jsonl#L352) | BR31_TS5_TC1 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `comdata_fleet_fleet:main:20261130-172403-1545dd` (validated 2026-11-30T17:24, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (81 test cases), 3 kinds of value awaited from the client or at run time (367 test cases), 6 findings the AI review checked and rejected (6 test cases), 307 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md](COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key comdata_fleet_fleet:main:20261130-172403-1545dd`
