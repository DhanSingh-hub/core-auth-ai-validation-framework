# Wells Fargo PayPoint Debit run 65BR-27-11 - defects explained simply

This is the easy-read version of [Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md](Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `wells_fargo_paypoint_debit`, main part, 253 test cases · run key `wells_fargo_paypoint_debit:main:20261130-173119-03d8e1` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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
| 1 | [Totals Request does not match the transactions of the flow](#p1) | High | TC-030110 | 12 | confirmed |
| 2 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p2) | High | TC-030010 | 73 | not reviewed - the same finding was rejected on TC-030009 |
| 3 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p3) | High | TC-030314 | 1 | not reviewed |
| 4 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p4) | High | TC-030008 | 178 | not reviewed - the same finding was rejected on TC-030007 |
| 5 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p5) | High | TC-030041 | 23 | not reviewed - the same finding was rejected on TC-030023 |
| 6 | [Expected Response Code not stated for a step, or several codes accepted](#p6) | Medium | TC-030015 | 95 | not reviewed - the same finding was sent to BUYPASS / SME on TC-030007 |
| 7 | [ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#p7) | Low | TC-030082 | 17 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 12 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md - Defect 2](Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#d2)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-030110** (BR44_TS5_TC26) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 91](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L91)) |
| **Test data** | step 1: [TD-TC-030110.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030110.step1.auth-only.json) · step 2: [TD-TC-030110.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030110.step2.completion.json) · **step 3: [TD-TC-030110.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030110.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-030110.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030110.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-030110.step3.totals.json`):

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
| [TC-030111](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L92) | BR44_TS5_TC27 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-030149](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L123) | BR44_TS6_TC24 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030150](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L124) | BR44_TS6_TC25 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-030184](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L151) | BR44_TS7_TC24 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030185](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L152) | BR44_TS7_TC25 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-030219](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L179) | BR44_TS8_TC24 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030220](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L180) | BR44_TS8_TC25 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-030232](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L190) | BR44_TS9_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030241](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L197) | BR44_TS10_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030250](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L204) | BR44_TS11_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030259](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L211) | BR44_TS12_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p2"></a>

### 2. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 73 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md - Defect 1](Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-030010** (BR44_TS1_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 4](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L4)) |
| **Test data** | **step 1: [TD-TC-030010.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030010.step1.purchase.json)** · **step 2: [TD-TC-030010.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030010.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-030010.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030010.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0011` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| **What is the issue** | '0011' has Card Type '011', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-030010.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-030009 and rejected it (high confidence): Worklist main C1: Opened TD-TC-030009.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Wells Fargo PayPoint Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 72 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030011](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L5) | BR44_TS1_TC5 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-030012](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L6) | BR44_TS1_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030013](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L7) | BR44_TS1_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030017](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L11) | BR44_TS1_TC11 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030018](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L12) | BR44_TS1_TC12 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030027](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L19) | BR44_TS2_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030028](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L20) | BR44_TS2_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030029](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L21) | BR44_TS2_TC4 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-030030](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L22) | BR44_TS2_TC5 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030031](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L23) | BR44_TS2_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030035](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L27) | BR44_TS2_TC10 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030036](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L28) | BR44_TS2_TC11 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030045](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L35) | BR44_TS3_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030046](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L36) | BR44_TS3_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030047](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L37) | BR44_TS3_TC4 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-030048](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L38) | BR44_TS3_TC5 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030049](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L39) | BR44_TS3_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030053](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L43) | BR44_TS3_TC10 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030054](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L44) | BR44_TS3_TC11 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030063](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L51) | BR44_TS4_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030064](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L52) | BR44_TS4_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030065](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L53) | BR44_TS4_TC4 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-030066](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L54) | BR44_TS4_TC5 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030067](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L55) | BR44_TS4_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030071](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L59) | BR44_TS4_TC10 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030072](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L60) | BR44_TS4_TC11 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030096](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L78) | BR44_TS5_TC13 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-030097](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L79) | BR44_TS5_TC14 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030098](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L80) | BR44_TS5_TC15 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-030099](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L81) | BR44_TS5_TC16 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030108](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L89) | BR44_TS5_TC24 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030112](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L93) | BR44_TS5_TC28 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-030119](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L98) | BR44_TS5_TC33 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-030135](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L110) | BR44_TS6_TC11 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-030136](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L111) | BR44_TS6_TC12 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030137](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L112) | BR44_TS6_TC13 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-030138](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L113) | BR44_TS6_TC14 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030147](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L121) | BR44_TS6_TC22 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030151](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L125) | BR44_TS6_TC26 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-030170](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L138) | BR44_TS7_TC11 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-030171](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L139) | BR44_TS7_TC12 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030172](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L140) | BR44_TS7_TC13 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-030173](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L141) | BR44_TS7_TC14 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030182](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L149) | BR44_TS7_TC22 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030186](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L153) | BR44_TS7_TC26 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-030205](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L166) | BR44_TS8_TC11 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-030206](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L167) | BR44_TS8_TC12 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030207](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L168) | BR44_TS8_TC13 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-030208](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L169) | BR44_TS8_TC14 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030217](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L177) | BR44_TS8_TC22 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030221](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L181) | BR44_TS8_TC26 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-030228](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L186) | BR44_TS9_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-030229](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L187) | BR44_TS9_TC4 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030231](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L189) | BR44_TS9_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030237](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L193) | BR44_TS10_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-030238](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L194) | BR44_TS10_TC4 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030240](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L196) | BR44_TS10_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030246](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L200) | BR44_TS11_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-030247](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L201) | BR44_TS11_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030249](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L203) | BR44_TS11_TC5 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030255](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L207) | BR44_TS12_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-030256](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L208) | BR44_TS12_TC4 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030258](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L210) | BR44_TS12_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030288](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L230) | BR44_TS73_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030290](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L232) | BR44_TS74_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030292](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L234) | BR44_TS75_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030294](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L236) | BR44_TS76_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030313](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L249) | BR44_TS10_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Required field Partial Approval Indicator omitted → declined |
| [TC-030314](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L250) | BR44_TS13_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined |
| [TC-030315](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L251) | BR44_TS12_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Terminal Identifier omitted → declined |
| [TC-030317](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L252) | BR44_TS79_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Chip Fallback Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-030319](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L253) | BR44_TS84_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |

</details>

<a id="p3"></a>

### 3. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md - Defect 1](Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-030314** (BR44_TS13_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined ([test case line 250](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L250)) |
| **Test data** | **step 1: [TD-TC-030314.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030314.json)** |
| **Where is the issue** | step 1, [TD-TC-030314.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030314.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-030314.json`):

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

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 178 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md - Defect 5](Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-030008** (BR44_TS1_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-030008.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030008.json)** |
| **Where is the issue** | step 1, [TD-TC-030008.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030008.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0011` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| **What is the issue** | '0011' has Card Type '011', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-030008.json`):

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

**Note:** the AI review checked this same validator finding on TC-030007 and rejected it (high confidence): Worklist main C4: Opened TD-TC-030007.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Wells Fargo PayPoint Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 177 test cases with the same defect (ids only - click to open)</summary>

TC-030014 (BR44_TS1_TC8), TC-030015 (BR44_TS1_TC9), TC-030016 (BR44_TS1_TC10), TC-030019 (BR44_TS1_TC13), TC-030020 (BR44_TS1_TC14), TC-030021 (BR44_TS1_TC15), TC-030022 (BR44_TS1_TC16), TC-030023 (BR44_TS1_TC17), TC-030026 (BR44_TS2_TC1), TC-030032 (BR44_TS2_TC7), TC-030033 (BR44_TS2_TC8), TC-030034 (BR44_TS2_TC9), TC-030037 (BR44_TS2_TC12), TC-030038 (BR44_TS2_TC13), TC-030039 (BR44_TS2_TC14), TC-030040 (BR44_TS2_TC15), TC-030041 (BR44_TS2_TC16), TC-030044 (BR44_TS3_TC1), TC-030050 (BR44_TS3_TC7), TC-030051 (BR44_TS3_TC8), TC-030052 (BR44_TS3_TC9), TC-030055 (BR44_TS3_TC12), TC-030056 (BR44_TS3_TC13), TC-030057 (BR44_TS3_TC14), TC-030058 (BR44_TS3_TC15), TC-030059 (BR44_TS3_TC16), TC-030062 (BR44_TS4_TC1), TC-030068 (BR44_TS4_TC7), TC-030069 (BR44_TS4_TC8), TC-030070 (BR44_TS4_TC9), TC-030073 (BR44_TS4_TC12), TC-030074 (BR44_TS4_TC13), TC-030075 (BR44_TS4_TC14), TC-030076 (BR44_TS4_TC15), TC-030077 (BR44_TS4_TC16), TC-030080 (BR44_TS5_TC1), TC-030081 (BR44_TS5_TC2), TC-030082 (BR44_TS5_TC3), TC-030084 (BR44_TS5_TC4), TC-030085 (BR44_TS5_TC5), TC-030086 (BR44_TS5_TC6), TC-030087 (BR44_TS5_TC7), TC-030088 (BR44_TS5_TC8), TC-030090 (BR44_TS5_TC9), TC-030091 (BR44_TS5_TC10), TC-030092 (BR44_TS5_TC11), TC-030093 (BR44_TS5_TC12), TC-030100 (BR44_TS5_TC17), TC-030102 (BR44_TS5_TC18), TC-030103 (BR44_TS5_TC19), TC-030104 (BR44_TS5_TC20), TC-030105 (BR44_TS5_TC21), TC-030106 (BR44_TS5_TC22), TC-030107 (BR44_TS5_TC23), TC-030109 (BR44_TS5_TC25), TC-030110 (BR44_TS5_TC26), TC-030111 (BR44_TS5_TC27), TC-030113 (BR44_TS5_TC29), TC-030114 (BR44_TS5_TC30), TC-030117 (BR44_TS5_TC31), TC-030118 (BR44_TS5_TC32), TC-030120 (BR44_TS5_TC34), TC-030121 (BR44_TS6_TC1), TC-030123 (BR44_TS6_TC2), TC-030124 (BR44_TS6_TC3), TC-030125 (BR44_TS6_TC4), TC-030126 (BR44_TS6_TC5), TC-030127 (BR44_TS6_TC6), TC-030129 (BR44_TS6_TC7), TC-030130 (BR44_TS6_TC8), TC-030131 (BR44_TS6_TC9), TC-030132 (BR44_TS6_TC10), TC-030139 (BR44_TS6_TC15), TC-030141 (BR44_TS6_TC16), TC-030142 (BR44_TS6_TC17), TC-030143 (BR44_TS6_TC18), TC-030144 (BR44_TS6_TC19), TC-030145 (BR44_TS6_TC20), TC-030146 (BR44_TS6_TC21), TC-030148 (BR44_TS6_TC23), TC-030149 (BR44_TS6_TC24), TC-030150 (BR44_TS6_TC25), TC-030152 (BR44_TS6_TC27), TC-030153 (BR44_TS6_TC28), TC-030156 (BR44_TS7_TC1), TC-030158 (BR44_TS7_TC2), TC-030159 (BR44_TS7_TC3), TC-030160 (BR44_TS7_TC4), TC-030161 (BR44_TS7_TC5), TC-030162 (BR44_TS7_TC6), TC-030164 (BR44_TS7_TC7), TC-030165 (BR44_TS7_TC8), TC-030166 (BR44_TS7_TC9), TC-030167 (BR44_TS7_TC10), TC-030174 (BR44_TS7_TC15), TC-030176 (BR44_TS7_TC16), TC-030177 (BR44_TS7_TC17), TC-030178 (BR44_TS7_TC18), TC-030179 (BR44_TS7_TC19), TC-030180 (BR44_TS7_TC20), TC-030181 (BR44_TS7_TC21), TC-030183 (BR44_TS7_TC23), TC-030184 (BR44_TS7_TC24), TC-030185 (BR44_TS7_TC25), TC-030187 (BR44_TS7_TC27), TC-030188 (BR44_TS7_TC28), TC-030191 (BR44_TS8_TC1), TC-030193 (BR44_TS8_TC2), TC-030194 (BR44_TS8_TC3), TC-030195 (BR44_TS8_TC4), TC-030196 (BR44_TS8_TC5), TC-030197 (BR44_TS8_TC6), TC-030199 (BR44_TS8_TC7), TC-030200 (BR44_TS8_TC8), TC-030201 (BR44_TS8_TC9), TC-030202 (BR44_TS8_TC10), TC-030209 (BR44_TS8_TC15), TC-030211 (BR44_TS8_TC16), TC-030212 (BR44_TS8_TC17), TC-030213 (BR44_TS8_TC18), TC-030214 (BR44_TS8_TC19), TC-030215 (BR44_TS8_TC20), TC-030216 (BR44_TS8_TC21), TC-030218 (BR44_TS8_TC23), TC-030219 (BR44_TS8_TC24), TC-030220 (BR44_TS8_TC25), TC-030222 (BR44_TS8_TC27), TC-030223 (BR44_TS8_TC28), TC-030226 (BR44_TS9_TC1), TC-030227 (BR44_TS9_TC2), TC-030230 (BR44_TS9_TC5), TC-030232 (BR44_TS9_TC7), TC-030233 (BR44_TS9_TC8), TC-030236 (BR44_TS10_TC2), TC-030239 (BR44_TS10_TC5), TC-030241 (BR44_TS10_TC7), TC-030242 (BR44_TS10_TC8), TC-030245 (BR44_TS11_TC1), TC-030248 (BR44_TS11_TC4), TC-030250 (BR44_TS11_TC6), TC-030251 (BR44_TS11_TC7), TC-030254 (BR44_TS12_TC2), TC-030257 (BR44_TS12_TC5), TC-030259 (BR44_TS12_TC7), TC-030260 (BR44_TS12_TC8), TC-030263 (BR44_TS13_TC2), TC-030264 (BR44_TS13_TC3), TC-030267 (BR44_TS14_TC1), TC-030268 (BR44_TS14_TC2), TC-030271 (BR44_TS15_TC1), TC-030272 (BR44_TS15_TC2), TC-030275 (BR44_TS16_TC1), TC-030276 (BR44_TS16_TC2), TC-030279 (BR44_TS17_TC1), TC-030280 (BR44_TS18_TC1), TC-030281 (BR44_TS19_TC1), TC-030282 (BR44_TS20_TC1), TC-030283 (BR44_TS21_TC1), TC-030284 (BR44_TS22_TC1), TC-030285 (BR44_TS23_TC1), TC-030286 (BR44_TS24_TC1), TC-030287 (BR44_TS73_TC1), TC-030289 (BR44_TS74_TC1), TC-030291 (BR44_TS75_TC1), TC-030293 (BR44_TS76_TC1), TC-030295 (BR44_TS77_TC1), TC-030297 (BR44_TS78_TC1), TC-030299 (BR44_TS79_TC2), TC-030301 (BR44_TS80_TC1), TC-030303 (BR44_TS81_TC1), TC-030304 (BR44_TS82_TC1), TC-030305 (BR44_TS83_TC1), TC-030306 (BR44_TS84_TC2), TC-030307 (BR44_TS85_TC1), TC-030308 (BR44_TS86_TC1), TC-030309 (BR44_TS87_TC1), TC-030310 (BR44_TS88_TC1)

</details>

<a id="p5"></a>

### 5. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 23 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md - Defect 5](Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-030041** (BR44_TS2_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 33](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L33)) |
| **Test data** | step 1: [TD-TC-030041.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030041.step1.purchase.json) · **step 2: [TD-TC-030041.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030041.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-030041.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030041.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `DB  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'DB  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-030041.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-030023 and rejected it (high confidence): Additional review of easy-read card P6 (FIELD_105_13, not in the worklist): opened TD-TC-030023.step1.purchase.json, TD-TC-030023.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 22 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030059](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L49) | BR44_TS3_TC16 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030077](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L65) | BR44_TS4_TC16 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030110](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L91) | BR44_TS5_TC26 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030111](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L92) | BR44_TS5_TC27 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-030149](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L123) | BR44_TS6_TC24 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030150](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L124) | BR44_TS6_TC25 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-030184](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L151) | BR44_TS7_TC24 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030185](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L152) | BR44_TS7_TC25 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-030219](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L179) | BR44_TS8_TC24 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030220](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L180) | BR44_TS8_TC25 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-030232](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L190) | BR44_TS9_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030233](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L191) | BR44_TS9_TC8 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030241](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L197) | BR44_TS10_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030242](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L198) | BR44_TS10_TC8 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030250](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L204) | BR44_TS11_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030251](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L205) | BR44_TS11_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030259](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L211) | BR44_TS12_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030260](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L212) | BR44_TS12_TC8 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030264](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L214) | BR44_TS13_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-030268](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L216) | BR44_TS14_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-030272](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L218) | BR44_TS15_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-030276](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L220) | BR44_TS16_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |

</details>

<a id="p6"></a>

### 6. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 95 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md - Defect 10](Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#d10)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-030015** (BR44_TS1_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 9](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L9)) |
| **Test data** | step 1: [TD-TC-030015.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030015.step1.purchase.json) · step 2: [TD-TC-030015.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030015.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 9](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L9)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-030007 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-030007.step1.purchase.json, TD-TC-030007.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 94 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030016](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L10) | BR44_TS1_TC10 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030017](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L11) | BR44_TS1_TC11 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030019](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L13) | BR44_TS1_TC13 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030020](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L14) | BR44_TS1_TC14 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030021](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L15) | BR44_TS1_TC15 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030022](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L16) | BR44_TS1_TC16 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-030033](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L25) | BR44_TS2_TC8 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-030034](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L26) | BR44_TS2_TC9 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030035](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L27) | BR44_TS2_TC10 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030037](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L29) | BR44_TS2_TC12 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030038](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L30) | BR44_TS2_TC13 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030039](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L31) | BR44_TS2_TC14 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030040](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L32) | BR44_TS2_TC15 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-030051](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L41) | BR44_TS3_TC8 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-030052](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L42) | BR44_TS3_TC9 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030053](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L43) | BR44_TS3_TC10 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030055](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L45) | BR44_TS3_TC12 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030056](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L46) | BR44_TS3_TC13 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030057](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L47) | BR44_TS3_TC14 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030058](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L48) | BR44_TS3_TC15 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-030069](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L57) | BR44_TS4_TC8 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-030070](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L58) | BR44_TS4_TC9 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030071](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L59) | BR44_TS4_TC10 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030073](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L61) | BR44_TS4_TC12 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030074](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L62) | BR44_TS4_TC13 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030075](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L63) | BR44_TS4_TC14 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030076](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L64) | BR44_TS4_TC15 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-030080](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L66) | BR44_TS5_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (Cancellation with Universal Unique Identifier) → approved |
| [TC-030102](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L83) | BR44_TS5_TC18 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved |
| [TC-030104](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L85) | BR44_TS5_TC20 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-030105](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L86) | BR44_TS5_TC21 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-030108](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L89) | BR44_TS5_TC24 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030109](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L90) | BR44_TS5_TC25 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-030120](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L99) | BR44_TS5_TC34 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-030141](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L115) | BR44_TS6_TC16 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved |
| [TC-030143](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L117) | BR44_TS6_TC18 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-030144](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L118) | BR44_TS6_TC19 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-030147](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L121) | BR44_TS6_TC22 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030148](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L122) | BR44_TS6_TC23 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-030176](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L143) | BR44_TS7_TC16 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-030178](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L145) | BR44_TS7_TC18 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-030179](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L146) | BR44_TS7_TC19 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-030182](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L149) | BR44_TS7_TC22 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030183](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L150) | BR44_TS7_TC23 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-030211](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L171) | BR44_TS8_TC16 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved |
| [TC-030213](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L173) | BR44_TS8_TC18 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-030214](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L174) | BR44_TS8_TC19 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-030217](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L177) | BR44_TS8_TC22 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030218](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L178) | BR44_TS8_TC23 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-030226](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L184) | BR44_TS9_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-030227](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L185) | BR44_TS9_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-030228](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L186) | BR44_TS9_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-030229](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L187) | BR44_TS9_TC4 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030230](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L188) | BR44_TS9_TC5 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-030231](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L189) | BR44_TS9_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030232](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L190) | BR44_TS9_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030233](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L191) | BR44_TS9_TC8 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030236](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L192) | BR44_TS10_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-030237](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L193) | BR44_TS10_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-030238](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L194) | BR44_TS10_TC4 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030239](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L195) | BR44_TS10_TC5 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-030240](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L196) | BR44_TS10_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030241](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L197) | BR44_TS10_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030242](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L198) | BR44_TS10_TC8 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030245](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L199) | BR44_TS11_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-030246](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L200) | BR44_TS11_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-030247](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L201) | BR44_TS11_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030248](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L202) | BR44_TS11_TC4 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-030249](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L203) | BR44_TS11_TC5 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030250](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L204) | BR44_TS11_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030251](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L205) | BR44_TS11_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030254](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L206) | BR44_TS12_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-030255](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L207) | BR44_TS12_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-030256](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L208) | BR44_TS12_TC4 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030257](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L209) | BR44_TS12_TC5 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-030258](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L210) | BR44_TS12_TC6 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030259](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L211) | BR44_TS12_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030260](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L212) | BR44_TS12_TC8 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030263](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L213) | BR44_TS13_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved |
| [TC-030264](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L214) | BR44_TS13_TC3 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-030267](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L215) | BR44_TS14_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved |
| [TC-030268](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L216) | BR44_TS14_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-030271](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L217) | BR44_TS15_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved |
| [TC-030272](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L218) | BR44_TS15_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-030275](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L219) | BR44_TS16_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved |
| [TC-030276](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L220) | BR44_TS16_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-030288](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L230) | BR44_TS73_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030290](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L232) | BR44_TS74_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030292](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L234) | BR44_TS75_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030294](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L236) | BR44_TS76_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030303](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L241) | BR44_TS81_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-030304](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L242) | BR44_TS82_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-030305](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L243) | BR44_TS83_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-030306](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L244) | BR44_TS84_TC2 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p7"></a>

### 7. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 17 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md - Defect 12](Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#d12)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-030082** (BR44_TS5_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved ([test case line 68](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L68)) |
| **Test data** | step 1: [TD-TC-030082.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_data/TD-TC-030082.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 68](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L68)) → `spec_basis[8]` |
| **Actual** | `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 16 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030090](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L74) | BR44_TS5_TC9 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-030100](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L82) | BR44_TS5_TC17 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-030121](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L100) | BR44_TS6_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved |
| [TC-030129](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L106) | BR44_TS6_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-030139](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L114) | BR44_TS6_TC15 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-030156](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L128) | BR44_TS7_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved |
| [TC-030164](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L134) | BR44_TS7_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only with Country Subdivision → approved |
| [TC-030174](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L142) | BR44_TS7_TC15 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved |
| [TC-030191](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L156) | BR44_TS8_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved |
| [TC-030199](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L162) | BR44_TS8_TC7 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Country Subdivision → approved |
| [TC-030209](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L170) | BR44_TS8_TC15 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved |
| [TC-030313](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L249) | BR44_TS10_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Required field Partial Approval Indicator omitted → declined |
| [TC-030314](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L250) | BR44_TS13_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined |
| [TC-030315](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L251) | BR44_TS12_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Terminal Identifier omitted → declined |
| [TC-030317](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L252) | BR44_TS79_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Chip Fallback Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-030319](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L253) | BR44_TS84_TC1 | BUYPASS ATL105 Wells Fargo PayPoint Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `wells_fargo_paypoint_debit:main:20261130-173119-03d8e1` (validated 2026-11-30T17:31, status `finalized`).
- Only defects are listed. Not listed here: 4 points to confirm with BUYPASS / SME (29 test cases), 3 kinds of value awaited from the client or at run time (253 test cases), 5 findings the AI review checked and rejected (5 test cases), 222 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md](Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key wells_fargo_paypoint_debit:main:20261130-173119-03d8e1`
