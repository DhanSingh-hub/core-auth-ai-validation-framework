# PayPoint Check run 65BR-27-11 - defects explained simply

This is the easy-read version of [PayPoint_Check_Defect_Demo_Sheet.md](PayPoint_Check_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `paypoint_check`, main part, 177 test cases · run key `paypoint_check:main:20261130-173856-9c451f` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**9 defects** in 174 test cases of the 177 test cases of this part · priority High 6 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Other negative tests that break a second rule besides the one under test](#p1) | High | TC-033190 | 8 | not reviewed - the same finding was rejected on TC-033188 |
| 2 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p2) | High | TC-033320 | 1 | not reviewed - the same finding was rejected on TC-033190 |
| 3 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p3) | High | TC-033120 | 163 | not reviewed - the same finding was rejected on TC-033119 |
| 4 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p4) | High | TC-033258 | 14 | not reviewed - the same finding was rejected on TC-033256 |
| 5 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p5) | High | TC-033157 | 7 | not reviewed - the same finding was rejected on TC-033133 |
| 6 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-033189 | 2 | not reviewed |
| 7 | [Expected Response Code not stated for a step, or several codes accepted](#p7) | Medium | TC-033187 | 4 | not reviewed - the same finding was sent to BUYPASS / SME on TC-033189 |
| 8 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p8) | Low | TC-033120 | 35 | not reviewed |
| 9 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p9) | Low | TC-033333 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Other negative tests that break a second rule besides the one under test

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 8 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [PayPoint_Check_Defect_Demo_Sheet.md - Defect 1](PayPoint_Check_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-033190** (BR53_TS3_TC22) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) ([test case line 65](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L65)) |
| **Test data** | **step 1: [TD-TC-033190.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json)** |
| **Where is the issue** | step 1, [TD-TC-033190.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033190.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `C041` |
| **Expected** | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E. |
| **What is the issue** | 'C041' has Card Type '041', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-033190.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.539** (printed Appendix G-2), Appendix G. Valid Transaction Type Codes: "C Mail/Phone Reversal Mail/Telephone reversal/void" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=539)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-033188 and rejected it (high confidence): Worklist main C1: Opened TD-TC-033188.json. The validator expects card type 020 (Credit) on every request, but this is a PayPoint Check test and Appendix E-2b lists 041 as a financial Prompt Code card type of the check family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 7 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033193](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L68) | BR53_TS3_TC25 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-033320](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168) | BR53_TS5_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined |
| [TC-033322](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L169) | BR53_TS1_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-033323](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L170) | BR53_TS1_TC2 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-033324](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L171) | BR53_TS2_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-033331](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L175) | BR53_TS37_TC1 | BUYPASS ATL105 PayPoint Check SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-033333](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L177) | BR53_TS1_TC3 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p2"></a>

### 2. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [PayPoint_Check_Defect_Demo_Sheet.md - Defect 2](PayPoint_Check_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-033320** (BR53_TS5_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined ([test case line 168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168)) |
| **Test data** | step 1: [TD-TC-033320.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033320.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 168](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168)) → `test_objective` |
| **Actual** | `test_objective` = `Check Data Segment (segment 110) omitted where p.244 requires it`; expected Response Code `1`; `spec_basis[0]` = p.244: "Required for Number manually keyed check data." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

Only this test case has this defect.

<a id="p3"></a>

### 3. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 163 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [PayPoint_Check_Defect_Demo_Sheet.md - Defect 4](PayPoint_Check_Defect_Demo_Sheet.md#d4)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-033120** (BR53_TS1_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-033120.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033120.json)** |
| **Where is the issue** | step 1, [TD-TC-033120.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033120.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0041` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| **What is the issue** | '0041' has Card Type '041', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-033120.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-033119 and rejected it (high confidence): Worklist main C3: Opened TD-TC-033119.json. The validator expects card type 020 (Credit) on every request, but this is a PayPoint Check test and Appendix E-2b lists 041 as a financial Prompt Code card type of the check family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

The other 162 test cases with the same defect: almost every test case of this part (163 of 177) - see `Defects_in_the_run.csv` for the full list.

<a id="p4"></a>

### 4. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 14 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [PayPoint_Check_Defect_Demo_Sheet.md - Defect 4](PayPoint_Check_Defect_Demo_Sheet.md#d4)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-033258** (BR53_TS7_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 116](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L116)) |
| **Test data** | **step 1: [TD-TC-033258.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033258.json)** |
| **Where is the issue** | step 1, [TD-TC-033258.json line 41](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033258.json#L41) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-033258.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
// line 41 - actual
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

**Note:** the AI review checked this same validator finding on TC-033256 and rejected it (high confidence): Additional review of easy-read card P4 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-033256.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a PayPoint Check test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 13 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033259](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L117) | BR53_TS7_TC3 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-033260](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L118) | BR53_TS7_TC4 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-033261](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L119) | BR53_TS7_TC5 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-033263](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L120) | BR53_TS7_TC6 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-033264](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L121) | BR53_TS7_TC7 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-033265](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L122) | BR53_TS7_TC8 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-033266](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L123) | BR53_TS7_TC9 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-033267](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L124) | BR53_TS7_TC10 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-033268](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L125) | BR53_TS7_TC11 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with Check Data Segment sent → approved |
| [TC-033269](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L126) | BR53_TS7_TC12 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033270](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L127) | BR53_TS7_TC13 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-033271](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L128) | BR53_TS7_TC14 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-033275](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L129) | BR53_TS7_TC15 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |

</details>

<a id="p5"></a>

### 5. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [PayPoint_Check_Defect_Demo_Sheet.md - Defect 4](PayPoint_Check_Defect_Demo_Sheet.md#d4)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-033157** (BR53_TS2_TC18) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 38](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L38)) |
| **Test data** | step 1: [TD-TC-033157.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033157.step1.purchase.json) · **step 2: [TD-TC-033157.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033157.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-033157.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033157.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `CK  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'CK  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-033157.step2.totals.json`):

```jsonc
// line 20 - actual
"CardLabel": "CK  ",
// expected
"CardLabel": "CK  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

**Note:** the AI review checked this same validator finding on TC-033133 and rejected it (high confidence): Additional review of easy-read card P5 (FIELD_105_13, not in the worklist): opened TD-TC-033133.step1.purchase.json, TD-TC-033133.step2.totals.json. The totals request (line 20) uses the 'CK' category and check transactions, which Section 9.2 groups under 'CK'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 6 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033178](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L55) | BR53_TS3_TC12 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033209](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L81) | BR53_TS4_TC12 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033230](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L96) | BR53_TS5_TC13 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033250](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L111) | BR53_TS6_TC12 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033269](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L126) | BR53_TS7_TC12 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-033290](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L141) | BR53_TS8_TC12 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |

</details>

<a id="p6"></a>

### 6. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [PayPoint_Check_Defect_Demo_Sheet.md - Defect 4](PayPoint_Check_Defect_Demo_Sheet.md#d4)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-033189** (BR53_TS3_TC21) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved ([test case line 64](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L64)) |
| **Test data** | **step 1: [TD-TC-033189.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json)** |
| **Where is the issue** | step 1, [TD-TC-033189.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033189.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a reversal. |

**The test data lines - actual, then expected** (`TD-TC-033189.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '041' = see Appendix E.
// line 23 - actual
"ApprovalNumber": "",
// expected
"ApprovalNumber": "",  // D-11: Populate Approval Number.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Required on reversals for matching information to the original purchase." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Fixed length of six alphanumeric characters; space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=58)

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033192](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L67) | BR53_TS3_TC24 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p7"></a>

### 7. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 4 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [PayPoint_Check_Defect_Demo_Sheet.md - Defect 9](PayPoint_Check_Defect_Demo_Sheet.md#d9)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-033187** (BR53_TS3_TC19) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved ([test case line 62](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L62)) |
| **Test data** | step 1: [TD-TC-033187.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033187.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 62](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L62)) → `expected_response.response_code (step 1)` |
| **Actual** | `expected_response.response_code (step 1)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-033189 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C5: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-033189.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 3 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033191](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L66) | BR53_TS3_TC23 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → approved |
| [TC-033192](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L67) | BR53_TS3_TC24 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-033194](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L69) | BR53_TS3_TC26 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |

</details>

<a id="p8"></a>

### 8. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 35 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [PayPoint_Check_Defect_Demo_Sheet.md - Defect 11](PayPoint_Check_Defect_Demo_Sheet.md#d11)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-033120** (BR53_TS1_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-033120.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033120.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 34 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-033126](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L8) | BR53_TS1_TC11 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-033127](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L9) | BR53_TS1_TC12 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-033131](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L13) | BR53_TS1_TC16 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-033143](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L24) | BR53_TS2_TC4 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-033149](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L30) | BR53_TS2_TC10 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-033150](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L31) | BR53_TS2_TC11 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-033154](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L35) | BR53_TS2_TC15 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-033164](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L44) | BR53_TS3_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-033171](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L49) | BR53_TS3_TC6 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-033175](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L53) | BR53_TS3_TC10 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-033195](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L70) | BR53_TS4_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-033202](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L75) | BR53_TS4_TC6 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-033206](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L79) | BR53_TS4_TC10 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-033215](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L85) | BR53_TS5_TC2 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-033222](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L90) | BR53_TS5_TC7 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-033227](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L94) | BR53_TS5_TC11 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-033229](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L95) | BR53_TS5_TC12 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved |
| [TC-033236](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L100) | BR53_TS6_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-033243](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L105) | BR53_TS6_TC6 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-033247](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L109) | BR53_TS6_TC10 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-033256](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L115) | BR53_TS7_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-033263](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L120) | BR53_TS7_TC6 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-033267](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L124) | BR53_TS7_TC10 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-033276](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L130) | BR53_TS8_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-033283](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L135) | BR53_TS8_TC6 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-033287](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L139) | BR53_TS8_TC10 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-033320](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L168) | BR53_TS5_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined |
| [TC-033322](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L169) | BR53_TS1_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-033323](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L170) | BR53_TS1_TC2 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-033324](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L171) | BR53_TS2_TC1 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-033327](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L172) | BR53_TS41_TC1 | BUYPASS ATL105 PayPoint Check SAMPLE Petroleum POS Manual / Keyed Purchase/Capture Required field Prompt Code omitted → declined |
| [TC-033328](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L173) | BR53_TS37_TC2 | BUYPASS ATL105 PayPoint Check SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-033329](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L174) | BR53_TS38_TC1 | BUYPASS ATL105 PayPoint Check SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Prompt Code one byte over its documented maximum length (4) → declined |
| [TC-033331](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L175) | BR53_TS37_TC1 | BUYPASS ATL105 PayPoint Check SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |

</details>

<a id="p9"></a>

### 9. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [PayPoint_Check_Defect_Demo_Sheet.md - Defect 11](PayPoint_Check_Defect_Demo_Sheet.md#d11)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-033333** (BR53_TS1_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 177](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L177)) |
| **Test data** | step 1: [TD-TC-033333.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_data/TD-TC-033333.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 177](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_check/test_cases/test_cases.jsonl#L177)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `paypoint_check:main:20261130-173856-9c451f` (validated 2026-11-30T17:39, status `finalized`).
- Only defects are listed. Not listed here: 2 points to confirm with BUYPASS / SME (16 test cases), 6 kinds of value awaited from the client or at run time (176 test cases), 6 findings the AI review checked and rejected (6 test cases), 28 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [PayPoint_Check_Defect_Demo_Sheet.md](PayPoint_Check_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key paypoint_check:main:20261130-173856-9c451f`
