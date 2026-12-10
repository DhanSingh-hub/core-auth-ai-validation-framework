# Wells Fargo PayPoint PINless run 65BR-27-11 - defects explained simply

This is the easy-read version of [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `wells_fargo_paypoint_pinless_debit`, main part, 279 test cases · run key `wells_fargo_paypoint_pinless_debit:main:20261130-173520-90931c` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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
| 1 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-030350 | 20 | confirmed |
| 2 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p2) | High | TC-030320 | 173 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-030333 | 63 | not reviewed - the same finding was sent to BUYPASS / SME on TC-030332 |
| 4 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-030516 | 5 | not reviewed - the same finding was rejected on TC-030515 |
| 5 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p5) | High | TC-030333 | 54 | not reviewed - the same finding was sent to BUYPASS / SME on TC-030332 |
| 6 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-030506 | 20 | not reviewed - the same finding was rejected on TC-030504 |
| 7 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-030415 | 2 | not reviewed |
| 8 | [Expected Response Code not stated for a step, or several codes accepted](#p8) | Medium | TC-030337 | 67 | not reviewed - the same finding was sent to BUYPASS / SME on TC-030415 |
| 9 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p9) | Low | TC-030321 | 31 | not reviewed |
| 10 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-030625 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 20 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md - Defect 2](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-030350** (BR45_TS1_TC33) - BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined ([test case line 31](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L31)) |
| **Test data** | **step 1: [TD-TC-030350.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030350.json)** |
| **Where is the issue** | step 1, [TD-TC-030350.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030350.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C2: Opened TD-TC-030350.json. This test of Wells Fargo PayPoint PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 193 files. |

**The test data lines - actual, then expected** (`TD-TC-030350.json`):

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
| [TC-030381](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L62) | BR45_TS2_TC32 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined |
| [TC-030409](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L87) | BR45_TS3_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-030414](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L91) | BR45_TS3_TC28 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-030416](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L93) | BR45_TS3_TC30 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-030418](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L95) | BR45_TS3_TC32 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-030446](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L120) | BR45_TS4_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-030474](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L144) | BR45_TS5_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-030502](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L168) | BR45_TS6_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-030529](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L191) | BR45_TS7_TC23 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-030558](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L216) | BR45_TS8_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-030563](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L220) | BR45_TS9_TC5 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined |
| [TC-030567](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L224) | BR45_TS10_TC4 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined |
| [TC-030570](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L227) | BR45_TS11_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-030573](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L230) | BR45_TS12_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-030576](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L233) | BR45_TS13_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-030579](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L236) | BR45_TS14_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-030582](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L239) | BR45_TS15_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-030585](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L242) | BR45_TS16_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-030625](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L279) | BR45_TS1_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p2"></a>

### 2. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 173 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md - Defect 6](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-030320** (BR45_TS1_TC3) - BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved ([test case line 1](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L1)) |
| **Test data** | **step 1: [TD-TC-030320.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030320.json)** |
| **Where is the issue** | step 1, [TD-TC-030320.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030320.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C5: Opened TD-TC-030320.json. This test of Wells Fargo PayPoint PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 193 files. |

**The test data lines - actual, then expected** (`TD-TC-030320.json`):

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

TC-030321 (BR45_TS1_TC4), TC-030322 (BR45_TS1_TC5), TC-030323 (BR45_TS1_TC6), TC-030324 (BR45_TS1_TC7), TC-030325 (BR45_TS1_TC8), TC-030326 (BR45_TS1_TC9), TC-030327 (BR45_TS1_TC10), TC-030328 (BR45_TS1_TC11), TC-030329 (BR45_TS1_TC12), TC-030330 (BR45_TS1_TC13), TC-030331 (BR45_TS1_TC14), TC-030334 (BR45_TS1_TC17), TC-030335 (BR45_TS1_TC18), TC-030336 (BR45_TS1_TC19), TC-030344 (BR45_TS1_TC27), TC-030345 (BR45_TS1_TC28), TC-030346 (BR45_TS1_TC29), TC-030347 (BR45_TS1_TC30), TC-030348 (BR45_TS1_TC31), TC-030349 (BR45_TS1_TC32), TC-030351 (BR45_TS1_TC34), TC-030352 (BR45_TS2_TC3), TC-030353 (BR45_TS2_TC4), TC-030354 (BR45_TS2_TC5), TC-030355 (BR45_TS2_TC6), TC-030356 (BR45_TS2_TC7), TC-030357 (BR45_TS2_TC8), TC-030358 (BR45_TS2_TC9), TC-030359 (BR45_TS2_TC10), TC-030360 (BR45_TS2_TC11), TC-030361 (BR45_TS2_TC12), TC-030362 (BR45_TS2_TC13), TC-030363 (BR45_TS2_TC14), TC-030366 (BR45_TS2_TC17), TC-030367 (BR45_TS2_TC18), TC-030368 (BR45_TS2_TC19), TC-030369 (BR45_TS2_TC20), TC-030377 (BR45_TS2_TC28), TC-030378 (BR45_TS2_TC29), TC-030379 (BR45_TS2_TC30), TC-030380 (BR45_TS2_TC31), TC-030382 (BR45_TS2_TC33), TC-030383 (BR45_TS3_TC1), TC-030385 (BR45_TS3_TC2), TC-030386 (BR45_TS3_TC3), TC-030387 (BR45_TS3_TC4), TC-030388 (BR45_TS3_TC5), TC-030390 (BR45_TS3_TC6), TC-030391 (BR45_TS3_TC7), TC-030392 (BR45_TS3_TC8), TC-030393 (BR45_TS3_TC9), TC-030396 (BR45_TS3_TC12), TC-030398 (BR45_TS3_TC13), TC-030406 (BR45_TS3_TC21), TC-030407 (BR45_TS3_TC22), TC-030408 (BR45_TS3_TC23), TC-030411 (BR45_TS3_TC25), TC-030412 (BR45_TS3_TC26), TC-030413 (BR45_TS3_TC27), TC-030415 (BR45_TS3_TC29), TC-030417 (BR45_TS3_TC31), TC-030419 (BR45_TS3_TC33), TC-030420 (BR45_TS4_TC1), TC-030422 (BR45_TS4_TC2), TC-030423 (BR45_TS4_TC3), TC-030424 (BR45_TS4_TC4), TC-030425 (BR45_TS4_TC5), TC-030427 (BR45_TS4_TC6), TC-030428 (BR45_TS4_TC7), TC-030429 (BR45_TS4_TC8), TC-030430 (BR45_TS4_TC9), TC-030433 (BR45_TS4_TC12), TC-030435 (BR45_TS4_TC13), TC-030443 (BR45_TS4_TC21), TC-030444 (BR45_TS4_TC22), TC-030445 (BR45_TS4_TC23), TC-030448 (BR45_TS5_TC1), TC-030450 (BR45_TS5_TC2), TC-030451 (BR45_TS5_TC3), TC-030452 (BR45_TS5_TC4), TC-030453 (BR45_TS5_TC5), TC-030455 (BR45_TS5_TC6), TC-030456 (BR45_TS5_TC7), TC-030457 (BR45_TS5_TC8), TC-030458 (BR45_TS5_TC9), TC-030461 (BR45_TS5_TC12), TC-030463 (BR45_TS5_TC13), TC-030471 (BR45_TS5_TC21), TC-030472 (BR45_TS5_TC22), TC-030473 (BR45_TS5_TC23), TC-030476 (BR45_TS6_TC1), TC-030478 (BR45_TS6_TC2), TC-030479 (BR45_TS6_TC3), TC-030480 (BR45_TS6_TC4), TC-030481 (BR45_TS6_TC5), TC-030483 (BR45_TS6_TC6), TC-030484 (BR45_TS6_TC7), TC-030485 (BR45_TS6_TC8), TC-030486 (BR45_TS6_TC9), TC-030489 (BR45_TS6_TC12), TC-030491 (BR45_TS6_TC13), TC-030499 (BR45_TS6_TC21), TC-030500 (BR45_TS6_TC22), TC-030501 (BR45_TS6_TC23), TC-030504 (BR45_TS7_TC1), TC-030506 (BR45_TS7_TC2), TC-030507 (BR45_TS7_TC3), TC-030508 (BR45_TS7_TC4), TC-030509 (BR45_TS7_TC5), TC-030511 (BR45_TS7_TC6), TC-030512 (BR45_TS7_TC7), TC-030513 (BR45_TS7_TC8), TC-030514 (BR45_TS7_TC9), TC-030517 (BR45_TS7_TC12), TC-030518 (BR45_TS7_TC13), TC-030526 (BR45_TS7_TC21), TC-030527 (BR45_TS7_TC22), TC-030531 (BR45_TS7_TC24), TC-030532 (BR45_TS8_TC1), TC-030534 (BR45_TS8_TC2), TC-030535 (BR45_TS8_TC3), TC-030536 (BR45_TS8_TC4), TC-030537 (BR45_TS8_TC5), TC-030539 (BR45_TS8_TC6), TC-030540 (BR45_TS8_TC7), TC-030541 (BR45_TS8_TC8), TC-030542 (BR45_TS8_TC9), TC-030545 (BR45_TS8_TC12), TC-030547 (BR45_TS8_TC13), TC-030555 (BR45_TS8_TC21), TC-030556 (BR45_TS8_TC22), TC-030557 (BR45_TS8_TC23), TC-030560 (BR45_TS9_TC2), TC-030562 (BR45_TS9_TC4), TC-030564 (BR45_TS10_TC1), TC-030566 (BR45_TS10_TC3), TC-030568 (BR45_TS11_TC1), TC-030571 (BR45_TS12_TC1), TC-030574 (BR45_TS13_TC1), TC-030577 (BR45_TS14_TC1), TC-030580 (BR45_TS15_TC1), TC-030583 (BR45_TS16_TC1), TC-030586 (BR45_TS17_TC1), TC-030587 (BR45_TS18_TC1), TC-030588 (BR45_TS19_TC1), TC-030589 (BR45_TS20_TC1), TC-030590 (BR45_TS21_TC1), TC-030591 (BR45_TS22_TC1), TC-030592 (BR45_TS23_TC1), TC-030593 (BR45_TS66_TC2), TC-030594 (BR45_TS66_TC3), TC-030595 (BR45_TS67_TC1), TC-030596 (BR45_TS67_TC2), TC-030597 (BR45_TS68_TC1), TC-030598 (BR45_TS69_TC1), TC-030599 (BR45_TS70_TC1), TC-030600 (BR45_TS71_TC1), TC-030601 (BR45_TS72_TC1), TC-030602 (BR45_TS73_TC1), TC-030603 (BR45_TS74_TC2), TC-030604 (BR45_TS75_TC1), TC-030605 (BR45_TS76_TC1), TC-030606 (BR45_TS77_TC1), TC-030607 (BR45_TS78_TC1), TC-030608 (BR45_TS79_TC1), TC-030609 (BR45_TS80_TC1), TC-030610 (BR45_TS81_TC1), TC-030611 (BR45_TS82_TC1), TC-030612 (BR45_TS83_TC1), TC-030613 (BR45_TS84_TC1), TC-030614 (BR45_TS85_TC1), TC-030615 (BR45_TS86_TC1)

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 63 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md - Defect 1](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-030333** (BR45_TS1_TC16) - BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-030333.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030333.step1.purchase.json) · **step 2: [TD-TC-030333.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030333.step2.timeout-reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-030333.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030333.step2.timeout-reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0529` |
| **Expected** | `CardDiscretionaryBlockData` = `2905` - the expiry as YYMM (the original's MMYY `0529` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0529' (May 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2905'; the file repeats '0529', which read as YYMM is month '29' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-030333.step2.timeout-reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0529",
// expected
"CardDiscretionaryBlockData": "2905",  // INFO: the wire message sends AccountNumber '=' this value: 5560980431224553=0529; D-16: expiry as YYMM - the original's MMYY 0529 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-030332 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-030332.step1.purchase.json and TD-TC-030332.step2.timeout-reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1128) and repeats 1128, which read in the storage format YYMM is month 28 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for PINless POS Debit card processing; that statement is not generalized to Wells Fargo PayPoint PINless. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 62 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030337](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L18) | BR45_TS1_TC20 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030338](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L19) | BR45_TS1_TC21 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030339](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L20) | BR45_TS1_TC22 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030340](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L21) | BR45_TS1_TC23 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030341](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L22) | BR45_TS1_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030342](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L23) | BR45_TS1_TC25 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030364](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L45) | BR45_TS2_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030365](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L46) | BR45_TS2_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030370](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L51) | BR45_TS2_TC21 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030371](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L52) | BR45_TS2_TC22 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030372](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L53) | BR45_TS2_TC23 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030373](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L54) | BR45_TS2_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030374](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L55) | BR45_TS2_TC25 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030375](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L56) | BR45_TS2_TC26 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030394](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L73) | BR45_TS3_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030395](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L74) | BR45_TS3_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030399](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L77) | BR45_TS3_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030400](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L78) | BR45_TS3_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030401](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L79) | BR45_TS3_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030402](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L80) | BR45_TS3_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030403](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L81) | BR45_TS3_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030404](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L82) | BR45_TS3_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030431](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L106) | BR45_TS4_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030432](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L107) | BR45_TS4_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030436](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L110) | BR45_TS4_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030437](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L111) | BR45_TS4_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030438](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L112) | BR45_TS4_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030439](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L113) | BR45_TS4_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030440](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L114) | BR45_TS4_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030441](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L115) | BR45_TS4_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030459](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L130) | BR45_TS5_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030460](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L131) | BR45_TS5_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030464](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L134) | BR45_TS5_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030465](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L135) | BR45_TS5_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030466](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L136) | BR45_TS5_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030467](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L137) | BR45_TS5_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030468](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L138) | BR45_TS5_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030469](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L139) | BR45_TS5_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030487](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L154) | BR45_TS6_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030488](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L155) | BR45_TS6_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030492](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L158) | BR45_TS6_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030493](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L159) | BR45_TS6_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030494](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L160) | BR45_TS6_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030495](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L161) | BR45_TS6_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030496](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L162) | BR45_TS6_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030497](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L163) | BR45_TS6_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030515](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L178) | BR45_TS7_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030516](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L179) | BR45_TS7_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030519](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L182) | BR45_TS7_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030520](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L183) | BR45_TS7_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030521](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L184) | BR45_TS7_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030522](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L185) | BR45_TS7_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030523](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L186) | BR45_TS7_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030524](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L187) | BR45_TS7_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030543](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L202) | BR45_TS8_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030544](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L203) | BR45_TS8_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030548](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L206) | BR45_TS8_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030549](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L207) | BR45_TS8_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030550](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L208) | BR45_TS8_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030551](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L209) | BR45_TS8_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030552](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L210) | BR45_TS8_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030553](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L211) | BR45_TS8_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |

</details>

<a id="p4"></a>

### 4. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md - Defect 2](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-030516** (BR45_TS7_TC11) - BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 179](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L179)) |
| **Test data** | **step 1: [TD-TC-030516.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030516.step1.purchase.json)** · **step 2: [TD-TC-030516.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030516.step2.timeout-reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-030516.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030516.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-030516.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-030515 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-030515.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Wells Fargo PayPoint PINless test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030520](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L183) | BR45_TS7_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030521](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L184) | BR45_TS7_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030529](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L191) | BR45_TS7_TC23 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-030582](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L239) | BR45_TS15_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |

</details>

<a id="p5"></a>

### 5. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 54 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md - Defect 3](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#d3)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-030333** (BR45_TS1_TC16) - BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L14)) |
| **Test data** | **step 1: [TD-TC-030333.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030333.step1.purchase.json)** · step 2: [TD-TC-030333.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030333.step2.timeout-reversal.json) |
| **Where is the issue** | step 1, [TD-TC-030333.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030333.step1.purchase.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0529` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '0529' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-030333.step1.purchase.json`):

```jsonc
// line 7 - actual
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// line 15 - actual
"CardDiscretionaryBlockData": "0529",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2905 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2905 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-030332 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C3: Opened TD-TC-030332.step1.purchase.json (line 15) and the sidecar. The request is a contact chip test (Table 005 = 051, a negative test: Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined). The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 53 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030337](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L18) | BR45_TS1_TC20 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030338](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L19) | BR45_TS1_TC21 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030339](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L20) | BR45_TS1_TC22 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030340](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L21) | BR45_TS1_TC23 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030341](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L22) | BR45_TS1_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030342](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L23) | BR45_TS1_TC25 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030343](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L24) | BR45_TS1_TC26 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030364](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L45) | BR45_TS2_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030365](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L46) | BR45_TS2_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030370](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L51) | BR45_TS2_TC21 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030371](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L52) | BR45_TS2_TC22 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030372](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L53) | BR45_TS2_TC23 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030373](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L54) | BR45_TS2_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030374](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L55) | BR45_TS2_TC25 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030375](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L56) | BR45_TS2_TC26 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030376](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L57) | BR45_TS2_TC27 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030394](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L73) | BR45_TS3_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030395](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L74) | BR45_TS3_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030399](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L77) | BR45_TS3_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030400](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L78) | BR45_TS3_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030401](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L79) | BR45_TS3_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030402](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L80) | BR45_TS3_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030403](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L81) | BR45_TS3_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030404](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L82) | BR45_TS3_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030405](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L83) | BR45_TS3_TC20 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030431](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L106) | BR45_TS4_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030432](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L107) | BR45_TS4_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030436](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L110) | BR45_TS4_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030437](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L111) | BR45_TS4_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030438](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L112) | BR45_TS4_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030439](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L113) | BR45_TS4_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030440](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L114) | BR45_TS4_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030441](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L115) | BR45_TS4_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030442](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L116) | BR45_TS4_TC20 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030543](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L202) | BR45_TS8_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-030544](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L203) | BR45_TS8_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-030548](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L206) | BR45_TS8_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030549](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L207) | BR45_TS8_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030550](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L208) | BR45_TS8_TC16 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-030551](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L209) | BR45_TS8_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030552](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L210) | BR45_TS8_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030553](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L211) | BR45_TS8_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030554](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L212) | BR45_TS8_TC20 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030561](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L218) | BR45_TS9_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030565](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L222) | BR45_TS10_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030569](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L226) | BR45_TS11_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030572](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L229) | BR45_TS12_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030584](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L241) | BR45_TS16_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030616](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L273) | BR45_TS1_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-030617](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L274) | BR45_TS2_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-030618](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L275) | BR45_TS2_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-030621](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L276) | BR45_TS66_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-030622](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L277) | BR45_TS74_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p6"></a>

### 6. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 20 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md - Defect 6](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-030506** (BR45_TS7_TC2) - BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 170](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L170)) |
| **Test data** | **step 1: [TD-TC-030506.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030506.json)** |
| **Where is the issue** | step 1, [TD-TC-030506.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030506.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-030506.json`):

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

**Note:** the AI review checked this same validator finding on TC-030504 and rejected it (high confidence): Additional review of easy-read card P7 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-030504.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Wells Fargo PayPoint PINless test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 19 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030507](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L171) | BR45_TS7_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-030508](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L172) | BR45_TS7_TC4 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-030509](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L173) | BR45_TS7_TC5 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-030511](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L174) | BR45_TS7_TC6 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-030512](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L175) | BR45_TS7_TC7 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-030513](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L176) | BR45_TS7_TC8 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-030514](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L177) | BR45_TS7_TC9 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-030517](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L180) | BR45_TS7_TC12 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-030518](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L181) | BR45_TS7_TC13 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-030519](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L182) | BR45_TS7_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030522](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L185) | BR45_TS7_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030523](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L186) | BR45_TS7_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030524](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L187) | BR45_TS7_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030525](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L188) | BR45_TS7_TC20 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-030526](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L189) | BR45_TS7_TC21 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-030527](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L190) | BR45_TS7_TC22 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-030531](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L192) | BR45_TS7_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-030580](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L237) | BR45_TS15_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-030581](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L238) | BR45_TS15_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p7"></a>

### 7. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md - Defect 6](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-030415** (BR45_TS3_TC29) - BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved ([test case line 92](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L92)) |
| **Test data** | **step 1: [TD-TC-030415.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030415.json)** |
| **Where is the issue** | step 1, [TD-TC-030415.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030415.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a reversal. |

**The test data lines - actual, then expected** (`TD-TC-030415.json`):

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
| [TC-030417](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L94) | BR45_TS3_TC31 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p8"></a>

### 8. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 67 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md - Defect 11](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-030337** (BR45_TS1_TC20) - BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] ([test case line 18](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L18)) |
| **Test data** | step 1: [TD-TC-030337.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030337.step1.purchase.json) · step 2: [TD-TC-030337.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030337.step2.timeout-reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 18](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L18)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-030415 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-030415.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 66 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030338](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L19) | BR45_TS1_TC21 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030340](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L21) | BR45_TS1_TC23 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030341](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L22) | BR45_TS1_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030342](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L23) | BR45_TS1_TC25 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030370](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L51) | BR45_TS2_TC21 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030371](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L52) | BR45_TS2_TC22 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030373](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L54) | BR45_TS2_TC24 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030374](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L55) | BR45_TS2_TC25 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030375](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L56) | BR45_TS2_TC26 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030399](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L77) | BR45_TS3_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030400](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L78) | BR45_TS3_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030402](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L80) | BR45_TS3_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030403](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L81) | BR45_TS3_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030404](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L82) | BR45_TS3_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030417](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L94) | BR45_TS3_TC31 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-030419](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L96) | BR45_TS3_TC33 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-030436](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L110) | BR45_TS4_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030437](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L111) | BR45_TS4_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030439](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L113) | BR45_TS4_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030440](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L114) | BR45_TS4_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030441](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L115) | BR45_TS4_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030464](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L134) | BR45_TS5_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030465](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L135) | BR45_TS5_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030467](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L137) | BR45_TS5_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030468](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L138) | BR45_TS5_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030469](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L139) | BR45_TS5_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030492](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L158) | BR45_TS6_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030493](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L159) | BR45_TS6_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030495](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L161) | BR45_TS6_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030496](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L162) | BR45_TS6_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030497](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L163) | BR45_TS6_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030519](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L182) | BR45_TS7_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030520](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L183) | BR45_TS7_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030522](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L185) | BR45_TS7_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030523](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L186) | BR45_TS7_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030524](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L187) | BR45_TS7_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030548](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L206) | BR45_TS8_TC14 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-030549](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L207) | BR45_TS8_TC15 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-030551](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L209) | BR45_TS8_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-030552](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L210) | BR45_TS8_TC18 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-030553](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L211) | BR45_TS8_TC19 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-030560](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L217) | BR45_TS9_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved |
| [TC-030561](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L218) | BR45_TS9_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030562](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L219) | BR45_TS9_TC4 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-030564](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L221) | BR45_TS10_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved |
| [TC-030565](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L222) | BR45_TS10_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030566](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L223) | BR45_TS10_TC3 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-030568](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L225) | BR45_TS11_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-030569](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L226) | BR45_TS11_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030571](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L228) | BR45_TS12_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-030572](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L229) | BR45_TS12_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030574](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L231) | BR45_TS13_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-030575](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L232) | BR45_TS13_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030577](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L234) | BR45_TS14_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-030578](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L235) | BR45_TS14_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030580](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L237) | BR45_TS15_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-030581](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L238) | BR45_TS15_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030583](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L240) | BR45_TS16_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-030584](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L241) | BR45_TS16_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-030602](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L259) | BR45_TS73_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Merchandise Return → approved |
| [TC-030603](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L260) | BR45_TS74_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return → approved |
| [TC-030604](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L261) | BR45_TS75_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-030605](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L262) | BR45_TS76_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-030606](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L263) | BR45_TS77_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-030607](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L264) | BR45_TS78_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-030608](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L265) | BR45_TS79_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p9"></a>

### 9. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 31 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md - Defect 14](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-030321** (BR45_TS1_TC4) - BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-030321.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030321.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 30 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-030327](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L8) | BR45_TS1_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-030328](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L9) | BR45_TS1_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-030334](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L15) | BR45_TS1_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-030353](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L34) | BR45_TS2_TC4 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-030359](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L40) | BR45_TS2_TC10 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-030360](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L41) | BR45_TS2_TC11 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-030366](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L47) | BR45_TS2_TC17 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-030383](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L64) | BR45_TS3_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-030390](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L69) | BR45_TS3_TC6 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-030396](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L75) | BR45_TS3_TC12 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-030420](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L97) | BR45_TS4_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-030427](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L102) | BR45_TS4_TC6 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-030433](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L108) | BR45_TS4_TC12 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-030448](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L121) | BR45_TS5_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-030455](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L126) | BR45_TS5_TC6 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-030461](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L132) | BR45_TS5_TC12 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-030476](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L145) | BR45_TS6_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-030483](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L150) | BR45_TS6_TC6 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-030489](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L156) | BR45_TS6_TC12 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-030504](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L169) | BR45_TS7_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-030511](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L174) | BR45_TS7_TC6 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-030517](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L180) | BR45_TS7_TC12 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-030532](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L193) | BR45_TS8_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-030539](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L198) | BR45_TS8_TC6 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-030545](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L204) | BR45_TS8_TC12 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-030616](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L273) | BR45_TS1_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-030617](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L274) | BR45_TS2_TC2 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-030618](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L275) | BR45_TS2_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-030621](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L276) | BR45_TS66_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-030622](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L277) | BR45_TS74_TC1 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p10"></a>

### 10. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md - Defect 14](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-030625** (BR45_TS1_TC2) - BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 279](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L279)) |
| **Test data** | step 1: [TD-TC-030625.json](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030625.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 279](../../../../../../../Downloads/65_BR_dump_27_11/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L279)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `wells_fargo_paypoint_pinless_debit:main:20261130-173520-90931c` (validated 2026-11-30T17:35, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (43 test cases), 6 kinds of value awaited from the client or at run time (278 test cases), 4 findings the AI review checked and rejected (4 test cases), 129 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md](Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key wells_fargo_paypoint_pinless_debit:main:20261130-173520-90931c`
