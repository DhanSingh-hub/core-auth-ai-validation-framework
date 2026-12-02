# Accel PINless run 65BR-27-11 - defects explained simply

This is the easy-read version of [Accel_PINless_Defect_Demo_Sheet.md](Accel_PINless_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `accel_pinless_debit`, main part, 279 test cases · run key `accel_pinless_debit:main:20261130-173706-439654` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**10 defects** in 275 test cases of the 279 test cases of this part · priority High 7 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-020005 | 20 | confirmed |
| 2 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p2) | High | TC-019975 | 173 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-019988 | 63 | not reviewed - the same finding was sent to BUYPASS / SME on TC-019987 |
| 4 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-020171 | 5 | not reviewed - the same finding was rejected on TC-020170 |
| 5 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p5) | High | TC-019988 | 54 | not reviewed - the same finding was sent to BUYPASS / SME on TC-019987 |
| 6 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-020161 | 20 | not reviewed - the same finding was rejected on TC-020159 |
| 7 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-020070 | 2 | not reviewed |
| 8 | [Expected Response Code not stated for a step, or several codes accepted](#p8) | Medium | TC-019992 | 67 | not reviewed - the same finding was sent to BUYPASS / SME on TC-020070 |
| 9 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p9) | Low | TC-019976 | 31 | not reviewed |
| 10 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-020280 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 20 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Accel_PINless_Defect_Demo_Sheet.md - Defect 2](Accel_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-020005** (BR20_TS1_TC33) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined ([test case line 31](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L31)) |
| **Test data** | **step 1: [TD-TC-020005.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020005.json)** |
| **Where is the issue** | step 1, [TD-TC-020005.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020005.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C2: Opened TD-TC-020005.json. This test of Accel PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 193 files. |

**The test data lines - actual, then expected** (`TD-TC-020005.json`):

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
- **ATL105 2026-3, PDF p.104** [AI review]: "Card must be issued by a supported Debit network" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=104)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

<details><summary>The other 19 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020036](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L62) | BR20_TS2_TC32 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined |
| [TC-020064](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L87) | BR20_TS3_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-020069](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L91) | BR20_TS3_TC28 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-020071](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L93) | BR20_TS3_TC30 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-020073](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L95) | BR20_TS3_TC32 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-020101](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L120) | BR20_TS4_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-020129](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L144) | BR20_TS5_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-020157](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L168) | BR20_TS6_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-020184](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L191) | BR20_TS7_TC23 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-020213](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L216) | BR20_TS8_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-020218](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L220) | BR20_TS9_TC5 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined |
| [TC-020222](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L224) | BR20_TS10_TC4 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined |
| [TC-020225](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L227) | BR20_TS11_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-020228](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L230) | BR20_TS12_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-020231](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L233) | BR20_TS13_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-020234](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L236) | BR20_TS14_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-020237](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L239) | BR20_TS15_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-020240](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L242) | BR20_TS16_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-020280](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L279) | BR20_TS1_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p2"></a>

### 2. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 173 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Accel_PINless_Defect_Demo_Sheet.md - Defect 6](Accel_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-019975** (BR20_TS1_TC3) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved ([test case line 1](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L1)) |
| **Test data** | **step 1: [TD-TC-019975.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019975.json)** |
| **Where is the issue** | step 1, [TD-TC-019975.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019975.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C5: Opened TD-TC-019975.json. This test of Accel PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 193 files. |

**The test data lines - actual, then expected** (`TD-TC-019975.json`):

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
- **ATL105 2026-3, PDF p.104** [AI review]: "Card must be issued by a supported Debit network" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=104)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

<details><summary>The other 172 test cases with the same defect (ids only - click to open)</summary>

TC-019976 (BR20_TS1_TC4), TC-019977 (BR20_TS1_TC5), TC-019978 (BR20_TS1_TC6), TC-019979 (BR20_TS1_TC7), TC-019980 (BR20_TS1_TC8), TC-019981 (BR20_TS1_TC9), TC-019982 (BR20_TS1_TC10), TC-019983 (BR20_TS1_TC11), TC-019984 (BR20_TS1_TC12), TC-019985 (BR20_TS1_TC13), TC-019986 (BR20_TS1_TC14), TC-019989 (BR20_TS1_TC17), TC-019990 (BR20_TS1_TC18), TC-019991 (BR20_TS1_TC19), TC-019999 (BR20_TS1_TC27), TC-020000 (BR20_TS1_TC28), TC-020001 (BR20_TS1_TC29), TC-020002 (BR20_TS1_TC30), TC-020003 (BR20_TS1_TC31), TC-020004 (BR20_TS1_TC32), TC-020006 (BR20_TS1_TC34), TC-020007 (BR20_TS2_TC3), TC-020008 (BR20_TS2_TC4), TC-020009 (BR20_TS2_TC5), TC-020010 (BR20_TS2_TC6), TC-020011 (BR20_TS2_TC7), TC-020012 (BR20_TS2_TC8), TC-020013 (BR20_TS2_TC9), TC-020014 (BR20_TS2_TC10), TC-020015 (BR20_TS2_TC11), TC-020016 (BR20_TS2_TC12), TC-020017 (BR20_TS2_TC13), TC-020018 (BR20_TS2_TC14), TC-020021 (BR20_TS2_TC17), TC-020022 (BR20_TS2_TC18), TC-020023 (BR20_TS2_TC19), TC-020024 (BR20_TS2_TC20), TC-020032 (BR20_TS2_TC28), TC-020033 (BR20_TS2_TC29), TC-020034 (BR20_TS2_TC30), TC-020035 (BR20_TS2_TC31), TC-020037 (BR20_TS2_TC33), TC-020038 (BR20_TS3_TC1), TC-020040 (BR20_TS3_TC2), TC-020041 (BR20_TS3_TC3), TC-020042 (BR20_TS3_TC4), TC-020043 (BR20_TS3_TC5), TC-020045 (BR20_TS3_TC6), TC-020046 (BR20_TS3_TC7), TC-020047 (BR20_TS3_TC8), TC-020048 (BR20_TS3_TC9), TC-020051 (BR20_TS3_TC12), TC-020053 (BR20_TS3_TC13), TC-020061 (BR20_TS3_TC21), TC-020062 (BR20_TS3_TC22), TC-020063 (BR20_TS3_TC23), TC-020066 (BR20_TS3_TC25), TC-020067 (BR20_TS3_TC26), TC-020068 (BR20_TS3_TC27), TC-020070 (BR20_TS3_TC29), TC-020072 (BR20_TS3_TC31), TC-020074 (BR20_TS3_TC33), TC-020075 (BR20_TS4_TC1), TC-020077 (BR20_TS4_TC2), TC-020078 (BR20_TS4_TC3), TC-020079 (BR20_TS4_TC4), TC-020080 (BR20_TS4_TC5), TC-020082 (BR20_TS4_TC6), TC-020083 (BR20_TS4_TC7), TC-020084 (BR20_TS4_TC8), TC-020085 (BR20_TS4_TC9), TC-020088 (BR20_TS4_TC12), TC-020090 (BR20_TS4_TC13), TC-020098 (BR20_TS4_TC21), TC-020099 (BR20_TS4_TC22), TC-020100 (BR20_TS4_TC23), TC-020103 (BR20_TS5_TC1), TC-020105 (BR20_TS5_TC2), TC-020106 (BR20_TS5_TC3), TC-020107 (BR20_TS5_TC4), TC-020108 (BR20_TS5_TC5), TC-020110 (BR20_TS5_TC6), TC-020111 (BR20_TS5_TC7), TC-020112 (BR20_TS5_TC8), TC-020113 (BR20_TS5_TC9), TC-020116 (BR20_TS5_TC12), TC-020118 (BR20_TS5_TC13), TC-020126 (BR20_TS5_TC21), TC-020127 (BR20_TS5_TC22), TC-020128 (BR20_TS5_TC23), TC-020131 (BR20_TS6_TC1), TC-020133 (BR20_TS6_TC2), TC-020134 (BR20_TS6_TC3), TC-020135 (BR20_TS6_TC4), TC-020136 (BR20_TS6_TC5), TC-020138 (BR20_TS6_TC6), TC-020139 (BR20_TS6_TC7), TC-020140 (BR20_TS6_TC8), TC-020141 (BR20_TS6_TC9), TC-020144 (BR20_TS6_TC12), TC-020146 (BR20_TS6_TC13), TC-020154 (BR20_TS6_TC21), TC-020155 (BR20_TS6_TC22), TC-020156 (BR20_TS6_TC23), TC-020159 (BR20_TS7_TC1), TC-020161 (BR20_TS7_TC2), TC-020162 (BR20_TS7_TC3), TC-020163 (BR20_TS7_TC4), TC-020164 (BR20_TS7_TC5), TC-020166 (BR20_TS7_TC6), TC-020167 (BR20_TS7_TC7), TC-020168 (BR20_TS7_TC8), TC-020169 (BR20_TS7_TC9), TC-020172 (BR20_TS7_TC12), TC-020173 (BR20_TS7_TC13), TC-020181 (BR20_TS7_TC21), TC-020182 (BR20_TS7_TC22), TC-020186 (BR20_TS7_TC24), TC-020187 (BR20_TS8_TC1), TC-020189 (BR20_TS8_TC2), TC-020190 (BR20_TS8_TC3), TC-020191 (BR20_TS8_TC4), TC-020192 (BR20_TS8_TC5), TC-020194 (BR20_TS8_TC6), TC-020195 (BR20_TS8_TC7), TC-020196 (BR20_TS8_TC8), TC-020197 (BR20_TS8_TC9), TC-020200 (BR20_TS8_TC12), TC-020202 (BR20_TS8_TC13), TC-020210 (BR20_TS8_TC21), TC-020211 (BR20_TS8_TC22), TC-020212 (BR20_TS8_TC23), TC-020215 (BR20_TS9_TC2), TC-020217 (BR20_TS9_TC4), TC-020219 (BR20_TS10_TC1), TC-020221 (BR20_TS10_TC3), TC-020223 (BR20_TS11_TC1), TC-020226 (BR20_TS12_TC1), TC-020229 (BR20_TS13_TC1), TC-020232 (BR20_TS14_TC1), TC-020235 (BR20_TS15_TC1), TC-020238 (BR20_TS16_TC1), TC-020241 (BR20_TS17_TC1), TC-020242 (BR20_TS18_TC1), TC-020243 (BR20_TS19_TC1), TC-020244 (BR20_TS20_TC1), TC-020245 (BR20_TS21_TC1), TC-020246 (BR20_TS22_TC1), TC-020247 (BR20_TS23_TC1), TC-020248 (BR20_TS66_TC2), TC-020249 (BR20_TS66_TC3), TC-020250 (BR20_TS67_TC1), TC-020251 (BR20_TS67_TC2), TC-020252 (BR20_TS68_TC1), TC-020253 (BR20_TS69_TC1), TC-020254 (BR20_TS70_TC1), TC-020255 (BR20_TS71_TC1), TC-020256 (BR20_TS72_TC1), TC-020257 (BR20_TS73_TC1), TC-020258 (BR20_TS74_TC2), TC-020259 (BR20_TS75_TC1), TC-020260 (BR20_TS76_TC1), TC-020261 (BR20_TS77_TC1), TC-020262 (BR20_TS78_TC1), TC-020263 (BR20_TS79_TC1), TC-020264 (BR20_TS80_TC1), TC-020265 (BR20_TS81_TC1), TC-020266 (BR20_TS82_TC1), TC-020267 (BR20_TS83_TC1), TC-020268 (BR20_TS84_TC1), TC-020269 (BR20_TS85_TC1), TC-020270 (BR20_TS86_TC1)

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 63 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Accel_PINless_Defect_Demo_Sheet.md - Defect 1](Accel_PINless_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-019988** (BR20_TS1_TC16) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-019988.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019988.step1.purchase.json) · **step 2: [TD-TC-019988.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019988.step2.timeout-reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-019988.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019988.step2.timeout-reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0832` |
| **Expected** | `CardDiscretionaryBlockData` = `3208` - the expiry as YYMM (the original's MMYY `0832` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0832' (August 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3208'; the file repeats '0832', which read as YYMM is month '32' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-019988.step2.timeout-reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0832",
// expected
"CardDiscretionaryBlockData": "3208",  // INFO: the wire message sends AccountNumber '=' this value: 5568486212406288=0832; D-16: expiry as YYMM - the original's MMYY 0832 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-019987 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-019987.step1.purchase.json and TD-TC-019987.step2.timeout-reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0132) and repeats 0132, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for PINless POS Debit card processing; that statement is not generalized to Accel PINless. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 62 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019992](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L18) | BR20_TS1_TC20 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-019993](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L19) | BR20_TS1_TC21 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019994](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L20) | BR20_TS1_TC22 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019995](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L21) | BR20_TS1_TC23 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-019996](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L22) | BR20_TS1_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-019997](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L23) | BR20_TS1_TC25 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020019](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L45) | BR20_TS2_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020020](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L46) | BR20_TS2_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020025](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L51) | BR20_TS2_TC21 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020026](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L52) | BR20_TS2_TC22 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020027](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L53) | BR20_TS2_TC23 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020028](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L54) | BR20_TS2_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020029](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L55) | BR20_TS2_TC25 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020030](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L56) | BR20_TS2_TC26 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020049](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L73) | BR20_TS3_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020050](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L74) | BR20_TS3_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020054](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L77) | BR20_TS3_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020055](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L78) | BR20_TS3_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020056](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L79) | BR20_TS3_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020057](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L80) | BR20_TS3_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020058](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L81) | BR20_TS3_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020059](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L82) | BR20_TS3_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020086](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L106) | BR20_TS4_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020087](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L107) | BR20_TS4_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020091](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L110) | BR20_TS4_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020092](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L111) | BR20_TS4_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020093](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L112) | BR20_TS4_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020094](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L113) | BR20_TS4_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020095](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L114) | BR20_TS4_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020096](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L115) | BR20_TS4_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020114](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L130) | BR20_TS5_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020115](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L131) | BR20_TS5_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020119](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L134) | BR20_TS5_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020120](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L135) | BR20_TS5_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020121](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L136) | BR20_TS5_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020122](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L137) | BR20_TS5_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020123](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L138) | BR20_TS5_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020124](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L139) | BR20_TS5_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020142](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L154) | BR20_TS6_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020143](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L155) | BR20_TS6_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020147](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L158) | BR20_TS6_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020148](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L159) | BR20_TS6_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020149](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L160) | BR20_TS6_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020150](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L161) | BR20_TS6_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020151](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L162) | BR20_TS6_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020152](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L163) | BR20_TS6_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020170](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L178) | BR20_TS7_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020171](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L179) | BR20_TS7_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020174](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L182) | BR20_TS7_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020175](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L183) | BR20_TS7_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020176](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L184) | BR20_TS7_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020177](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L185) | BR20_TS7_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020178](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L186) | BR20_TS7_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020179](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L187) | BR20_TS7_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020198](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L202) | BR20_TS8_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020199](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L203) | BR20_TS8_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020203](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L206) | BR20_TS8_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020204](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L207) | BR20_TS8_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020205](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L208) | BR20_TS8_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020206](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L209) | BR20_TS8_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020207](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L210) | BR20_TS8_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020208](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L211) | BR20_TS8_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |

</details>

<a id="p4"></a>

### 4. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Accel_PINless_Defect_Demo_Sheet.md - Defect 2](Accel_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-020171** (BR20_TS7_TC11) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 179](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L179)) |
| **Test data** | **step 1: [TD-TC-020171.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020171.step1.purchase.json)** · **step 2: [TD-TC-020171.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020171.step2.timeout-reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-020171.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020171.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-020171.step1.purchase.json`):

```jsonc
// line 27 - actual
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

**Note:** the AI review checked this same validator finding on TC-020170 and rejected it (high confidence): Additional review of easy-read card P4 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-020170.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Accel PINless test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020175](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L183) | BR20_TS7_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020176](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L184) | BR20_TS7_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020184](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L191) | BR20_TS7_TC23 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-020237](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L239) | BR20_TS15_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |

</details>

<a id="p5"></a>

### 5. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 54 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [Accel_PINless_Defect_Demo_Sheet.md - Defect 3](Accel_PINless_Defect_Demo_Sheet.md#d3)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-019988** (BR20_TS1_TC16) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L14)) |
| **Test data** | **step 1: [TD-TC-019988.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019988.step1.purchase.json)** · step 2: [TD-TC-019988.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019988.step2.timeout-reversal.json) |
| **Where is the issue** | step 1, [TD-TC-019988.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019988.step1.purchase.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0832` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '0832' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-019988.step1.purchase.json`):

```jsonc
// line 7 - actual
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// line 15 - actual
"CardDiscretionaryBlockData": "0832",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 3208 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3208 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-019987 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C3: Opened TD-TC-019987.step1.purchase.json (line 15) and the sidecar. The request is a contact chip test (Table 005 = 051, a negative test: Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined). The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 53 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019992](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L18) | BR20_TS1_TC20 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-019993](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L19) | BR20_TS1_TC21 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019994](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L20) | BR20_TS1_TC22 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019995](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L21) | BR20_TS1_TC23 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-019996](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L22) | BR20_TS1_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-019997](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L23) | BR20_TS1_TC25 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-019998](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L24) | BR20_TS1_TC26 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020019](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L45) | BR20_TS2_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020020](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L46) | BR20_TS2_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020025](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L51) | BR20_TS2_TC21 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020026](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L52) | BR20_TS2_TC22 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020027](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L53) | BR20_TS2_TC23 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020028](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L54) | BR20_TS2_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020029](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L55) | BR20_TS2_TC25 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020030](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L56) | BR20_TS2_TC26 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020031](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L57) | BR20_TS2_TC27 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020049](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L73) | BR20_TS3_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020050](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L74) | BR20_TS3_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020054](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L77) | BR20_TS3_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020055](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L78) | BR20_TS3_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020056](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L79) | BR20_TS3_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020057](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L80) | BR20_TS3_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020058](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L81) | BR20_TS3_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020059](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L82) | BR20_TS3_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020060](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L83) | BR20_TS3_TC20 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020086](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L106) | BR20_TS4_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020087](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L107) | BR20_TS4_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020091](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L110) | BR20_TS4_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020092](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L111) | BR20_TS4_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020093](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L112) | BR20_TS4_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020094](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L113) | BR20_TS4_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020095](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L114) | BR20_TS4_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020096](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L115) | BR20_TS4_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020097](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L116) | BR20_TS4_TC20 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020198](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L202) | BR20_TS8_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-020199](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L203) | BR20_TS8_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-020203](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L206) | BR20_TS8_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020204](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L207) | BR20_TS8_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020205](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L208) | BR20_TS8_TC16 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-020206](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L209) | BR20_TS8_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020207](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L210) | BR20_TS8_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020208](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L211) | BR20_TS8_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020209](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L212) | BR20_TS8_TC20 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020216](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L218) | BR20_TS9_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020220](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L222) | BR20_TS10_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020224](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L226) | BR20_TS11_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020227](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L229) | BR20_TS12_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020239](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L241) | BR20_TS16_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020271](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L273) | BR20_TS1_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-020272](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L274) | BR20_TS2_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-020273](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L275) | BR20_TS2_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-020276](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L276) | BR20_TS66_TC1 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-020277](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L277) | BR20_TS74_TC1 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p6"></a>

### 6. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 20 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Accel_PINless_Defect_Demo_Sheet.md - Defect 6](Accel_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-020161** (BR20_TS7_TC2) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 170](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L170)) |
| **Test data** | **step 1: [TD-TC-020161.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020161.json)** |
| **Where is the issue** | step 1, [TD-TC-020161.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020161.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-020161.json`):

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

**Note:** the AI review checked this same validator finding on TC-020159 and rejected it (high confidence): Additional review of easy-read card P6 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-020159.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Accel PINless test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 19 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-020162](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L171) | BR20_TS7_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-020163](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L172) | BR20_TS7_TC4 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-020164](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L173) | BR20_TS7_TC5 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-020166](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L174) | BR20_TS7_TC6 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-020167](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L175) | BR20_TS7_TC7 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-020168](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L176) | BR20_TS7_TC8 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-020169](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L177) | BR20_TS7_TC9 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-020172](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L180) | BR20_TS7_TC12 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-020173](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L181) | BR20_TS7_TC13 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-020174](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L182) | BR20_TS7_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020177](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L185) | BR20_TS7_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020178](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L186) | BR20_TS7_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020179](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L187) | BR20_TS7_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020180](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L188) | BR20_TS7_TC20 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-020181](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L189) | BR20_TS7_TC21 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-020182](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L190) | BR20_TS7_TC22 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-020186](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L192) | BR20_TS7_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-020235](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L237) | BR20_TS15_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-020236](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L238) | BR20_TS15_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p7"></a>

### 7. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [Accel_PINless_Defect_Demo_Sheet.md - Defect 6](Accel_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-020070** (BR20_TS3_TC29) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved ([test case line 92](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L92)) |
| **Test data** | **step 1: [TD-TC-020070.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020070.json)** |
| **Where is the issue** | step 1, [TD-TC-020070.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020070.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a reversal. |

**The test data lines - actual, then expected** (`TD-TC-020070.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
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
| [TC-020072](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L94) | BR20_TS3_TC31 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p8"></a>

### 8. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 67 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Accel_PINless_Defect_Demo_Sheet.md - Defect 11](Accel_PINless_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-019992** (BR20_TS1_TC20) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] ([test case line 18](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L18)) |
| **Test data** | step 1: [TD-TC-019992.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019992.step1.purchase.json) · step 2: [TD-TC-019992.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019992.step2.timeout-reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 18](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L18)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-020070 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-020070.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 66 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019993](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L19) | BR20_TS1_TC21 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019995](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L21) | BR20_TS1_TC23 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-019996](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L22) | BR20_TS1_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-019997](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L23) | BR20_TS1_TC25 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020025](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L51) | BR20_TS2_TC21 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020026](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L52) | BR20_TS2_TC22 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020028](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L54) | BR20_TS2_TC24 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020029](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L55) | BR20_TS2_TC25 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020030](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L56) | BR20_TS2_TC26 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020054](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L77) | BR20_TS3_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020055](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L78) | BR20_TS3_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020057](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L80) | BR20_TS3_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020058](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L81) | BR20_TS3_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020059](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L82) | BR20_TS3_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020072](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L94) | BR20_TS3_TC31 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-020074](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L96) | BR20_TS3_TC33 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-020091](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L110) | BR20_TS4_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020092](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L111) | BR20_TS4_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020094](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L113) | BR20_TS4_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020095](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L114) | BR20_TS4_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020096](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L115) | BR20_TS4_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020119](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L134) | BR20_TS5_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020120](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L135) | BR20_TS5_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020122](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L137) | BR20_TS5_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020123](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L138) | BR20_TS5_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020124](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L139) | BR20_TS5_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020147](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L158) | BR20_TS6_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020148](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L159) | BR20_TS6_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020150](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L161) | BR20_TS6_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020151](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L162) | BR20_TS6_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020152](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L163) | BR20_TS6_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020174](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L182) | BR20_TS7_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020175](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L183) | BR20_TS7_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020177](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L185) | BR20_TS7_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020178](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L186) | BR20_TS7_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020179](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L187) | BR20_TS7_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020203](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L206) | BR20_TS8_TC14 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-020204](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L207) | BR20_TS8_TC15 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-020206](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L209) | BR20_TS8_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-020207](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L210) | BR20_TS8_TC18 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-020208](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L211) | BR20_TS8_TC19 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-020215](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L217) | BR20_TS9_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved |
| [TC-020216](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L218) | BR20_TS9_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020217](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L219) | BR20_TS9_TC4 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-020219](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L221) | BR20_TS10_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved |
| [TC-020220](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L222) | BR20_TS10_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020221](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L223) | BR20_TS10_TC3 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-020223](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L225) | BR20_TS11_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-020224](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L226) | BR20_TS11_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020226](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L228) | BR20_TS12_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-020227](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L229) | BR20_TS12_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020229](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L231) | BR20_TS13_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-020230](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L232) | BR20_TS13_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020232](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L234) | BR20_TS14_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-020233](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L235) | BR20_TS14_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020235](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L237) | BR20_TS15_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-020236](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L238) | BR20_TS15_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020238](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L240) | BR20_TS16_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-020239](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L241) | BR20_TS16_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-020257](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L259) | BR20_TS73_TC1 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Merchandise Return → approved |
| [TC-020258](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L260) | BR20_TS74_TC2 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return → approved |
| [TC-020259](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L261) | BR20_TS75_TC1 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-020260](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L262) | BR20_TS76_TC1 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-020261](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L263) | BR20_TS77_TC1 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-020262](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L264) | BR20_TS78_TC1 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-020263](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L265) | BR20_TS79_TC1 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p9"></a>

### 9. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 31 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Accel_PINless_Defect_Demo_Sheet.md - Defect 14](Accel_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-019976** (BR20_TS1_TC4) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-019976.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-019976.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 30 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019982](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L8) | BR20_TS1_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-019983](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L9) | BR20_TS1_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-019989](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L15) | BR20_TS1_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-020008](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L34) | BR20_TS2_TC4 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-020014](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L40) | BR20_TS2_TC10 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-020015](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L41) | BR20_TS2_TC11 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-020021](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L47) | BR20_TS2_TC17 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-020038](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L64) | BR20_TS3_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-020045](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L69) | BR20_TS3_TC6 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-020051](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L75) | BR20_TS3_TC12 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-020075](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L97) | BR20_TS4_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-020082](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L102) | BR20_TS4_TC6 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-020088](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L108) | BR20_TS4_TC12 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-020103](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L121) | BR20_TS5_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-020110](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L126) | BR20_TS5_TC6 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-020116](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L132) | BR20_TS5_TC12 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-020131](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L145) | BR20_TS6_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-020138](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L150) | BR20_TS6_TC6 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-020144](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L156) | BR20_TS6_TC12 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-020159](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L169) | BR20_TS7_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-020166](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L174) | BR20_TS7_TC6 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-020172](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L180) | BR20_TS7_TC12 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-020187](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L193) | BR20_TS8_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-020194](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L198) | BR20_TS8_TC6 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-020200](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L204) | BR20_TS8_TC12 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-020271](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L273) | BR20_TS1_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-020272](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L274) | BR20_TS2_TC2 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-020273](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L275) | BR20_TS2_TC1 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-020276](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L276) | BR20_TS66_TC1 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-020277](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L277) | BR20_TS74_TC1 | BUYPASS ATL105 Accel PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p10"></a>

### 10. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [Accel_PINless_Defect_Demo_Sheet.md - Defect 14](Accel_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-020280** (BR20_TS1_TC2) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 279](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L279)) |
| **Test data** | step 1: [TD-TC-020280.json](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_data/TD-TC-020280.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 279](../../../../../../../Downloads/65_BR_dump_27_11/accel_pinless_debit/test_cases/test_cases.jsonl#L279)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `accel_pinless_debit:main:20261130-173706-439654` (validated 2026-11-30T17:37, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (43 test cases), 6 kinds of value awaited from the client or at run time (278 test cases), 4 findings the AI review checked and rejected (4 test cases), 129 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Accel_PINless_Defect_Demo_Sheet.md](Accel_PINless_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key accel_pinless_debit:main:20261130-173706-439654`
