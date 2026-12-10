# Wells Fargo Direct Debit run 65BR-27-11 - defects explained simply

This is the easy-read version of [Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md](Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `wells_fargo_direct_debit`, main part, 253 test cases · run key `wells_fargo_direct_debit:main:20261130-173219-23481e` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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
| 1 | [Totals Request does not match the transactions of the flow](#p1) | High | TC-031967 | 12 | confirmed |
| 2 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p2) | High | TC-031867 | 73 | not reviewed - the same finding was rejected on TC-031866 |
| 3 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p3) | High | TC-032171 | 1 | not reviewed |
| 4 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p4) | High | TC-031865 | 178 | not reviewed - the same finding was rejected on TC-031864 |
| 5 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p5) | High | TC-031898 | 23 | not reviewed - the same finding was rejected on TC-031880 |
| 6 | [Expected Response Code not stated for a step, or several codes accepted](#p6) | Medium | TC-031872 | 95 | not reviewed - the same finding was sent to BUYPASS / SME on TC-031864 |
| 7 | [ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#p7) | Low | TC-031939 | 17 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 12 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md - Defect 2](Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#d2)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-031967** (BR50_TS5_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 91](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L91)) |
| **Test data** | step 1: [TD-TC-031967.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031967.step1.auth-only.json) · step 2: [TD-TC-031967.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031967.step2.completion.json) · **step 3: [TD-TC-031967.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031967.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-031967.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031967.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-031967.step3.totals.json`):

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
| [TC-031968](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L92) | BR50_TS5_TC27 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032006](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L123) | BR50_TS6_TC24 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032007](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L124) | BR50_TS6_TC25 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032041](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L151) | BR50_TS7_TC24 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032042](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L152) | BR50_TS7_TC25 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032076](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L179) | BR50_TS8_TC24 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032077](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L180) | BR50_TS8_TC25 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032089](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L190) | BR50_TS9_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032098](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L197) | BR50_TS10_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032107](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L204) | BR50_TS11_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032116](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L211) | BR50_TS12_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p2"></a>

### 2. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 73 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md - Defect 1](Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-031867** (BR50_TS1_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 4](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L4)) |
| **Test data** | **step 1: [TD-TC-031867.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031867.step1.purchase.json)** · **step 2: [TD-TC-031867.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031867.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-031867.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031867.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0011` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| **What is the issue** | '0011' has Card Type '011', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-031867.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-031866 and rejected it (high confidence): Worklist main C1: Opened TD-TC-031866.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Wells Fargo Direct Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 72 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-031868](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L5) | BR50_TS1_TC5 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-031869](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L6) | BR50_TS1_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031870](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L7) | BR50_TS1_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031874](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L11) | BR50_TS1_TC11 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031875](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L12) | BR50_TS1_TC12 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031884](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L19) | BR50_TS2_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031885](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L20) | BR50_TS2_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031886](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L21) | BR50_TS2_TC4 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-031887](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L22) | BR50_TS2_TC5 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031888](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L23) | BR50_TS2_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031892](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L27) | BR50_TS2_TC10 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031893](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L28) | BR50_TS2_TC11 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031902](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L35) | BR50_TS3_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031903](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L36) | BR50_TS3_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031904](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L37) | BR50_TS3_TC4 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-031905](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L38) | BR50_TS3_TC5 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031906](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L39) | BR50_TS3_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031910](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L43) | BR50_TS3_TC10 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031911](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L44) | BR50_TS3_TC11 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031920](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L51) | BR50_TS4_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031921](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L52) | BR50_TS4_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031922](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L53) | BR50_TS4_TC4 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal (not allowed here) → declined (to confirm) |
| [TC-031923](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L54) | BR50_TS4_TC5 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031924](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L55) | BR50_TS4_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031928](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L59) | BR50_TS4_TC10 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031929](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L60) | BR50_TS4_TC11 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031953](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L78) | BR50_TS5_TC13 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-031954](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L79) | BR50_TS5_TC14 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031955](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L80) | BR50_TS5_TC15 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-031956](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L81) | BR50_TS5_TC16 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031965](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L89) | BR50_TS5_TC24 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031969](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L93) | BR50_TS5_TC28 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-031976](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L98) | BR50_TS5_TC33 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-031992](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L110) | BR50_TS6_TC11 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-031993](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L111) | BR50_TS6_TC12 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031994](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L112) | BR50_TS6_TC13 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-031995](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L113) | BR50_TS6_TC14 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032004](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L121) | BR50_TS6_TC22 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032008](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L125) | BR50_TS6_TC26 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032027](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L138) | BR50_TS7_TC11 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032028](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L139) | BR50_TS7_TC12 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032029](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L140) | BR50_TS7_TC13 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032030](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L141) | BR50_TS7_TC14 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032039](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L149) | BR50_TS7_TC22 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032043](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L153) | BR50_TS7_TC26 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032062](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L166) | BR50_TS8_TC11 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032063](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L167) | BR50_TS8_TC12 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032064](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L168) | BR50_TS8_TC13 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032065](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L169) | BR50_TS8_TC14 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032074](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L177) | BR50_TS8_TC22 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032078](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L181) | BR50_TS8_TC26 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032085](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L186) | BR50_TS9_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-032086](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L187) | BR50_TS9_TC4 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032088](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L189) | BR50_TS9_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032094](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L193) | BR50_TS10_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-032095](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L194) | BR50_TS10_TC4 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032097](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L196) | BR50_TS10_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032103](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L200) | BR50_TS11_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-032104](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L201) | BR50_TS11_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032106](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L203) | BR50_TS11_TC5 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032112](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L207) | BR50_TS12_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-032113](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L208) | BR50_TS12_TC4 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032115](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L210) | BR50_TS12_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032145](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L230) | BR50_TS73_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032147](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L232) | BR50_TS74_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032149](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L234) | BR50_TS75_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032151](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L236) | BR50_TS76_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032170](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L249) | BR50_TS10_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Required field Partial Approval Indicator omitted → declined |
| [TC-032171](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L250) | BR50_TS13_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined |
| [TC-032172](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L251) | BR50_TS12_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Terminal Identifier omitted → declined |
| [TC-032174](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L252) | BR50_TS79_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Chip Fallback Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-032176](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L253) | BR50_TS84_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |

</details>

<a id="p3"></a>

### 3. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md - Defect 1](Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-032171** (BR50_TS13_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined ([test case line 250](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L250)) |
| **Test data** | **step 1: [TD-TC-032171.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-032171.json)** |
| **Where is the issue** | step 1, [TD-TC-032171.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-032171.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-032171.json`):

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

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 178 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md - Defect 5](Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-031865** (BR50_TS1_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-031865.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031865.json)** |
| **Where is the issue** | step 1, [TD-TC-031865.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031865.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0011` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| **What is the issue** | '0011' has Card Type '011', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-031865.json`):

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

**Note:** the AI review checked this same validator finding on TC-031864 and rejected it (high confidence): Worklist main C4: Opened TD-TC-031864.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Wells Fargo Direct Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 177 test cases with the same defect (ids only - click to open)</summary>

TC-031871 (BR50_TS1_TC8), TC-031872 (BR50_TS1_TC9), TC-031873 (BR50_TS1_TC10), TC-031876 (BR50_TS1_TC13), TC-031877 (BR50_TS1_TC14), TC-031878 (BR50_TS1_TC15), TC-031879 (BR50_TS1_TC16), TC-031880 (BR50_TS1_TC17), TC-031883 (BR50_TS2_TC1), TC-031889 (BR50_TS2_TC7), TC-031890 (BR50_TS2_TC8), TC-031891 (BR50_TS2_TC9), TC-031894 (BR50_TS2_TC12), TC-031895 (BR50_TS2_TC13), TC-031896 (BR50_TS2_TC14), TC-031897 (BR50_TS2_TC15), TC-031898 (BR50_TS2_TC16), TC-031901 (BR50_TS3_TC1), TC-031907 (BR50_TS3_TC7), TC-031908 (BR50_TS3_TC8), TC-031909 (BR50_TS3_TC9), TC-031912 (BR50_TS3_TC12), TC-031913 (BR50_TS3_TC13), TC-031914 (BR50_TS3_TC14), TC-031915 (BR50_TS3_TC15), TC-031916 (BR50_TS3_TC16), TC-031919 (BR50_TS4_TC1), TC-031925 (BR50_TS4_TC7), TC-031926 (BR50_TS4_TC8), TC-031927 (BR50_TS4_TC9), TC-031930 (BR50_TS4_TC12), TC-031931 (BR50_TS4_TC13), TC-031932 (BR50_TS4_TC14), TC-031933 (BR50_TS4_TC15), TC-031934 (BR50_TS4_TC16), TC-031937 (BR50_TS5_TC1), TC-031938 (BR50_TS5_TC2), TC-031939 (BR50_TS5_TC3), TC-031941 (BR50_TS5_TC4), TC-031942 (BR50_TS5_TC5), TC-031943 (BR50_TS5_TC6), TC-031944 (BR50_TS5_TC7), TC-031945 (BR50_TS5_TC8), TC-031947 (BR50_TS5_TC9), TC-031948 (BR50_TS5_TC10), TC-031949 (BR50_TS5_TC11), TC-031950 (BR50_TS5_TC12), TC-031957 (BR50_TS5_TC17), TC-031959 (BR50_TS5_TC18), TC-031960 (BR50_TS5_TC19), TC-031961 (BR50_TS5_TC20), TC-031962 (BR50_TS5_TC21), TC-031963 (BR50_TS5_TC22), TC-031964 (BR50_TS5_TC23), TC-031966 (BR50_TS5_TC25), TC-031967 (BR50_TS5_TC26), TC-031968 (BR50_TS5_TC27), TC-031970 (BR50_TS5_TC29), TC-031971 (BR50_TS5_TC30), TC-031974 (BR50_TS5_TC31), TC-031975 (BR50_TS5_TC32), TC-031977 (BR50_TS5_TC34), TC-031978 (BR50_TS6_TC1), TC-031980 (BR50_TS6_TC2), TC-031981 (BR50_TS6_TC3), TC-031982 (BR50_TS6_TC4), TC-031983 (BR50_TS6_TC5), TC-031984 (BR50_TS6_TC6), TC-031986 (BR50_TS6_TC7), TC-031987 (BR50_TS6_TC8), TC-031988 (BR50_TS6_TC9), TC-031989 (BR50_TS6_TC10), TC-031996 (BR50_TS6_TC15), TC-031998 (BR50_TS6_TC16), TC-031999 (BR50_TS6_TC17), TC-032000 (BR50_TS6_TC18), TC-032001 (BR50_TS6_TC19), TC-032002 (BR50_TS6_TC20), TC-032003 (BR50_TS6_TC21), TC-032005 (BR50_TS6_TC23), TC-032006 (BR50_TS6_TC24), TC-032007 (BR50_TS6_TC25), TC-032009 (BR50_TS6_TC27), TC-032010 (BR50_TS6_TC28), TC-032013 (BR50_TS7_TC1), TC-032015 (BR50_TS7_TC2), TC-032016 (BR50_TS7_TC3), TC-032017 (BR50_TS7_TC4), TC-032018 (BR50_TS7_TC5), TC-032019 (BR50_TS7_TC6), TC-032021 (BR50_TS7_TC7), TC-032022 (BR50_TS7_TC8), TC-032023 (BR50_TS7_TC9), TC-032024 (BR50_TS7_TC10), TC-032031 (BR50_TS7_TC15), TC-032033 (BR50_TS7_TC16), TC-032034 (BR50_TS7_TC17), TC-032035 (BR50_TS7_TC18), TC-032036 (BR50_TS7_TC19), TC-032037 (BR50_TS7_TC20), TC-032038 (BR50_TS7_TC21), TC-032040 (BR50_TS7_TC23), TC-032041 (BR50_TS7_TC24), TC-032042 (BR50_TS7_TC25), TC-032044 (BR50_TS7_TC27), TC-032045 (BR50_TS7_TC28), TC-032048 (BR50_TS8_TC1), TC-032050 (BR50_TS8_TC2), TC-032051 (BR50_TS8_TC3), TC-032052 (BR50_TS8_TC4), TC-032053 (BR50_TS8_TC5), TC-032054 (BR50_TS8_TC6), TC-032056 (BR50_TS8_TC7), TC-032057 (BR50_TS8_TC8), TC-032058 (BR50_TS8_TC9), TC-032059 (BR50_TS8_TC10), TC-032066 (BR50_TS8_TC15), TC-032068 (BR50_TS8_TC16), TC-032069 (BR50_TS8_TC17), TC-032070 (BR50_TS8_TC18), TC-032071 (BR50_TS8_TC19), TC-032072 (BR50_TS8_TC20), TC-032073 (BR50_TS8_TC21), TC-032075 (BR50_TS8_TC23), TC-032076 (BR50_TS8_TC24), TC-032077 (BR50_TS8_TC25), TC-032079 (BR50_TS8_TC27), TC-032080 (BR50_TS8_TC28), TC-032083 (BR50_TS9_TC1), TC-032084 (BR50_TS9_TC2), TC-032087 (BR50_TS9_TC5), TC-032089 (BR50_TS9_TC7), TC-032090 (BR50_TS9_TC8), TC-032093 (BR50_TS10_TC2), TC-032096 (BR50_TS10_TC5), TC-032098 (BR50_TS10_TC7), TC-032099 (BR50_TS10_TC8), TC-032102 (BR50_TS11_TC1), TC-032105 (BR50_TS11_TC4), TC-032107 (BR50_TS11_TC6), TC-032108 (BR50_TS11_TC7), TC-032111 (BR50_TS12_TC2), TC-032114 (BR50_TS12_TC5), TC-032116 (BR50_TS12_TC7), TC-032117 (BR50_TS12_TC8), TC-032120 (BR50_TS13_TC2), TC-032121 (BR50_TS13_TC3), TC-032124 (BR50_TS14_TC1), TC-032125 (BR50_TS14_TC2), TC-032128 (BR50_TS15_TC1), TC-032129 (BR50_TS15_TC2), TC-032132 (BR50_TS16_TC1), TC-032133 (BR50_TS16_TC2), TC-032136 (BR50_TS17_TC1), TC-032137 (BR50_TS18_TC1), TC-032138 (BR50_TS19_TC1), TC-032139 (BR50_TS20_TC1), TC-032140 (BR50_TS21_TC1), TC-032141 (BR50_TS22_TC1), TC-032142 (BR50_TS23_TC1), TC-032143 (BR50_TS24_TC1), TC-032144 (BR50_TS73_TC1), TC-032146 (BR50_TS74_TC1), TC-032148 (BR50_TS75_TC1), TC-032150 (BR50_TS76_TC1), TC-032152 (BR50_TS77_TC1), TC-032154 (BR50_TS78_TC1), TC-032156 (BR50_TS79_TC2), TC-032158 (BR50_TS80_TC1), TC-032160 (BR50_TS81_TC1), TC-032161 (BR50_TS82_TC1), TC-032162 (BR50_TS83_TC1), TC-032163 (BR50_TS84_TC2), TC-032164 (BR50_TS85_TC1), TC-032165 (BR50_TS86_TC1), TC-032166 (BR50_TS87_TC1), TC-032167 (BR50_TS88_TC1)

</details>

<a id="p5"></a>

### 5. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 23 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md - Defect 5](Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-031898** (BR50_TS2_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 33](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L33)) |
| **Test data** | step 1: [TD-TC-031898.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031898.step1.purchase.json) · **step 2: [TD-TC-031898.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031898.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-031898.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031898.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `DB  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'DB  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-031898.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-031880 and rejected it (high confidence): Additional review of easy-read card P6 (FIELD_105_13, not in the worklist): opened TD-TC-031880.step1.purchase.json, TD-TC-031880.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 22 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-031916](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L49) | BR50_TS3_TC16 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031934](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L65) | BR50_TS4_TC16 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031967](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L91) | BR50_TS5_TC26 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031968](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L92) | BR50_TS5_TC27 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032006](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L123) | BR50_TS6_TC24 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032007](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L124) | BR50_TS6_TC25 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032041](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L151) | BR50_TS7_TC24 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032042](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L152) | BR50_TS7_TC25 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032076](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L179) | BR50_TS8_TC24 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032077](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L180) | BR50_TS8_TC25 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032089](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L190) | BR50_TS9_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032090](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L191) | BR50_TS9_TC8 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032098](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L197) | BR50_TS10_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032099](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L198) | BR50_TS10_TC8 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032107](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L204) | BR50_TS11_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032108](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L205) | BR50_TS11_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032116](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L211) | BR50_TS12_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032117](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L212) | BR50_TS12_TC8 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032121](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L214) | BR50_TS13_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-032125](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L216) | BR50_TS14_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-032129](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L218) | BR50_TS15_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-032133](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L220) | BR50_TS16_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |

</details>

<a id="p6"></a>

### 6. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 95 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md - Defect 10](Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#d10)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-031872** (BR50_TS1_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 9](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L9)) |
| **Test data** | step 1: [TD-TC-031872.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031872.step1.purchase.json) · step 2: [TD-TC-031872.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031872.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 9](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L9)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-031864 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-031864.step1.purchase.json, TD-TC-031864.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 94 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-031873](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L10) | BR50_TS1_TC10 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031874](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L11) | BR50_TS1_TC11 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031876](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L13) | BR50_TS1_TC13 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031877](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L14) | BR50_TS1_TC14 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031878](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L15) | BR50_TS1_TC15 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031879](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L16) | BR50_TS1_TC16 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-031890](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L25) | BR50_TS2_TC8 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved |
| [TC-031891](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L26) | BR50_TS2_TC9 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031892](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L27) | BR50_TS2_TC10 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031894](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L29) | BR50_TS2_TC12 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031895](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L30) | BR50_TS2_TC13 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031896](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L31) | BR50_TS2_TC14 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031897](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L32) | BR50_TS2_TC15 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-031908](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L41) | BR50_TS3_TC8 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-031909](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L42) | BR50_TS3_TC9 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031910](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L43) | BR50_TS3_TC10 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031912](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L45) | BR50_TS3_TC12 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031913](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L46) | BR50_TS3_TC13 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031914](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L47) | BR50_TS3_TC14 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031915](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L48) | BR50_TS3_TC15 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-031926](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L57) | BR50_TS4_TC8 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved |
| [TC-031927](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L58) | BR50_TS4_TC9 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031928](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L59) | BR50_TS4_TC10 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031930](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L61) | BR50_TS4_TC12 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031931](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L62) | BR50_TS4_TC13 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031932](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L63) | BR50_TS4_TC14 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031933](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L64) | BR50_TS4_TC15 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-031937](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L66) | BR50_TS5_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (Cancellation with Universal Unique Identifier) → approved |
| [TC-031959](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L83) | BR50_TS5_TC18 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved |
| [TC-031961](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L85) | BR50_TS5_TC20 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-031962](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L86) | BR50_TS5_TC21 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-031965](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L89) | BR50_TS5_TC24 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031966](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L90) | BR50_TS5_TC25 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-031977](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L99) | BR50_TS5_TC34 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-031998](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L115) | BR50_TS6_TC16 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved |
| [TC-032000](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L117) | BR50_TS6_TC18 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032001](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L118) | BR50_TS6_TC19 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032004](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L121) | BR50_TS6_TC22 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032005](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L122) | BR50_TS6_TC23 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-032033](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L143) | BR50_TS7_TC16 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-032035](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L145) | BR50_TS7_TC18 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032036](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L146) | BR50_TS7_TC19 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032039](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L149) | BR50_TS7_TC22 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032040](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L150) | BR50_TS7_TC23 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-032068](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L171) | BR50_TS8_TC16 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved |
| [TC-032070](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L173) | BR50_TS8_TC18 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032071](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L174) | BR50_TS8_TC19 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032074](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L177) | BR50_TS8_TC22 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032075](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L178) | BR50_TS8_TC23 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-032083](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L184) | BR50_TS9_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved |
| [TC-032084](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L185) | BR50_TS9_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-032085](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L186) | BR50_TS9_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-032086](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L187) | BR50_TS9_TC4 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032087](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L188) | BR50_TS9_TC5 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-032088](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L189) | BR50_TS9_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032089](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L190) | BR50_TS9_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032090](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L191) | BR50_TS9_TC8 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032093](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L192) | BR50_TS10_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-032094](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L193) | BR50_TS10_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-032095](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L194) | BR50_TS10_TC4 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032096](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L195) | BR50_TS10_TC5 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-032097](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L196) | BR50_TS10_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032098](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L197) | BR50_TS10_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032099](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L198) | BR50_TS10_TC8 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032102](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L199) | BR50_TS11_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-032103](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L200) | BR50_TS11_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-032104](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L201) | BR50_TS11_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032105](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L202) | BR50_TS11_TC4 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-032106](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L203) | BR50_TS11_TC5 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032107](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L204) | BR50_TS11_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032108](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L205) | BR50_TS11_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032111](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L206) | BR50_TS12_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-032112](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L207) | BR50_TS12_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-032113](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L208) | BR50_TS12_TC4 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032114](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L209) | BR50_TS12_TC5 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-032115](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L210) | BR50_TS12_TC6 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032116](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L211) | BR50_TS12_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032117](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L212) | BR50_TS12_TC8 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032120](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L213) | BR50_TS13_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved |
| [TC-032121](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L214) | BR50_TS13_TC3 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-032124](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L215) | BR50_TS14_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved |
| [TC-032125](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L216) | BR50_TS14_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-032128](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L217) | BR50_TS15_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved |
| [TC-032129](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L218) | BR50_TS15_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-032132](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L219) | BR50_TS16_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved |
| [TC-032133](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L220) | BR50_TS16_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-032145](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L230) | BR50_TS73_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032147](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L232) | BR50_TS74_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032149](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L234) | BR50_TS75_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032151](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L236) | BR50_TS76_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032160](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L241) | BR50_TS81_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-032161](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L242) | BR50_TS82_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-032162](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L243) | BR50_TS83_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-032163](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L244) | BR50_TS84_TC2 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p7"></a>

### 7. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 17 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md - Defect 12](Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#d12)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-031939** (BR50_TS5_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved ([test case line 68](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L68)) |
| **Test data** | step 1: [TD-TC-031939.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_data/TD-TC-031939.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 68](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L68)) → `spec_basis[8]` |
| **Actual** | `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 16 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-031947](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L74) | BR50_TS5_TC9 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-031957](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L82) | BR50_TS5_TC17 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-031978](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L100) | BR50_TS6_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved |
| [TC-031986](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L106) | BR50_TS6_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-031996](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L114) | BR50_TS6_TC15 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-032013](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L128) | BR50_TS7_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved |
| [TC-032021](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L134) | BR50_TS7_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only with Country Subdivision → approved |
| [TC-032031](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L142) | BR50_TS7_TC15 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved |
| [TC-032048](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L156) | BR50_TS8_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved |
| [TC-032056](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L162) | BR50_TS8_TC7 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Country Subdivision → approved |
| [TC-032066](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L170) | BR50_TS8_TC15 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved |
| [TC-032170](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L249) | BR50_TS10_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return Required field Partial Approval Indicator omitted → declined |
| [TC-032171](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L250) | BR50_TS13_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined |
| [TC-032172](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L251) | BR50_TS12_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Required field Terminal Identifier omitted → declined |
| [TC-032174](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L252) | BR50_TS79_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Chip Fallback Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-032176](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L253) | BR50_TS84_TC1 | BUYPASS ATL105 Wells Fargo Direct Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `wells_fargo_direct_debit:main:20261130-173219-23481e` (validated 2026-11-30T17:32, status `finalized`).
- Only defects are listed. Not listed here: 4 points to confirm with BUYPASS / SME (29 test cases), 3 kinds of value awaited from the client or at run time (253 test cases), 5 findings the AI review checked and rejected (5 test cases), 222 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md](Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key wells_fargo_direct_debit:main:20261130-173219-23481e`
