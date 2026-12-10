# Bank of America Direct PINless run 65BR-27-11 - defects explained simply

This is the easy-read version of [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `bank_of_america_direct_pinless_debit`, main part, 279 test cases · run key `bank_of_america_direct_pinless_debit:main:20261130-173506-14ed6d` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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
| 1 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-030969 | 20 | confirmed |
| 2 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p2) | High | TC-030939 | 173 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-030952 | 63 | not reviewed - the same finding was sent to BUYPASS / SME on TC-030951 |
| 4 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-031135 | 5 | not reviewed - the same finding was rejected on TC-031134 |
| 5 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p5) | High | TC-030952 | 54 | not reviewed - the same finding was sent to BUYPASS / SME on TC-030951 |
| 6 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-031125 | 20 | not reviewed - the same finding was rejected on TC-031123 |
| 7 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-031034 | 2 | not reviewed |
| 8 | [Expected Response Code not stated for a step, or several codes accepted](#p8) | Medium | TC-030956 | 67 | not reviewed - the same finding was sent to BUYPASS / SME on TC-031034 |
| 9 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p9) | Low | TC-030940 | 31 | not reviewed |
| 10 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-031244 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 20 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md - Defect 2](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-030969** (BR47_TS1_TC33) - BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined ([test case line 31](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L31)) |
| **Test data** | **step 1: [TD-TC-030969.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030969.json)** |
| **Where is the issue** | step 1, [TD-TC-030969.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030969.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C2: Opened TD-TC-030969.json. This test of Bank of America Direct PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 193 files. |

**The test data lines - actual, then expected** (`TD-TC-030969.json`):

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
| [TC-031000](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L62) | BR47_TS2_TC32 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined |
| [TC-031028](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L87) | BR47_TS3_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-031033](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L91) | BR47_TS3_TC28 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-031035](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L93) | BR47_TS3_TC30 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-031037](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L95) | BR47_TS3_TC32 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-031065](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L120) | BR47_TS4_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-031093](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L144) | BR47_TS5_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-031121](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L168) | BR47_TS6_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-031148](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L191) | BR47_TS7_TC23 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-031177](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L216) | BR47_TS8_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-031182](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L220) | BR47_TS9_TC5 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined |
| [TC-031186](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L224) | BR47_TS10_TC4 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined |
| [TC-031189](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L227) | BR47_TS11_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-031192](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L230) | BR47_TS12_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-031195](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L233) | BR47_TS13_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-031198](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L236) | BR47_TS14_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-031201](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L239) | BR47_TS15_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-031204](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L242) | BR47_TS16_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-031244](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L279) | BR47_TS1_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p2"></a>

### 2. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 173 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md - Defect 6](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-030939** (BR47_TS1_TC3) - BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved ([test case line 1](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L1)) |
| **Test data** | **step 1: [TD-TC-030939.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030939.json)** |
| **Where is the issue** | step 1, [TD-TC-030939.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030939.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C5: Opened TD-TC-030939.json. This test of Bank of America Direct PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 193 files. |

**The test data lines - actual, then expected** (`TD-TC-030939.json`):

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

TC-030940 (BR47_TS1_TC4), TC-030941 (BR47_TS1_TC5), TC-030942 (BR47_TS1_TC6), TC-030943 (BR47_TS1_TC7), TC-030944 (BR47_TS1_TC8), TC-030945 (BR47_TS1_TC9), TC-030946 (BR47_TS1_TC10), TC-030947 (BR47_TS1_TC11), TC-030948 (BR47_TS1_TC12), TC-030949 (BR47_TS1_TC13), TC-030950 (BR47_TS1_TC14), TC-030953 (BR47_TS1_TC17), TC-030954 (BR47_TS1_TC18), TC-030955 (BR47_TS1_TC19), TC-030963 (BR47_TS1_TC27), TC-030964 (BR47_TS1_TC28), TC-030965 (BR47_TS1_TC29), TC-030966 (BR47_TS1_TC30), TC-030967 (BR47_TS1_TC31), TC-030968 (BR47_TS1_TC32), TC-030970 (BR47_TS1_TC34), TC-030971 (BR47_TS2_TC3), TC-030972 (BR47_TS2_TC4), TC-030973 (BR47_TS2_TC5), TC-030974 (BR47_TS2_TC6), TC-030975 (BR47_TS2_TC7), TC-030976 (BR47_TS2_TC8), TC-030977 (BR47_TS2_TC9), TC-030978 (BR47_TS2_TC10), TC-030979 (BR47_TS2_TC11), TC-030980 (BR47_TS2_TC12), TC-030981 (BR47_TS2_TC13), TC-030982 (BR47_TS2_TC14), TC-030985 (BR47_TS2_TC17), TC-030986 (BR47_TS2_TC18), TC-030987 (BR47_TS2_TC19), TC-030988 (BR47_TS2_TC20), TC-030996 (BR47_TS2_TC28), TC-030997 (BR47_TS2_TC29), TC-030998 (BR47_TS2_TC30), TC-030999 (BR47_TS2_TC31), TC-031001 (BR47_TS2_TC33), TC-031002 (BR47_TS3_TC1), TC-031004 (BR47_TS3_TC2), TC-031005 (BR47_TS3_TC3), TC-031006 (BR47_TS3_TC4), TC-031007 (BR47_TS3_TC5), TC-031009 (BR47_TS3_TC6), TC-031010 (BR47_TS3_TC7), TC-031011 (BR47_TS3_TC8), TC-031012 (BR47_TS3_TC9), TC-031015 (BR47_TS3_TC12), TC-031017 (BR47_TS3_TC13), TC-031025 (BR47_TS3_TC21), TC-031026 (BR47_TS3_TC22), TC-031027 (BR47_TS3_TC23), TC-031030 (BR47_TS3_TC25), TC-031031 (BR47_TS3_TC26), TC-031032 (BR47_TS3_TC27), TC-031034 (BR47_TS3_TC29), TC-031036 (BR47_TS3_TC31), TC-031038 (BR47_TS3_TC33), TC-031039 (BR47_TS4_TC1), TC-031041 (BR47_TS4_TC2), TC-031042 (BR47_TS4_TC3), TC-031043 (BR47_TS4_TC4), TC-031044 (BR47_TS4_TC5), TC-031046 (BR47_TS4_TC6), TC-031047 (BR47_TS4_TC7), TC-031048 (BR47_TS4_TC8), TC-031049 (BR47_TS4_TC9), TC-031052 (BR47_TS4_TC12), TC-031054 (BR47_TS4_TC13), TC-031062 (BR47_TS4_TC21), TC-031063 (BR47_TS4_TC22), TC-031064 (BR47_TS4_TC23), TC-031067 (BR47_TS5_TC1), TC-031069 (BR47_TS5_TC2), TC-031070 (BR47_TS5_TC3), TC-031071 (BR47_TS5_TC4), TC-031072 (BR47_TS5_TC5), TC-031074 (BR47_TS5_TC6), TC-031075 (BR47_TS5_TC7), TC-031076 (BR47_TS5_TC8), TC-031077 (BR47_TS5_TC9), TC-031080 (BR47_TS5_TC12), TC-031082 (BR47_TS5_TC13), TC-031090 (BR47_TS5_TC21), TC-031091 (BR47_TS5_TC22), TC-031092 (BR47_TS5_TC23), TC-031095 (BR47_TS6_TC1), TC-031097 (BR47_TS6_TC2), TC-031098 (BR47_TS6_TC3), TC-031099 (BR47_TS6_TC4), TC-031100 (BR47_TS6_TC5), TC-031102 (BR47_TS6_TC6), TC-031103 (BR47_TS6_TC7), TC-031104 (BR47_TS6_TC8), TC-031105 (BR47_TS6_TC9), TC-031108 (BR47_TS6_TC12), TC-031110 (BR47_TS6_TC13), TC-031118 (BR47_TS6_TC21), TC-031119 (BR47_TS6_TC22), TC-031120 (BR47_TS6_TC23), TC-031123 (BR47_TS7_TC1), TC-031125 (BR47_TS7_TC2), TC-031126 (BR47_TS7_TC3), TC-031127 (BR47_TS7_TC4), TC-031128 (BR47_TS7_TC5), TC-031130 (BR47_TS7_TC6), TC-031131 (BR47_TS7_TC7), TC-031132 (BR47_TS7_TC8), TC-031133 (BR47_TS7_TC9), TC-031136 (BR47_TS7_TC12), TC-031137 (BR47_TS7_TC13), TC-031145 (BR47_TS7_TC21), TC-031146 (BR47_TS7_TC22), TC-031150 (BR47_TS7_TC24), TC-031151 (BR47_TS8_TC1), TC-031153 (BR47_TS8_TC2), TC-031154 (BR47_TS8_TC3), TC-031155 (BR47_TS8_TC4), TC-031156 (BR47_TS8_TC5), TC-031158 (BR47_TS8_TC6), TC-031159 (BR47_TS8_TC7), TC-031160 (BR47_TS8_TC8), TC-031161 (BR47_TS8_TC9), TC-031164 (BR47_TS8_TC12), TC-031166 (BR47_TS8_TC13), TC-031174 (BR47_TS8_TC21), TC-031175 (BR47_TS8_TC22), TC-031176 (BR47_TS8_TC23), TC-031179 (BR47_TS9_TC2), TC-031181 (BR47_TS9_TC4), TC-031183 (BR47_TS10_TC1), TC-031185 (BR47_TS10_TC3), TC-031187 (BR47_TS11_TC1), TC-031190 (BR47_TS12_TC1), TC-031193 (BR47_TS13_TC1), TC-031196 (BR47_TS14_TC1), TC-031199 (BR47_TS15_TC1), TC-031202 (BR47_TS16_TC1), TC-031205 (BR47_TS17_TC1), TC-031206 (BR47_TS18_TC1), TC-031207 (BR47_TS19_TC1), TC-031208 (BR47_TS20_TC1), TC-031209 (BR47_TS21_TC1), TC-031210 (BR47_TS22_TC1), TC-031211 (BR47_TS23_TC1), TC-031212 (BR47_TS66_TC2), TC-031213 (BR47_TS66_TC3), TC-031214 (BR47_TS67_TC1), TC-031215 (BR47_TS67_TC2), TC-031216 (BR47_TS68_TC1), TC-031217 (BR47_TS69_TC1), TC-031218 (BR47_TS70_TC1), TC-031219 (BR47_TS71_TC1), TC-031220 (BR47_TS72_TC1), TC-031221 (BR47_TS73_TC1), TC-031222 (BR47_TS74_TC2), TC-031223 (BR47_TS75_TC1), TC-031224 (BR47_TS76_TC1), TC-031225 (BR47_TS77_TC1), TC-031226 (BR47_TS78_TC1), TC-031227 (BR47_TS79_TC1), TC-031228 (BR47_TS80_TC1), TC-031229 (BR47_TS81_TC1), TC-031230 (BR47_TS82_TC1), TC-031231 (BR47_TS83_TC1), TC-031232 (BR47_TS84_TC1), TC-031233 (BR47_TS85_TC1), TC-031234 (BR47_TS86_TC1)

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 63 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md - Defect 1](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-030952** (BR47_TS1_TC16) - BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-030952.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030952.step1.purchase.json) · **step 2: [TD-TC-030952.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030952.step2.timeout-reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-030952.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030952.step2.timeout-reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0128` |
| **Expected** | `CardDiscretionaryBlockData` = `2801` - the expiry as YYMM (the original's MMYY `0128` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0128' (January 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2801'; the file repeats '0128', which read as YYMM is month '28' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-030952.step2.timeout-reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0128",
// expected
"CardDiscretionaryBlockData": "2801",  // INFO: the wire message sends AccountNumber '=' this value: 5561810900351307=0128; D-16: expiry as YYMM - the original's MMYY 0128 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-030951 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-030951.step1.purchase.json and TD-TC-030951.step2.timeout-reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0932) and repeats 0932, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for PINless POS Debit card processing; that statement is not generalized to Bank of America Direct PINless. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 62 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030956](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L18) | BR47_TS1_TC20 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030957](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L19) | BR47_TS1_TC21 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030958](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L20) | BR47_TS1_TC22 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030959](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L21) | BR47_TS1_TC23 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030960](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L22) | BR47_TS1_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030961](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L23) | BR47_TS1_TC25 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030983](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L45) | BR47_TS2_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030984](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L46) | BR47_TS2_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030989](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L51) | BR47_TS2_TC21 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030990](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L52) | BR47_TS2_TC22 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030991](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L53) | BR47_TS2_TC23 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030992](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L54) | BR47_TS2_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030993](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L55) | BR47_TS2_TC25 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030994](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L56) | BR47_TS2_TC26 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031013](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L73) | BR47_TS3_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031014](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L74) | BR47_TS3_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031018](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L77) | BR47_TS3_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031019](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L78) | BR47_TS3_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031020](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L79) | BR47_TS3_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031021](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L80) | BR47_TS3_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031022](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L81) | BR47_TS3_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031023](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L82) | BR47_TS3_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031050](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L106) | BR47_TS4_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031051](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L107) | BR47_TS4_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031055](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L110) | BR47_TS4_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031056](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L111) | BR47_TS4_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031057](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L112) | BR47_TS4_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031058](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L113) | BR47_TS4_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031059](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L114) | BR47_TS4_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031060](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L115) | BR47_TS4_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031078](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L130) | BR47_TS5_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031079](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L131) | BR47_TS5_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031083](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L134) | BR47_TS5_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031084](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L135) | BR47_TS5_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031085](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L136) | BR47_TS5_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031086](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L137) | BR47_TS5_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031087](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L138) | BR47_TS5_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031088](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L139) | BR47_TS5_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031106](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L154) | BR47_TS6_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031107](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L155) | BR47_TS6_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031111](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L158) | BR47_TS6_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031112](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L159) | BR47_TS6_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031113](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L160) | BR47_TS6_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031114](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L161) | BR47_TS6_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031115](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L162) | BR47_TS6_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031116](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L163) | BR47_TS6_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031134](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L178) | BR47_TS7_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031135](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L179) | BR47_TS7_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031138](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L182) | BR47_TS7_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031139](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L183) | BR47_TS7_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031140](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L184) | BR47_TS7_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031141](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L185) | BR47_TS7_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031142](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L186) | BR47_TS7_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031143](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L187) | BR47_TS7_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031162](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L202) | BR47_TS8_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031163](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L203) | BR47_TS8_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031167](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L206) | BR47_TS8_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031168](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L207) | BR47_TS8_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031169](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L208) | BR47_TS8_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031170](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L209) | BR47_TS8_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031171](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L210) | BR47_TS8_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031172](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L211) | BR47_TS8_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |

</details>

<a id="p4"></a>

### 4. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md - Defect 2](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-031135** (BR47_TS7_TC11) - BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 179](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L179)) |
| **Test data** | **step 1: [TD-TC-031135.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-031135.step1.purchase.json)** · **step 2: [TD-TC-031135.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-031135.step2.timeout-reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-031135.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-031135.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-031135.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-031134 and rejected it (high confidence): Additional review of easy-read card P4 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-031134.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Bank of America Direct PINless test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-031139](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L183) | BR47_TS7_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031140](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L184) | BR47_TS7_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031148](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L191) | BR47_TS7_TC23 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-031201](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L239) | BR47_TS15_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |

</details>

<a id="p5"></a>

### 5. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 54 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md - Defect 3](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#d3)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-030952** (BR47_TS1_TC16) - BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L14)) |
| **Test data** | **step 1: [TD-TC-030952.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030952.step1.purchase.json)** · step 2: [TD-TC-030952.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030952.step2.timeout-reversal.json) |
| **Where is the issue** | step 1, [TD-TC-030952.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030952.step1.purchase.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0128` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '0128' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-030952.step1.purchase.json`):

```jsonc
// line 7 - actual
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// line 15 - actual
"CardDiscretionaryBlockData": "0128",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2801 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2801 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-030951 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C3: Opened TD-TC-030951.step1.purchase.json (line 15) and the sidecar. The request is a contact chip test (Table 005 = 051, a negative test: Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined). The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 53 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030956](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L18) | BR47_TS1_TC20 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030957](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L19) | BR47_TS1_TC21 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030958](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L20) | BR47_TS1_TC22 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030959](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L21) | BR47_TS1_TC23 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030960](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L22) | BR47_TS1_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030961](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L23) | BR47_TS1_TC25 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030962](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L24) | BR47_TS1_TC26 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030983](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L45) | BR47_TS2_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030984](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L46) | BR47_TS2_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030989](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L51) | BR47_TS2_TC21 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030990](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L52) | BR47_TS2_TC22 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030991](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L53) | BR47_TS2_TC23 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030992](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L54) | BR47_TS2_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030993](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L55) | BR47_TS2_TC25 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030994](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L56) | BR47_TS2_TC26 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030995](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L57) | BR47_TS2_TC27 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031013](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L73) | BR47_TS3_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031014](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L74) | BR47_TS3_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031018](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L77) | BR47_TS3_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031019](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L78) | BR47_TS3_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031020](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L79) | BR47_TS3_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031021](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L80) | BR47_TS3_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031022](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L81) | BR47_TS3_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031023](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L82) | BR47_TS3_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031024](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L83) | BR47_TS3_TC20 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031050](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L106) | BR47_TS4_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031051](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L107) | BR47_TS4_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031055](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L110) | BR47_TS4_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031056](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L111) | BR47_TS4_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031057](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L112) | BR47_TS4_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031058](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L113) | BR47_TS4_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031059](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L114) | BR47_TS4_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031060](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L115) | BR47_TS4_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031061](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L116) | BR47_TS4_TC20 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031162](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L202) | BR47_TS8_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-031163](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L203) | BR47_TS8_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-031167](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L206) | BR47_TS8_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031168](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L207) | BR47_TS8_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031169](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L208) | BR47_TS8_TC16 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-031170](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L209) | BR47_TS8_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031171](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L210) | BR47_TS8_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031172](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L211) | BR47_TS8_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031173](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L212) | BR47_TS8_TC20 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031180](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L218) | BR47_TS9_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031184](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L222) | BR47_TS10_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031188](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L226) | BR47_TS11_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L229) | BR47_TS12_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031203](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L241) | BR47_TS16_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031235](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L273) | BR47_TS1_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-031236](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L274) | BR47_TS2_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-031237](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L275) | BR47_TS2_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-031240](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L276) | BR47_TS66_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-031241](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L277) | BR47_TS74_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p6"></a>

### 6. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 20 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md - Defect 6](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-031125** (BR47_TS7_TC2) - BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 170](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L170)) |
| **Test data** | **step 1: [TD-TC-031125.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-031125.json)** |
| **Where is the issue** | step 1, [TD-TC-031125.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-031125.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-031125.json`):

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

**Note:** the AI review checked this same validator finding on TC-031123 and rejected it (high confidence): Additional review of easy-read card P6 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-031123.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Bank of America Direct PINless test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 19 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-031126](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L171) | BR47_TS7_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-031127](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L172) | BR47_TS7_TC4 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-031128](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L173) | BR47_TS7_TC5 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-031130](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L174) | BR47_TS7_TC6 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-031131](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L175) | BR47_TS7_TC7 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-031132](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L176) | BR47_TS7_TC8 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-031133](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L177) | BR47_TS7_TC9 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-031136](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L180) | BR47_TS7_TC12 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-031137](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L181) | BR47_TS7_TC13 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-031138](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L182) | BR47_TS7_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031141](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L185) | BR47_TS7_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031142](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L186) | BR47_TS7_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031143](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L187) | BR47_TS7_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031144](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L188) | BR47_TS7_TC20 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-031145](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L189) | BR47_TS7_TC21 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-031146](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L190) | BR47_TS7_TC22 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-031150](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L192) | BR47_TS7_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-031199](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L237) | BR47_TS15_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-031200](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L238) | BR47_TS15_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p7"></a>

### 7. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md - Defect 6](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-031034** (BR47_TS3_TC29) - BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved ([test case line 92](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L92)) |
| **Test data** | **step 1: [TD-TC-031034.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-031034.json)** |
| **Where is the issue** | step 1, [TD-TC-031034.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-031034.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a reversal. |

**The test data lines - actual, then expected** (`TD-TC-031034.json`):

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
| [TC-031036](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L94) | BR47_TS3_TC31 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p8"></a>

### 8. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 67 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md - Defect 11](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-030956** (BR47_TS1_TC20) - BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] ([test case line 18](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L18)) |
| **Test data** | step 1: [TD-TC-030956.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030956.step1.purchase.json) · step 2: [TD-TC-030956.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030956.step2.timeout-reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 18](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L18)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-031034 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-031034.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 66 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030957](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L19) | BR47_TS1_TC21 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030959](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L21) | BR47_TS1_TC23 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030960](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L22) | BR47_TS1_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030961](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L23) | BR47_TS1_TC25 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030989](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L51) | BR47_TS2_TC21 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030990](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L52) | BR47_TS2_TC22 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030992](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L54) | BR47_TS2_TC24 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030993](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L55) | BR47_TS2_TC25 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030994](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L56) | BR47_TS2_TC26 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031018](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L77) | BR47_TS3_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031019](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L78) | BR47_TS3_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031021](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L80) | BR47_TS3_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031022](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L81) | BR47_TS3_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031023](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L82) | BR47_TS3_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031036](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L94) | BR47_TS3_TC31 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-031038](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L96) | BR47_TS3_TC33 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-031055](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L110) | BR47_TS4_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031056](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L111) | BR47_TS4_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031058](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L113) | BR47_TS4_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031059](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L114) | BR47_TS4_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031060](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L115) | BR47_TS4_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031083](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L134) | BR47_TS5_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031084](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L135) | BR47_TS5_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031086](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L137) | BR47_TS5_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031087](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L138) | BR47_TS5_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031088](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L139) | BR47_TS5_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031111](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L158) | BR47_TS6_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031112](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L159) | BR47_TS6_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031114](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L161) | BR47_TS6_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031115](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L162) | BR47_TS6_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031116](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L163) | BR47_TS6_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031138](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L182) | BR47_TS7_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031139](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L183) | BR47_TS7_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031141](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L185) | BR47_TS7_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031142](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L186) | BR47_TS7_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031143](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L187) | BR47_TS7_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031167](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L206) | BR47_TS8_TC14 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-031168](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L207) | BR47_TS8_TC15 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-031170](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L209) | BR47_TS8_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-031171](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L210) | BR47_TS8_TC18 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-031172](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L211) | BR47_TS8_TC19 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-031179](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L217) | BR47_TS9_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved |
| [TC-031180](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L218) | BR47_TS9_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031181](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L219) | BR47_TS9_TC4 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-031183](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L221) | BR47_TS10_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved |
| [TC-031184](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L222) | BR47_TS10_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031185](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L223) | BR47_TS10_TC3 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-031187](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L225) | BR47_TS11_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-031188](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L226) | BR47_TS11_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031190](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L228) | BR47_TS12_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-031191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L229) | BR47_TS12_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031193](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L231) | BR47_TS13_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-031194](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L232) | BR47_TS13_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031196](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L234) | BR47_TS14_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-031197](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L235) | BR47_TS14_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031199](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L237) | BR47_TS15_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-031200](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L238) | BR47_TS15_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031202](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L240) | BR47_TS16_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-031203](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L241) | BR47_TS16_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-031221](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L259) | BR47_TS73_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Merchandise Return → approved |
| [TC-031222](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L260) | BR47_TS74_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return → approved |
| [TC-031223](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L261) | BR47_TS75_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-031224](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L262) | BR47_TS76_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-031225](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L263) | BR47_TS77_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-031226](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L264) | BR47_TS78_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-031227](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L265) | BR47_TS79_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p9"></a>

### 9. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 31 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md - Defect 14](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-030940** (BR47_TS1_TC4) - BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-030940.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-030940.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 30 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030946](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L8) | BR47_TS1_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-030947](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L9) | BR47_TS1_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-030953](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L15) | BR47_TS1_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-030972](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L34) | BR47_TS2_TC4 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-030978](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L40) | BR47_TS2_TC10 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-030979](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L41) | BR47_TS2_TC11 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-030985](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L47) | BR47_TS2_TC17 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-031002](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L64) | BR47_TS3_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-031009](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L69) | BR47_TS3_TC6 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-031015](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L75) | BR47_TS3_TC12 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-031039](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L97) | BR47_TS4_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-031046](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L102) | BR47_TS4_TC6 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-031052](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L108) | BR47_TS4_TC12 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-031067](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L121) | BR47_TS5_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-031074](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L126) | BR47_TS5_TC6 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-031080](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L132) | BR47_TS5_TC12 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-031095](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L145) | BR47_TS6_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-031102](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L150) | BR47_TS6_TC6 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-031108](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L156) | BR47_TS6_TC12 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-031123](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L169) | BR47_TS7_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-031130](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L174) | BR47_TS7_TC6 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-031136](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L180) | BR47_TS7_TC12 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-031151](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L193) | BR47_TS8_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-031158](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L198) | BR47_TS8_TC6 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-031164](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L204) | BR47_TS8_TC12 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-031235](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L273) | BR47_TS1_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-031236](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L274) | BR47_TS2_TC2 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-031237](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L275) | BR47_TS2_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-031240](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L276) | BR47_TS66_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-031241](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L277) | BR47_TS74_TC1 | BUYPASS ATL105 Bank of America Direct PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p10"></a>

### 10. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md - Defect 14](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-031244** (BR47_TS1_TC2) - BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 279](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L279)) |
| **Test data** | step 1: [TD-TC-031244.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_data/TD-TC-031244.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 279](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L279)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `bank_of_america_direct_pinless_debit:main:20261130-173506-14ed6d` (validated 2026-11-30T17:35, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (43 test cases), 6 kinds of value awaited from the client or at run time (278 test cases), 4 findings the AI review checked and rejected (4 test cases), 129 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md](Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key bank_of_america_direct_pinless_debit:main:20261130-173506-14ed6d`
