# ConnectPay Debit run 65BR-27-11 - defects explained simply

This is the easy-read version of [ConnectPay_Debit_Defect_Demo_Sheet.md](ConnectPay_Debit_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `connectpay_debit`, main part, 253 test cases · run key `connectpay_debit:main:20261130-172855-935ac2` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**7 defects** in 251 test cases of the 253 test cases of this part · priority High 5 · Medium 1 · Low 1

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Totals Request does not match the transactions of the flow](#p1) | High | TC-031348 | 12 | confirmed |
| 2 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p2) | High | TC-031248 | 73 | not reviewed - the same finding was rejected on TC-031247 |
| 3 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p3) | High | TC-031552 | 1 | not reviewed |
| 4 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p4) | High | TC-031246 | 178 | not reviewed - the same finding was rejected on TC-031245 |
| 5 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p5) | High | TC-031279 | 23 | not reviewed - the same finding was rejected on TC-031261 |
| 6 | [Expected Response Code not stated for a step, or several codes accepted](#p6) | Medium | TC-031253 | 95 | not reviewed - the same finding was sent to BUYPASS / SME on TC-031245 |
| 7 | [ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#p7) | Low | TC-031320 | 17 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 12 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [ConnectPay_Debit_Defect_Demo_Sheet.md - Defect 2](ConnectPay_Debit_Defect_Demo_Sheet.md#d2)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-031348** (BR48_TS5_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 91](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L91)) |
| **Test data** | step 1: [TD-TC-031348.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031348.step1.auth-only.json) · step 2: [TD-TC-031348.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031348.step2.completion.json) · **step 3: [TD-TC-031348.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031348.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-031348.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031348.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-031348.step3.totals.json`):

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
| [TC-031349](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L92) | BR48_TS5_TC27 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-031387](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L123) | BR48_TS6_TC24 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031388](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L124) | BR48_TS6_TC25 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-031422](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L151) | BR48_TS7_TC24 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031423](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L152) | BR48_TS7_TC25 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-031457](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L179) | BR48_TS8_TC24 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031458](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L180) | BR48_TS8_TC25 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-031470](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L190) | BR48_TS9_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031479](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L197) | BR48_TS10_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031488](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L204) | BR48_TS11_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031497](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L211) | BR48_TS12_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p2"></a>

### 2. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 73 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [ConnectPay_Debit_Defect_Demo_Sheet.md - Defect 1](ConnectPay_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-031248** (BR48_TS1_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 4](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L4)) |
| **Test data** | **step 1: [TD-TC-031248.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031248.step1.purchase.json)** · **step 2: [TD-TC-031248.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031248.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-031248.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031248.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0011` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| **What is the issue** | '0011' has Card Type '011', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-031248.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-031247 and rejected it (high confidence): Worklist main C1: Opened TD-TC-031247.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a ConnectPay Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 72 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-031249](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L5) | BR48_TS1_TC5 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-031250](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L6) | BR48_TS1_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031251](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L7) | BR48_TS1_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031255](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L11) | BR48_TS1_TC11 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031256](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L12) | BR48_TS1_TC12 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031265](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L19) | BR48_TS2_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031266](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L20) | BR48_TS2_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031267](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L21) | BR48_TS2_TC4 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-031268](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L22) | BR48_TS2_TC5 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031269](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L23) | BR48_TS2_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031273](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L27) | BR48_TS2_TC10 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031274](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L28) | BR48_TS2_TC11 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031283](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L35) | BR48_TS3_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031284](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L36) | BR48_TS3_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031285](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L37) | BR48_TS3_TC4 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-031286](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L38) | BR48_TS3_TC5 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031287](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L39) | BR48_TS3_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031291](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L43) | BR48_TS3_TC10 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031292](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L44) | BR48_TS3_TC11 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031301](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L51) | BR48_TS4_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031302](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L52) | BR48_TS4_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031303](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L53) | BR48_TS4_TC4 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-031304](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L54) | BR48_TS4_TC5 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031305](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L55) | BR48_TS4_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031309](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L59) | BR48_TS4_TC10 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031310](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L60) | BR48_TS4_TC11 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031334](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L78) | BR48_TS5_TC13 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-031335](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L79) | BR48_TS5_TC14 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031336](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L80) | BR48_TS5_TC15 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-031337](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L81) | BR48_TS5_TC16 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031346](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L89) | BR48_TS5_TC24 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031350](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L93) | BR48_TS5_TC28 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-031357](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L98) | BR48_TS5_TC33 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-031373](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L110) | BR48_TS6_TC11 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-031374](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L111) | BR48_TS6_TC12 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031375](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L112) | BR48_TS6_TC13 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-031376](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L113) | BR48_TS6_TC14 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031385](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L121) | BR48_TS6_TC22 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031389](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L125) | BR48_TS6_TC26 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-031408](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L138) | BR48_TS7_TC11 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-031409](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L139) | BR48_TS7_TC12 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031410](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L140) | BR48_TS7_TC13 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-031411](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L141) | BR48_TS7_TC14 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031420](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L149) | BR48_TS7_TC22 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031424](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L153) | BR48_TS7_TC26 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-031443](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L166) | BR48_TS8_TC11 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-031444](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L167) | BR48_TS8_TC12 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031445](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L168) | BR48_TS8_TC13 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-031446](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L169) | BR48_TS8_TC14 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031455](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L177) | BR48_TS8_TC22 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031459](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L181) | BR48_TS8_TC26 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-031466](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L186) | BR48_TS9_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-031467](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L187) | BR48_TS9_TC4 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031469](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L189) | BR48_TS9_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031475](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L193) | BR48_TS10_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-031476](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L194) | BR48_TS10_TC4 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031478](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L196) | BR48_TS10_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031484](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L200) | BR48_TS11_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-031485](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L201) | BR48_TS11_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031487](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L203) | BR48_TS11_TC5 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031493](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L207) | BR48_TS12_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-031494](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L208) | BR48_TS12_TC4 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031496](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L210) | BR48_TS12_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031526](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L230) | BR48_TS73_TC2 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031528](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L232) | BR48_TS74_TC2 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031530](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L234) | BR48_TS75_TC2 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031532](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L236) | BR48_TS76_TC2 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031551](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L249) | BR48_TS10_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Required field Partial Approval Indicator omitted → declined |
| [TC-031552](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L250) | BR48_TS13_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined |
| [TC-031553](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L251) | BR48_TS12_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Terminal Identifier omitted → declined |
| [TC-031555](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L252) | BR48_TS79_TC1 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Chip Fallback Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-031557](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L253) | BR48_TS84_TC1 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |

</details>

<a id="p3"></a>

### 3. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [ConnectPay_Debit_Defect_Demo_Sheet.md - Defect 1](ConnectPay_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-031552** (BR48_TS13_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined ([test case line 250](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L250)) |
| **Test data** | **step 1: [TD-TC-031552.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031552.json)** |
| **Where is the issue** | step 1, [TD-TC-031552.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031552.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-031552.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '011' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)

Only this test case has this defect.

<a id="p4"></a>

### 4. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 178 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [ConnectPay_Debit_Defect_Demo_Sheet.md - Defect 5](ConnectPay_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-031246** (BR48_TS1_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-031246.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031246.json)** |
| **Where is the issue** | step 1, [TD-TC-031246.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031246.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0011` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| **What is the issue** | '0011' has Card Type '011', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-031246.json`):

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

**Note:** the AI review checked this same validator finding on TC-031245 and rejected it (high confidence): Worklist main C4: Opened TD-TC-031245.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a ConnectPay Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 177 test cases with the same defect (ids only - click to open)</summary>

TC-031252 (BR48_TS1_TC8), TC-031253 (BR48_TS1_TC9), TC-031254 (BR48_TS1_TC10), TC-031257 (BR48_TS1_TC13), TC-031258 (BR48_TS1_TC14), TC-031259 (BR48_TS1_TC15), TC-031260 (BR48_TS1_TC16), TC-031261 (BR48_TS1_TC17), TC-031264 (BR48_TS2_TC1), TC-031270 (BR48_TS2_TC7), TC-031271 (BR48_TS2_TC8), TC-031272 (BR48_TS2_TC9), TC-031275 (BR48_TS2_TC12), TC-031276 (BR48_TS2_TC13), TC-031277 (BR48_TS2_TC14), TC-031278 (BR48_TS2_TC15), TC-031279 (BR48_TS2_TC16), TC-031282 (BR48_TS3_TC1), TC-031288 (BR48_TS3_TC7), TC-031289 (BR48_TS3_TC8), TC-031290 (BR48_TS3_TC9), TC-031293 (BR48_TS3_TC12), TC-031294 (BR48_TS3_TC13), TC-031295 (BR48_TS3_TC14), TC-031296 (BR48_TS3_TC15), TC-031297 (BR48_TS3_TC16), TC-031300 (BR48_TS4_TC1), TC-031306 (BR48_TS4_TC7), TC-031307 (BR48_TS4_TC8), TC-031308 (BR48_TS4_TC9), TC-031311 (BR48_TS4_TC12), TC-031312 (BR48_TS4_TC13), TC-031313 (BR48_TS4_TC14), TC-031314 (BR48_TS4_TC15), TC-031315 (BR48_TS4_TC16), TC-031318 (BR48_TS5_TC1), TC-031319 (BR48_TS5_TC2), TC-031320 (BR48_TS5_TC3), TC-031322 (BR48_TS5_TC4), TC-031323 (BR48_TS5_TC5), TC-031324 (BR48_TS5_TC6), TC-031325 (BR48_TS5_TC7), TC-031326 (BR48_TS5_TC8), TC-031328 (BR48_TS5_TC9), TC-031329 (BR48_TS5_TC10), TC-031330 (BR48_TS5_TC11), TC-031331 (BR48_TS5_TC12), TC-031338 (BR48_TS5_TC17), TC-031340 (BR48_TS5_TC18), TC-031341 (BR48_TS5_TC19), TC-031342 (BR48_TS5_TC20), TC-031343 (BR48_TS5_TC21), TC-031344 (BR48_TS5_TC22), TC-031345 (BR48_TS5_TC23), TC-031347 (BR48_TS5_TC25), TC-031348 (BR48_TS5_TC26), TC-031349 (BR48_TS5_TC27), TC-031351 (BR48_TS5_TC29), TC-031352 (BR48_TS5_TC30), TC-031355 (BR48_TS5_TC31), TC-031356 (BR48_TS5_TC32), TC-031358 (BR48_TS5_TC34), TC-031359 (BR48_TS6_TC1), TC-031361 (BR48_TS6_TC2), TC-031362 (BR48_TS6_TC3), TC-031363 (BR48_TS6_TC4), TC-031364 (BR48_TS6_TC5), TC-031365 (BR48_TS6_TC6), TC-031367 (BR48_TS6_TC7), TC-031368 (BR48_TS6_TC8), TC-031369 (BR48_TS6_TC9), TC-031370 (BR48_TS6_TC10), TC-031377 (BR48_TS6_TC15), TC-031379 (BR48_TS6_TC16), TC-031380 (BR48_TS6_TC17), TC-031381 (BR48_TS6_TC18), TC-031382 (BR48_TS6_TC19), TC-031383 (BR48_TS6_TC20), TC-031384 (BR48_TS6_TC21), TC-031386 (BR48_TS6_TC23), TC-031387 (BR48_TS6_TC24), TC-031388 (BR48_TS6_TC25), TC-031390 (BR48_TS6_TC27), TC-031391 (BR48_TS6_TC28), TC-031394 (BR48_TS7_TC1), TC-031396 (BR48_TS7_TC2), TC-031397 (BR48_TS7_TC3), TC-031398 (BR48_TS7_TC4), TC-031399 (BR48_TS7_TC5), TC-031400 (BR48_TS7_TC6), TC-031402 (BR48_TS7_TC7), TC-031403 (BR48_TS7_TC8), TC-031404 (BR48_TS7_TC9), TC-031405 (BR48_TS7_TC10), TC-031412 (BR48_TS7_TC15), TC-031414 (BR48_TS7_TC16), TC-031415 (BR48_TS7_TC17), TC-031416 (BR48_TS7_TC18), TC-031417 (BR48_TS7_TC19), TC-031418 (BR48_TS7_TC20), TC-031419 (BR48_TS7_TC21), TC-031421 (BR48_TS7_TC23), TC-031422 (BR48_TS7_TC24), TC-031423 (BR48_TS7_TC25), TC-031425 (BR48_TS7_TC27), TC-031426 (BR48_TS7_TC28), TC-031429 (BR48_TS8_TC1), TC-031431 (BR48_TS8_TC2), TC-031432 (BR48_TS8_TC3), TC-031433 (BR48_TS8_TC4), TC-031434 (BR48_TS8_TC5), TC-031435 (BR48_TS8_TC6), TC-031437 (BR48_TS8_TC7), TC-031438 (BR48_TS8_TC8), TC-031439 (BR48_TS8_TC9), TC-031440 (BR48_TS8_TC10), TC-031447 (BR48_TS8_TC15), TC-031449 (BR48_TS8_TC16), TC-031450 (BR48_TS8_TC17), TC-031451 (BR48_TS8_TC18), TC-031452 (BR48_TS8_TC19), TC-031453 (BR48_TS8_TC20), TC-031454 (BR48_TS8_TC21), TC-031456 (BR48_TS8_TC23), TC-031457 (BR48_TS8_TC24), TC-031458 (BR48_TS8_TC25), TC-031460 (BR48_TS8_TC27), TC-031461 (BR48_TS8_TC28), TC-031464 (BR48_TS9_TC1), TC-031465 (BR48_TS9_TC2), TC-031468 (BR48_TS9_TC5), TC-031470 (BR48_TS9_TC7), TC-031471 (BR48_TS9_TC8), TC-031474 (BR48_TS10_TC2), TC-031477 (BR48_TS10_TC5), TC-031479 (BR48_TS10_TC7), TC-031480 (BR48_TS10_TC8), TC-031483 (BR48_TS11_TC1), TC-031486 (BR48_TS11_TC4), TC-031488 (BR48_TS11_TC6), TC-031489 (BR48_TS11_TC7), TC-031492 (BR48_TS12_TC2), TC-031495 (BR48_TS12_TC5), TC-031497 (BR48_TS12_TC7), TC-031498 (BR48_TS12_TC8), TC-031501 (BR48_TS13_TC2), TC-031502 (BR48_TS13_TC3), TC-031505 (BR48_TS14_TC1), TC-031506 (BR48_TS14_TC2), TC-031509 (BR48_TS15_TC1), TC-031510 (BR48_TS15_TC2), TC-031513 (BR48_TS16_TC1), TC-031514 (BR48_TS16_TC2), TC-031517 (BR48_TS17_TC1), TC-031518 (BR48_TS18_TC1), TC-031519 (BR48_TS19_TC1), TC-031520 (BR48_TS20_TC1), TC-031521 (BR48_TS21_TC1), TC-031522 (BR48_TS22_TC1), TC-031523 (BR48_TS23_TC1), TC-031524 (BR48_TS24_TC1), TC-031525 (BR48_TS73_TC1), TC-031527 (BR48_TS74_TC1), TC-031529 (BR48_TS75_TC1), TC-031531 (BR48_TS76_TC1), TC-031533 (BR48_TS77_TC1), TC-031535 (BR48_TS78_TC1), TC-031537 (BR48_TS79_TC2), TC-031539 (BR48_TS80_TC1), TC-031541 (BR48_TS81_TC1), TC-031542 (BR48_TS82_TC1), TC-031543 (BR48_TS83_TC1), TC-031544 (BR48_TS84_TC2), TC-031545 (BR48_TS85_TC1), TC-031546 (BR48_TS86_TC1), TC-031547 (BR48_TS87_TC1), TC-031548 (BR48_TS88_TC1)

</details>

<a id="p5"></a>

### 5. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 23 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [ConnectPay_Debit_Defect_Demo_Sheet.md - Defect 5](ConnectPay_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-031279** (BR48_TS2_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 33](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L33)) |
| **Test data** | step 1: [TD-TC-031279.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031279.step1.purchase.json) · **step 2: [TD-TC-031279.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031279.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-031279.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031279.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `DB  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'DB  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-031279.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-031261 and rejected it (high confidence): Additional review of easy-read card P6 (FIELD_105_13, not in the worklist): opened TD-TC-031261.step1.purchase.json, TD-TC-031261.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 22 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-031297](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L49) | BR48_TS3_TC16 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031315](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L65) | BR48_TS4_TC16 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031348](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L91) | BR48_TS5_TC26 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031349](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L92) | BR48_TS5_TC27 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-031387](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L123) | BR48_TS6_TC24 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031388](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L124) | BR48_TS6_TC25 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-031422](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L151) | BR48_TS7_TC24 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031423](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L152) | BR48_TS7_TC25 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-031457](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L179) | BR48_TS8_TC24 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031458](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L180) | BR48_TS8_TC25 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-031470](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L190) | BR48_TS9_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031471](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L191) | BR48_TS9_TC8 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031479](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L197) | BR48_TS10_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031480](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L198) | BR48_TS10_TC8 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031488](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L204) | BR48_TS11_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031489](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L205) | BR48_TS11_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031497](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L211) | BR48_TS12_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031498](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L212) | BR48_TS12_TC8 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031502](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L214) | BR48_TS13_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-031506](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L216) | BR48_TS14_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-031510](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L218) | BR48_TS15_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-031514](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L220) | BR48_TS16_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |

</details>

<a id="p6"></a>

### 6. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 95 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [ConnectPay_Debit_Defect_Demo_Sheet.md - Defect 10](ConnectPay_Debit_Defect_Demo_Sheet.md#d10)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-031253** (BR48_TS1_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 9](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L9)) |
| **Test data** | step 1: [TD-TC-031253.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031253.step1.purchase.json) · step 2: [TD-TC-031253.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031253.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 9](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L9)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-031245 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-031245.step1.purchase.json, TD-TC-031245.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 94 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-031254](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L10) | BR48_TS1_TC10 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031255](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L11) | BR48_TS1_TC11 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031257](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L13) | BR48_TS1_TC13 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031258](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L14) | BR48_TS1_TC14 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031259](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L15) | BR48_TS1_TC15 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031260](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L16) | BR48_TS1_TC16 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-031271](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L25) | BR48_TS2_TC8 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-031272](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L26) | BR48_TS2_TC9 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031273](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L27) | BR48_TS2_TC10 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031275](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L29) | BR48_TS2_TC12 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031276](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L30) | BR48_TS2_TC13 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031277](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L31) | BR48_TS2_TC14 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031278](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L32) | BR48_TS2_TC15 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-031289](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L41) | BR48_TS3_TC8 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-031290](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L42) | BR48_TS3_TC9 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031291](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L43) | BR48_TS3_TC10 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031293](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L45) | BR48_TS3_TC12 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031294](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L46) | BR48_TS3_TC13 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031295](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L47) | BR48_TS3_TC14 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031296](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L48) | BR48_TS3_TC15 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-031307](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L57) | BR48_TS4_TC8 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-031308](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L58) | BR48_TS4_TC9 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031309](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L59) | BR48_TS4_TC10 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031311](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L61) | BR48_TS4_TC12 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031312](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L62) | BR48_TS4_TC13 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031313](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L63) | BR48_TS4_TC14 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031314](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L64) | BR48_TS4_TC15 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-031318](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L66) | BR48_TS5_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (Cancellation with Universal Unique Identifier) → approved |
| [TC-031340](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L83) | BR48_TS5_TC18 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved |
| [TC-031342](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L85) | BR48_TS5_TC20 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-031343](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L86) | BR48_TS5_TC21 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-031346](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L89) | BR48_TS5_TC24 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031347](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L90) | BR48_TS5_TC25 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-031358](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L99) | BR48_TS5_TC34 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-031379](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L115) | BR48_TS6_TC16 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved |
| [TC-031381](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L117) | BR48_TS6_TC18 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-031382](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L118) | BR48_TS6_TC19 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-031385](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L121) | BR48_TS6_TC22 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031386](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L122) | BR48_TS6_TC23 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-031414](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L143) | BR48_TS7_TC16 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-031416](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L145) | BR48_TS7_TC18 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-031417](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L146) | BR48_TS7_TC19 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-031420](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L149) | BR48_TS7_TC22 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031421](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L150) | BR48_TS7_TC23 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-031449](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L171) | BR48_TS8_TC16 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved |
| [TC-031451](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L173) | BR48_TS8_TC18 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-031452](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L174) | BR48_TS8_TC19 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-031455](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L177) | BR48_TS8_TC22 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031456](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L178) | BR48_TS8_TC23 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-031464](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L184) | BR48_TS9_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-031465](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L185) | BR48_TS9_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-031466](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L186) | BR48_TS9_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-031467](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L187) | BR48_TS9_TC4 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031468](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L188) | BR48_TS9_TC5 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-031469](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L189) | BR48_TS9_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031470](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L190) | BR48_TS9_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031471](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L191) | BR48_TS9_TC8 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031474](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L192) | BR48_TS10_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-031475](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L193) | BR48_TS10_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-031476](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L194) | BR48_TS10_TC4 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031477](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L195) | BR48_TS10_TC5 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-031478](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L196) | BR48_TS10_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031479](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L197) | BR48_TS10_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031480](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L198) | BR48_TS10_TC8 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031483](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L199) | BR48_TS11_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-031484](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L200) | BR48_TS11_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-031485](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L201) | BR48_TS11_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031486](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L202) | BR48_TS11_TC4 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-031487](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L203) | BR48_TS11_TC5 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031488](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L204) | BR48_TS11_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031489](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L205) | BR48_TS11_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031492](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L206) | BR48_TS12_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-031493](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L207) | BR48_TS12_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-031494](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L208) | BR48_TS12_TC4 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031495](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L209) | BR48_TS12_TC5 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-031496](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L210) | BR48_TS12_TC6 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031497](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L211) | BR48_TS12_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031498](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L212) | BR48_TS12_TC8 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031501](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L213) | BR48_TS13_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved |
| [TC-031502](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L214) | BR48_TS13_TC3 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-031505](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L215) | BR48_TS14_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved |
| [TC-031506](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L216) | BR48_TS14_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-031509](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L217) | BR48_TS15_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved |
| [TC-031510](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L218) | BR48_TS15_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-031513](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L219) | BR48_TS16_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved |
| [TC-031514](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L220) | BR48_TS16_TC2 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-031526](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L230) | BR48_TS73_TC2 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031528](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L232) | BR48_TS74_TC2 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031530](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L234) | BR48_TS75_TC2 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031532](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L236) | BR48_TS76_TC2 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031541](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L241) | BR48_TS81_TC1 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-031542](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L242) | BR48_TS82_TC1 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-031543](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L243) | BR48_TS83_TC1 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-031544](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L244) | BR48_TS84_TC2 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p7"></a>

### 7. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 17 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [ConnectPay_Debit_Defect_Demo_Sheet.md - Defect 12](ConnectPay_Debit_Defect_Demo_Sheet.md#d12)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-031320** (BR48_TS5_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved ([test case line 68](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L68)) |
| **Test data** | step 1: [TD-TC-031320.json](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_data/TD-TC-031320.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 68](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L68)) → `spec_basis[7]` |
| **Actual** | `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 16 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-031328](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L74) | BR48_TS5_TC9 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-031338](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L82) | BR48_TS5_TC17 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-031359](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L100) | BR48_TS6_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved |
| [TC-031367](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L106) | BR48_TS6_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-031377](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L114) | BR48_TS6_TC15 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-031394](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L128) | BR48_TS7_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved |
| [TC-031402](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L134) | BR48_TS7_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only with Country Subdivision → approved |
| [TC-031412](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L142) | BR48_TS7_TC15 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved |
| [TC-031429](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L156) | BR48_TS8_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved |
| [TC-031437](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L162) | BR48_TS8_TC7 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Country Subdivision → approved |
| [TC-031447](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L170) | BR48_TS8_TC15 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved |
| [TC-031551](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L249) | BR48_TS10_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Required field Partial Approval Indicator omitted → declined |
| [TC-031552](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L250) | BR48_TS13_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined |
| [TC-031553](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L251) | BR48_TS12_TC1 | BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Terminal Identifier omitted → declined |
| [TC-031555](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L252) | BR48_TS79_TC1 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Chip Fallback Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-031557](../../../../../../../Downloads/65_BR_dump_27_11/connectpay_debit/test_cases/test_cases.jsonl#L253) | BR48_TS84_TC1 | BUYPASS ATL105 ConnectPay Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `connectpay_debit:main:20261130-172855-935ac2` (validated 2026-11-30T17:29, status `finalized`).
- Only defects are listed. Not listed here: 4 points to confirm with BUYPASS / SME (29 test cases), 3 kinds of value awaited from the client or at run time (253 test cases), 5 findings the AI review checked and rejected (5 test cases), 222 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [ConnectPay_Debit_Defect_Demo_Sheet.md](ConnectPay_Debit_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key connectpay_debit:main:20261130-172855-935ac2`
