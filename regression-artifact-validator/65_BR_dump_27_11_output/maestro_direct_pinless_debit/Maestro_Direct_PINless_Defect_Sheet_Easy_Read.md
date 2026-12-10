# Maestro Direct PINless run 65BR-27-11 - defects explained simply

This is the easy-read version of [Maestro_Direct_PINless_Defect_Demo_Sheet.md](Maestro_Direct_PINless_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `maestro_direct_pinless_debit`, main part, 288 test cases · run key `maestro_direct_pinless_debit:main:20261130-173255-a39ca0` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**10 defects** in 284 test cases of the 288 test cases of this part · priority High 7 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-029099 | 20 | confirmed |
| 2 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p2) | High | TC-029067 | 182 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-029081 | 63 | not reviewed - the same finding was sent to BUYPASS / SME on TC-029080 |
| 4 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-029275 | 6 | not reviewed |
| 5 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p5) | High | TC-029081 | 54 | not reviewed - the same finding was sent to BUYPASS / SME on TC-029080 |
| 6 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-029263 | 21 | not reviewed |
| 7 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-029168 | 2 | not reviewed |
| 8 | [Expected Response Code not stated for a step, or several codes accepted](#p8) | Medium | TC-029086 | 67 | not reviewed - the same finding was sent to BUYPASS / SME on TC-029168 |
| 9 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p9) | Low | TC-029068 | 33 | not reviewed |
| 10 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-029387 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 20 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Maestro_Direct_PINless_Defect_Demo_Sheet.md - Defect 2](Maestro_Direct_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-029099** (BR41_TS1_TC35) - BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined ([test case line 33](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L33)) |
| **Test data** | **step 1: [TD-TC-029099.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029099.json)** |
| **Where is the issue** | step 1, [TD-TC-029099.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029099.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C2: Opened TD-TC-029099.json. This test of Maestro Direct PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 202 files. |

**The test data lines - actual, then expected** (`TD-TC-029099.json`):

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
| [TC-029132](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L66) | BR41_TS2_TC34 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined |
| [TC-029162](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L92) | BR41_TS3_TC25 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-029167](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L96) | BR41_TS3_TC29 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-029169](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L98) | BR41_TS3_TC31 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-029171](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L100) | BR41_TS3_TC33 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-029201](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L126) | BR41_TS4_TC25 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-029231](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L151) | BR41_TS5_TC25 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-029261](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L176) | BR41_TS6_TC25 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-029289](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L199) | BR41_TS7_TC23 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-029320](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L225) | BR41_TS8_TC25 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-029325](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L229) | BR41_TS9_TC5 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined |
| [TC-029329](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L233) | BR41_TS10_TC4 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined |
| [TC-029332](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L236) | BR41_TS11_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-029335](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L239) | BR41_TS12_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-029338](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L242) | BR41_TS13_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-029341](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L245) | BR41_TS14_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-029344](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L248) | BR41_TS15_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-029347](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L251) | BR41_TS16_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-029387](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L288) | BR41_TS1_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p2"></a>

### 2. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 182 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Maestro_Direct_PINless_Defect_Demo_Sheet.md - Defect 6](Maestro_Direct_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-029067** (BR41_TS1_TC3) - BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved ([test case line 1](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L1)) |
| **Test data** | **step 1: [TD-TC-029067.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029067.json)** |
| **Where is the issue** | step 1, [TD-TC-029067.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029067.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C5: Opened TD-TC-029067.json. This test of Maestro Direct PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 202 files. |

**The test data lines - actual, then expected** (`TD-TC-029067.json`):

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

<details><summary>The other 181 test cases with the same defect (ids only - click to open)</summary>

TC-029068 (BR41_TS1_TC4), TC-029069 (BR41_TS1_TC5), TC-029070 (BR41_TS1_TC6), TC-029071 (BR41_TS1_TC7), TC-029072 (BR41_TS1_TC8), TC-029073 (BR41_TS1_TC9), TC-029074 (BR41_TS1_TC10), TC-029075 (BR41_TS1_TC11), TC-029076 (BR41_TS1_TC12), TC-029077 (BR41_TS1_TC13), TC-029078 (BR41_TS1_TC14), TC-029079 (BR41_TS1_TC15), TC-029082 (BR41_TS1_TC18), TC-029083 (BR41_TS1_TC19), TC-029084 (BR41_TS1_TC20), TC-029085 (BR41_TS1_TC21), TC-029093 (BR41_TS1_TC29), TC-029094 (BR41_TS1_TC30), TC-029095 (BR41_TS1_TC31), TC-029096 (BR41_TS1_TC32), TC-029097 (BR41_TS1_TC33), TC-029098 (BR41_TS1_TC34), TC-029100 (BR41_TS1_TC36), TC-029101 (BR41_TS2_TC3), TC-029102 (BR41_TS2_TC4), TC-029103 (BR41_TS2_TC5), TC-029104 (BR41_TS2_TC6), TC-029105 (BR41_TS2_TC7), TC-029106 (BR41_TS2_TC8), TC-029107 (BR41_TS2_TC9), TC-029108 (BR41_TS2_TC10), TC-029109 (BR41_TS2_TC11), TC-029110 (BR41_TS2_TC12), TC-029111 (BR41_TS2_TC13), TC-029112 (BR41_TS2_TC14), TC-029113 (BR41_TS2_TC15), TC-029116 (BR41_TS2_TC18), TC-029117 (BR41_TS2_TC19), TC-029118 (BR41_TS2_TC20), TC-029119 (BR41_TS2_TC21), TC-029120 (BR41_TS2_TC22), TC-029128 (BR41_TS2_TC30), TC-029129 (BR41_TS2_TC31), TC-029130 (BR41_TS2_TC32), TC-029131 (BR41_TS2_TC33), TC-029133 (BR41_TS2_TC35), TC-029134 (BR41_TS3_TC1), TC-029136 (BR41_TS3_TC2), TC-029137 (BR41_TS3_TC3), TC-029138 (BR41_TS3_TC4), TC-029139 (BR41_TS3_TC5), TC-029141 (BR41_TS3_TC6), TC-029142 (BR41_TS3_TC7), TC-029143 (BR41_TS3_TC8), TC-029144 (BR41_TS3_TC9), TC-029148 (BR41_TS3_TC12), TC-029149 (BR41_TS3_TC13), TC-029151 (BR41_TS3_TC14), TC-029159 (BR41_TS3_TC22), TC-029160 (BR41_TS3_TC23), TC-029161 (BR41_TS3_TC24), TC-029164 (BR41_TS3_TC26), TC-029165 (BR41_TS3_TC27), TC-029166 (BR41_TS3_TC28), TC-029168 (BR41_TS3_TC30), TC-029170 (BR41_TS3_TC32), TC-029172 (BR41_TS3_TC34), TC-029173 (BR41_TS4_TC1), TC-029175 (BR41_TS4_TC2), TC-029176 (BR41_TS4_TC3), TC-029177 (BR41_TS4_TC4), TC-029178 (BR41_TS4_TC5), TC-029180 (BR41_TS4_TC6), TC-029181 (BR41_TS4_TC7), TC-029182 (BR41_TS4_TC8), TC-029183 (BR41_TS4_TC9), TC-029187 (BR41_TS4_TC12), TC-029188 (BR41_TS4_TC13), TC-029190 (BR41_TS4_TC14), TC-029198 (BR41_TS4_TC22), TC-029199 (BR41_TS4_TC23), TC-029200 (BR41_TS4_TC24), TC-029203 (BR41_TS5_TC1), TC-029205 (BR41_TS5_TC2), TC-029206 (BR41_TS5_TC3), TC-029207 (BR41_TS5_TC4), TC-029208 (BR41_TS5_TC5), TC-029210 (BR41_TS5_TC6), TC-029211 (BR41_TS5_TC7), TC-029212 (BR41_TS5_TC8), TC-029213 (BR41_TS5_TC9), TC-029217 (BR41_TS5_TC12), TC-029218 (BR41_TS5_TC13), TC-029220 (BR41_TS5_TC14), TC-029228 (BR41_TS5_TC22), TC-029229 (BR41_TS5_TC23), TC-029230 (BR41_TS5_TC24), TC-029233 (BR41_TS6_TC1), TC-029235 (BR41_TS6_TC2), TC-029236 (BR41_TS6_TC3), TC-029237 (BR41_TS6_TC4), TC-029238 (BR41_TS6_TC5), TC-029240 (BR41_TS6_TC6), TC-029241 (BR41_TS6_TC7), TC-029242 (BR41_TS6_TC8), TC-029243 (BR41_TS6_TC9), TC-029247 (BR41_TS6_TC12), TC-029248 (BR41_TS6_TC13), TC-029250 (BR41_TS6_TC14), TC-029258 (BR41_TS6_TC22), TC-029259 (BR41_TS6_TC23), TC-029260 (BR41_TS6_TC24), TC-029263 (BR41_TS7_TC1), TC-029265 (BR41_TS7_TC2), TC-029266 (BR41_TS7_TC3), TC-029267 (BR41_TS7_TC4), TC-029268 (BR41_TS7_TC5), TC-029270 (BR41_TS7_TC6), TC-029271 (BR41_TS7_TC7), TC-029272 (BR41_TS7_TC8), TC-029273 (BR41_TS7_TC9), TC-029277 (BR41_TS7_TC12), TC-029278 (BR41_TS7_TC13), TC-029286 (BR41_TS7_TC21), TC-029287 (BR41_TS7_TC22), TC-029291 (BR41_TS7_TC24), TC-029292 (BR41_TS8_TC1), TC-029294 (BR41_TS8_TC2), TC-029295 (BR41_TS8_TC3), TC-029296 (BR41_TS8_TC4), TC-029297 (BR41_TS8_TC5), TC-029299 (BR41_TS8_TC6), TC-029300 (BR41_TS8_TC7), TC-029301 (BR41_TS8_TC8), TC-029302 (BR41_TS8_TC9), TC-029306 (BR41_TS8_TC12), TC-029307 (BR41_TS8_TC13), TC-029309 (BR41_TS8_TC14), TC-029317 (BR41_TS8_TC22), TC-029318 (BR41_TS8_TC23), TC-029319 (BR41_TS8_TC24), TC-029322 (BR41_TS9_TC2), TC-029324 (BR41_TS9_TC4), TC-029326 (BR41_TS10_TC1), TC-029328 (BR41_TS10_TC3), TC-029330 (BR41_TS11_TC1), TC-029333 (BR41_TS12_TC1), TC-029336 (BR41_TS13_TC1), TC-029339 (BR41_TS14_TC1), TC-029342 (BR41_TS15_TC1), TC-029345 (BR41_TS16_TC1), TC-029348 (BR41_TS17_TC1), TC-029349 (BR41_TS18_TC1), TC-029350 (BR41_TS19_TC1), TC-029351 (BR41_TS20_TC1), TC-029352 (BR41_TS21_TC1), TC-029353 (BR41_TS22_TC1), TC-029354 (BR41_TS23_TC1), TC-029355 (BR41_TS66_TC2), TC-029356 (BR41_TS66_TC3), TC-029357 (BR41_TS67_TC1), TC-029358 (BR41_TS67_TC2), TC-029359 (BR41_TS68_TC1), TC-029360 (BR41_TS69_TC1), TC-029361 (BR41_TS70_TC1), TC-029362 (BR41_TS71_TC1), TC-029363 (BR41_TS72_TC1), TC-029364 (BR41_TS73_TC1), TC-029365 (BR41_TS74_TC2), TC-029366 (BR41_TS75_TC1), TC-029367 (BR41_TS76_TC1), TC-029368 (BR41_TS77_TC1), TC-029369 (BR41_TS78_TC1), TC-029370 (BR41_TS79_TC1), TC-029371 (BR41_TS80_TC1), TC-029372 (BR41_TS81_TC1), TC-029373 (BR41_TS82_TC1), TC-029374 (BR41_TS83_TC1), TC-029375 (BR41_TS84_TC1), TC-029376 (BR41_TS85_TC1), TC-029377 (BR41_TS86_TC1)

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 63 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Maestro_Direct_PINless_Defect_Demo_Sheet.md - Defect 1](Maestro_Direct_PINless_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-029081** (BR41_TS1_TC17) - BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L15)) |
| **Test data** | step 1: [TD-TC-029081.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029081.step1.purchase.json) · **step 2: [TD-TC-029081.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029081.step2.timeout-reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-029081.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029081.step2.timeout-reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0332` |
| **Expected** | `CardDiscretionaryBlockData` = `3203` - the expiry as YYMM (the original's MMYY `0332` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0332' (March 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3203'; the file repeats '0332', which read as YYMM is month '32' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-029081.step2.timeout-reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0332",
// expected
"CardDiscretionaryBlockData": "3203",  // INFO: the wire message sends AccountNumber '=' this value: 5561340506750884=0332; D-16: expiry as YYMM - the original's MMYY 0332 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-029080 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-029080.step1.purchase.json and TD-TC-029080.step2.timeout-reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1231) and repeats 1231, which read in the storage format YYMM is month 31 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for PINless POS Debit card processing; that statement is not generalized to Maestro Direct PINless. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 62 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-029086](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L20) | BR41_TS1_TC22 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029087](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L21) | BR41_TS1_TC23 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029088](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L22) | BR41_TS1_TC24 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029089](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L23) | BR41_TS1_TC25 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029090](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L24) | BR41_TS1_TC26 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029091](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L25) | BR41_TS1_TC27 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029114](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L48) | BR41_TS2_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029115](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L49) | BR41_TS2_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029121](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L55) | BR41_TS2_TC23 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029122](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L56) | BR41_TS2_TC24 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029123](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L57) | BR41_TS2_TC25 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029124](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L58) | BR41_TS2_TC26 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029125](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L59) | BR41_TS2_TC27 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029126](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L60) | BR41_TS2_TC28 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029146](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L77) | BR41_TS3_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029147](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L78) | BR41_TS3_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029152](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L82) | BR41_TS3_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029153](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L83) | BR41_TS3_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029154](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L84) | BR41_TS3_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029155](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L85) | BR41_TS3_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029156](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L86) | BR41_TS3_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029157](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L87) | BR41_TS3_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029185](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L111) | BR41_TS4_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029186](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L112) | BR41_TS4_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029191](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L116) | BR41_TS4_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029192](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L117) | BR41_TS4_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029193](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L118) | BR41_TS4_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029194](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L119) | BR41_TS4_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029195](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L120) | BR41_TS4_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029196](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L121) | BR41_TS4_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029215](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L136) | BR41_TS5_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029216](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L137) | BR41_TS5_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029221](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L141) | BR41_TS5_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029222](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L142) | BR41_TS5_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029223](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L143) | BR41_TS5_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029224](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L144) | BR41_TS5_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029225](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L145) | BR41_TS5_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029226](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L146) | BR41_TS5_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029245](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L161) | BR41_TS6_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029246](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L162) | BR41_TS6_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029251](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L166) | BR41_TS6_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029252](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L167) | BR41_TS6_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029253](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L168) | BR41_TS6_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029254](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L169) | BR41_TS6_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029255](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L170) | BR41_TS6_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029256](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L171) | BR41_TS6_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029275](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L186) | BR41_TS7_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029276](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L187) | BR41_TS7_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029279](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L190) | BR41_TS7_TC14 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029280](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L191) | BR41_TS7_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029281](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L192) | BR41_TS7_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029282](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L193) | BR41_TS7_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029283](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L194) | BR41_TS7_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029284](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L195) | BR41_TS7_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029304](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L210) | BR41_TS8_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029305](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L211) | BR41_TS8_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029310](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L215) | BR41_TS8_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029311](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L216) | BR41_TS8_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029312](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L217) | BR41_TS8_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029313](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L218) | BR41_TS8_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029314](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L219) | BR41_TS8_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029315](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L220) | BR41_TS8_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |

</details>

<a id="p4"></a>

### 4. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 6 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Maestro_Direct_PINless_Defect_Demo_Sheet.md - Defect 2](Maestro_Direct_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-029275** (BR41_TS7_TC10) - BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) ([test case line 186](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L186)) |
| **Test data** | **step 1: [TD-TC-029275.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029275.step1.purchase.json)** · **step 2: [TD-TC-029275.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029275.step2.timeout-reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-029275.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029275.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-029275.step1.purchase.json`):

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

<details><summary>The other 5 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-029276](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L187) | BR41_TS7_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029280](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L191) | BR41_TS7_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029281](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L192) | BR41_TS7_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029289](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L199) | BR41_TS7_TC23 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-029344](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L248) | BR41_TS15_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |

</details>

<a id="p5"></a>

### 5. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 54 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [Maestro_Direct_PINless_Defect_Demo_Sheet.md - Defect 3](Maestro_Direct_PINless_Defect_Demo_Sheet.md#d3)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-029081** (BR41_TS1_TC17) - BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L15)) |
| **Test data** | **step 1: [TD-TC-029081.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029081.step1.purchase.json)** · step 2: [TD-TC-029081.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029081.step2.timeout-reversal.json) |
| **Where is the issue** | step 1, [TD-TC-029081.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029081.step1.purchase.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0332` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '0332' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-029081.step1.purchase.json`):

```jsonc
// line 7 - actual
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// line 15 - actual
"CardDiscretionaryBlockData": "0332",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 3203 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3203 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-029080 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C3: Opened TD-TC-029080.step1.purchase.json (line 15) and the sidecar. The request is a contact chip test (Table 005 = 051, a negative test: Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined). The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 53 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-029086](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L20) | BR41_TS1_TC22 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029087](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L21) | BR41_TS1_TC23 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029088](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L22) | BR41_TS1_TC24 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029089](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L23) | BR41_TS1_TC25 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029090](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L24) | BR41_TS1_TC26 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029091](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L25) | BR41_TS1_TC27 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029092](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L26) | BR41_TS1_TC28 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-029114](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L48) | BR41_TS2_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029115](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L49) | BR41_TS2_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029121](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L55) | BR41_TS2_TC23 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029122](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L56) | BR41_TS2_TC24 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029123](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L57) | BR41_TS2_TC25 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029124](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L58) | BR41_TS2_TC26 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029125](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L59) | BR41_TS2_TC27 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029126](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L60) | BR41_TS2_TC28 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029127](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L61) | BR41_TS2_TC29 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-029146](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L77) | BR41_TS3_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029147](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L78) | BR41_TS3_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029152](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L82) | BR41_TS3_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029153](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L83) | BR41_TS3_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029154](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L84) | BR41_TS3_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029155](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L85) | BR41_TS3_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029156](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L86) | BR41_TS3_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029157](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L87) | BR41_TS3_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029158](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L88) | BR41_TS3_TC21 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-029185](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L111) | BR41_TS4_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029186](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L112) | BR41_TS4_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029191](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L116) | BR41_TS4_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029192](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L117) | BR41_TS4_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029193](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L118) | BR41_TS4_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029194](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L119) | BR41_TS4_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029195](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L120) | BR41_TS4_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029196](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L121) | BR41_TS4_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029197](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L122) | BR41_TS4_TC21 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-029304](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L210) | BR41_TS8_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-029305](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L211) | BR41_TS8_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-029310](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L215) | BR41_TS8_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029311](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L216) | BR41_TS8_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029312](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L217) | BR41_TS8_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-029313](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L218) | BR41_TS8_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029314](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L219) | BR41_TS8_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029315](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L220) | BR41_TS8_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029316](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L221) | BR41_TS8_TC21 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-029323](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L227) | BR41_TS9_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029327](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L231) | BR41_TS10_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029331](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L235) | BR41_TS11_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029334](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L238) | BR41_TS12_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029346](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L250) | BR41_TS16_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029378](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L282) | BR41_TS1_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-029379](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L283) | BR41_TS2_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-029380](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L284) | BR41_TS2_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-029383](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L285) | BR41_TS66_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-029384](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L286) | BR41_TS74_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p6"></a>

### 6. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 21 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Maestro_Direct_PINless_Defect_Demo_Sheet.md - Defect 6](Maestro_Direct_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-029263** (BR41_TS7_TC1) - BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved ([test case line 177](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L177)) |
| **Test data** | **step 1: [TD-TC-029263.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029263.json)** |
| **Where is the issue** | step 1, [TD-TC-029263.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029263.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-029263.json`):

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

<details><summary>The other 20 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-029265](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L178) | BR41_TS7_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved |
| [TC-029266](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L179) | BR41_TS7_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-029267](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L180) | BR41_TS7_TC4 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-029268](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L181) | BR41_TS7_TC5 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-029270](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L182) | BR41_TS7_TC6 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-029271](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L183) | BR41_TS7_TC7 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-029272](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L184) | BR41_TS7_TC8 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-029273](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L185) | BR41_TS7_TC9 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-029277](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L188) | BR41_TS7_TC12 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-029278](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L189) | BR41_TS7_TC13 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-029279](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L190) | BR41_TS7_TC14 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029282](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L193) | BR41_TS7_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029283](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L194) | BR41_TS7_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029284](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L195) | BR41_TS7_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029285](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L196) | BR41_TS7_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-029286](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L197) | BR41_TS7_TC21 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-029287](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L198) | BR41_TS7_TC22 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-029291](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L200) | BR41_TS7_TC24 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-029342](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L246) | BR41_TS15_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-029343](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L247) | BR41_TS15_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p7"></a>

### 7. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [Maestro_Direct_PINless_Defect_Demo_Sheet.md - Defect 6](Maestro_Direct_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-029168** (BR41_TS3_TC30) - BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved ([test case line 97](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L97)) |
| **Test data** | **step 1: [TD-TC-029168.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029168.json)** |
| **Where is the issue** | step 1, [TD-TC-029168.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029168.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a reversal. |

**The test data lines - actual, then expected** (`TD-TC-029168.json`):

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
| [TC-029170](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L99) | BR41_TS3_TC32 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p8"></a>

### 8. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 67 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Maestro_Direct_PINless_Defect_Demo_Sheet.md - Defect 11](Maestro_Direct_PINless_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-029086** (BR41_TS1_TC22) - BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] ([test case line 20](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L20)) |
| **Test data** | step 1: [TD-TC-029086.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029086.step1.purchase.json) · step 2: [TD-TC-029086.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029086.step2.timeout-reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 20](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L20)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-029168 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-029168.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 66 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-029087](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L21) | BR41_TS1_TC23 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029089](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L23) | BR41_TS1_TC25 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029090](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L24) | BR41_TS1_TC26 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029091](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L25) | BR41_TS1_TC27 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029121](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L55) | BR41_TS2_TC23 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029122](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L56) | BR41_TS2_TC24 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029124](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L58) | BR41_TS2_TC26 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029125](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L59) | BR41_TS2_TC27 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029126](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L60) | BR41_TS2_TC28 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029152](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L82) | BR41_TS3_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029153](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L83) | BR41_TS3_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029155](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L85) | BR41_TS3_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029156](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L86) | BR41_TS3_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029157](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L87) | BR41_TS3_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029170](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L99) | BR41_TS3_TC32 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-029172](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L101) | BR41_TS3_TC34 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-029191](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L116) | BR41_TS4_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029192](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L117) | BR41_TS4_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029194](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L119) | BR41_TS4_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029195](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L120) | BR41_TS4_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029196](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L121) | BR41_TS4_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029221](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L141) | BR41_TS5_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029222](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L142) | BR41_TS5_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029224](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L144) | BR41_TS5_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029225](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L145) | BR41_TS5_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029226](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L146) | BR41_TS5_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029251](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L166) | BR41_TS6_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029252](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L167) | BR41_TS6_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029254](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L169) | BR41_TS6_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029255](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L170) | BR41_TS6_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029256](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L171) | BR41_TS6_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029279](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L190) | BR41_TS7_TC14 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029280](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L191) | BR41_TS7_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029282](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L193) | BR41_TS7_TC17 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029283](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L194) | BR41_TS7_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029284](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L195) | BR41_TS7_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029310](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L215) | BR41_TS8_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-029311](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L216) | BR41_TS8_TC16 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-029313](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L218) | BR41_TS8_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-029314](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L219) | BR41_TS8_TC19 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-029315](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L220) | BR41_TS8_TC20 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-029322](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L226) | BR41_TS9_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved |
| [TC-029323](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L227) | BR41_TS9_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029324](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L228) | BR41_TS9_TC4 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-029326](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L230) | BR41_TS10_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved |
| [TC-029327](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L231) | BR41_TS10_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029328](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L232) | BR41_TS10_TC3 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-029330](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L234) | BR41_TS11_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-029331](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L235) | BR41_TS11_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029333](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L237) | BR41_TS12_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-029334](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L238) | BR41_TS12_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029336](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L240) | BR41_TS13_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-029337](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L241) | BR41_TS13_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029339](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L243) | BR41_TS14_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-029340](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L244) | BR41_TS14_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029342](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L246) | BR41_TS15_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-029343](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L247) | BR41_TS15_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029345](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L249) | BR41_TS16_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-029346](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L250) | BR41_TS16_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-029364](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L268) | BR41_TS73_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Merchandise Return → approved |
| [TC-029365](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L269) | BR41_TS74_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return → approved |
| [TC-029366](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L270) | BR41_TS75_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-029367](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L271) | BR41_TS76_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-029368](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L272) | BR41_TS77_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-029369](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L273) | BR41_TS78_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-029370](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L274) | BR41_TS79_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p9"></a>

### 9. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 33 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Maestro_Direct_PINless_Defect_Demo_Sheet.md - Defect 14](Maestro_Direct_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-029068** (BR41_TS1_TC4) - BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-029068.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029068.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 32 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-029074](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L8) | BR41_TS1_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-029075](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L9) | BR41_TS1_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-029079](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L13) | BR41_TS1_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-029082](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L16) | BR41_TS1_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-029102](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L36) | BR41_TS2_TC4 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-029108](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L42) | BR41_TS2_TC10 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-029109](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L43) | BR41_TS2_TC11 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-029113](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L47) | BR41_TS2_TC15 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-029116](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L50) | BR41_TS2_TC18 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-029134](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L68) | BR41_TS3_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-029141](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L73) | BR41_TS3_TC6 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-029148](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L79) | BR41_TS3_TC12 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-029173](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L102) | BR41_TS4_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-029180](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L107) | BR41_TS4_TC6 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-029187](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L113) | BR41_TS4_TC12 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-029203](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L127) | BR41_TS5_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-029210](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L132) | BR41_TS5_TC6 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-029217](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L138) | BR41_TS5_TC12 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-029233](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L152) | BR41_TS6_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-029240](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L157) | BR41_TS6_TC6 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-029247](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L163) | BR41_TS6_TC12 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-029263](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L177) | BR41_TS7_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-029270](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L182) | BR41_TS7_TC6 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-029277](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L188) | BR41_TS7_TC12 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-029292](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L201) | BR41_TS8_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-029299](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L206) | BR41_TS8_TC6 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-029306](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L212) | BR41_TS8_TC12 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-029378](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L282) | BR41_TS1_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-029379](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L283) | BR41_TS2_TC2 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-029380](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L284) | BR41_TS2_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-029383](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L285) | BR41_TS66_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-029384](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L286) | BR41_TS74_TC1 | BUYPASS ATL105 Maestro Direct PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p10"></a>

### 10. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [Maestro_Direct_PINless_Defect_Demo_Sheet.md - Defect 14](Maestro_Direct_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-029387** (BR41_TS1_TC2) - BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 288](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L288)) |
| **Test data** | step 1: [TD-TC-029387.json](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_data/TD-TC-029387.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 288](../../../../../../../Downloads/65_BR_dump_27_11/maestro_direct_pinless_debit/test_cases/test_cases.jsonl#L288)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `maestro_direct_pinless_debit:main:20261130-173255-a39ca0` (validated 2026-11-30T17:33, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (43 test cases), 6 kinds of value awaited from the client or at run time (287 test cases), 2 findings the AI review checked and rejected (2 test cases), 129 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Maestro_Direct_PINless_Defect_Demo_Sheet.md](Maestro_Direct_PINless_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key maestro_direct_pinless_debit:main:20261130-173255-a39ca0`
