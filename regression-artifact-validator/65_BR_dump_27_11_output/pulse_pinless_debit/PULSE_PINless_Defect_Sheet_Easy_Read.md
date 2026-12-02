# PULSE PINless run 65BR-27-11 - defects explained simply

This is the easy-read version of [PULSE_PINless_Defect_Demo_Sheet.md](PULSE_PINless_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `pulse_pinless_debit`, main part, 280 test cases · run key `pulse_pinless_debit:main:20261130-173303-70ab3d` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**10 defects** in 276 test cases of the 280 test cases of this part · priority High 7 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-015297 | 20 | confirmed |
| 2 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p2) | High | TC-015267 | 174 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-015280 | 63 | not reviewed - the same finding was sent to BUYPASS / SME on TC-015279 |
| 4 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-015463 | 5 | not reviewed - the same finding was rejected on TC-015462 |
| 5 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p5) | High | TC-015280 | 54 | not reviewed - the same finding was sent to BUYPASS / SME on TC-015279 |
| 6 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-015453 | 21 | not reviewed - the same finding was rejected on TC-015451 |
| 7 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-015362 | 2 | not reviewed |
| 8 | [Expected Response Code not stated for a step, or several codes accepted](#p8) | Medium | TC-015284 | 67 | not reviewed - the same finding was sent to BUYPASS / SME on TC-015362 |
| 9 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p9) | Low | TC-015268 | 31 | not reviewed |
| 10 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-015573 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 20 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [PULSE_PINless_Defect_Demo_Sheet.md - Defect 2](PULSE_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-015297** (BR9_TS1_TC33) - BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined ([test case line 31](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L31)) |
| **Test data** | **step 1: [TD-TC-015297.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json)** |
| **Where is the issue** | step 1, [TD-TC-015297.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015297.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C2: Opened TD-TC-015297.json. This test of PULSE PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 194 files. |

**The test data lines - actual, then expected** (`TD-TC-015297.json`):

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
| [TC-015328](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L62) | BR9_TS2_TC32 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined |
| [TC-015356](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L87) | BR9_TS3_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-015361](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L91) | BR9_TS3_TC28 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-015363](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L93) | BR9_TS3_TC30 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-015365](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L95) | BR9_TS3_TC32 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-015393](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L120) | BR9_TS4_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-015421](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L144) | BR9_TS5_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-015449](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L168) | BR9_TS6_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-015476](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L191) | BR9_TS7_TC23 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-015506](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L217) | BR9_TS8_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-015511](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L221) | BR9_TS9_TC5 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined |
| [TC-015515](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L225) | BR9_TS10_TC4 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined |
| [TC-015518](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L228) | BR9_TS11_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-015521](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L231) | BR9_TS12_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-015524](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L234) | BR9_TS13_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-015527](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L237) | BR9_TS14_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-015530](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L240) | BR9_TS15_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-015533](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L243) | BR9_TS16_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-015573](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L280) | BR9_TS1_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p2"></a>

### 2. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 174 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [PULSE_PINless_Defect_Demo_Sheet.md - Defect 6](PULSE_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-015267** (BR9_TS1_TC3) - BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved ([test case line 1](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L1)) |
| **Test data** | **step 1: [TD-TC-015267.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json)** |
| **Where is the issue** | step 1, [TD-TC-015267.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015267.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C5: Opened TD-TC-015267.json. This test of PULSE PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 194 files. |

**The test data lines - actual, then expected** (`TD-TC-015267.json`):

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

<details><summary>The other 173 test cases with the same defect (ids only - click to open)</summary>

TC-015268 (BR9_TS1_TC4), TC-015269 (BR9_TS1_TC5), TC-015270 (BR9_TS1_TC6), TC-015271 (BR9_TS1_TC7), TC-015272 (BR9_TS1_TC8), TC-015273 (BR9_TS1_TC9), TC-015274 (BR9_TS1_TC10), TC-015275 (BR9_TS1_TC11), TC-015276 (BR9_TS1_TC12), TC-015277 (BR9_TS1_TC13), TC-015278 (BR9_TS1_TC14), TC-015281 (BR9_TS1_TC17), TC-015282 (BR9_TS1_TC18), TC-015283 (BR9_TS1_TC19), TC-015291 (BR9_TS1_TC27), TC-015292 (BR9_TS1_TC28), TC-015293 (BR9_TS1_TC29), TC-015294 (BR9_TS1_TC30), TC-015295 (BR9_TS1_TC31), TC-015296 (BR9_TS1_TC32), TC-015298 (BR9_TS1_TC34), TC-015299 (BR9_TS2_TC3), TC-015300 (BR9_TS2_TC4), TC-015301 (BR9_TS2_TC5), TC-015302 (BR9_TS2_TC6), TC-015303 (BR9_TS2_TC7), TC-015304 (BR9_TS2_TC8), TC-015305 (BR9_TS2_TC9), TC-015306 (BR9_TS2_TC10), TC-015307 (BR9_TS2_TC11), TC-015308 (BR9_TS2_TC12), TC-015309 (BR9_TS2_TC13), TC-015310 (BR9_TS2_TC14), TC-015313 (BR9_TS2_TC17), TC-015314 (BR9_TS2_TC18), TC-015315 (BR9_TS2_TC19), TC-015316 (BR9_TS2_TC20), TC-015324 (BR9_TS2_TC28), TC-015325 (BR9_TS2_TC29), TC-015326 (BR9_TS2_TC30), TC-015327 (BR9_TS2_TC31), TC-015329 (BR9_TS2_TC33), TC-015330 (BR9_TS3_TC1), TC-015332 (BR9_TS3_TC2), TC-015333 (BR9_TS3_TC3), TC-015334 (BR9_TS3_TC4), TC-015335 (BR9_TS3_TC5), TC-015337 (BR9_TS3_TC6), TC-015338 (BR9_TS3_TC7), TC-015339 (BR9_TS3_TC8), TC-015340 (BR9_TS3_TC9), TC-015343 (BR9_TS3_TC12), TC-015345 (BR9_TS3_TC13), TC-015353 (BR9_TS3_TC21), TC-015354 (BR9_TS3_TC22), TC-015355 (BR9_TS3_TC23), TC-015358 (BR9_TS3_TC25), TC-015359 (BR9_TS3_TC26), TC-015360 (BR9_TS3_TC27), TC-015362 (BR9_TS3_TC29), TC-015364 (BR9_TS3_TC31), TC-015366 (BR9_TS3_TC33), TC-015367 (BR9_TS4_TC1), TC-015369 (BR9_TS4_TC2), TC-015370 (BR9_TS4_TC3), TC-015371 (BR9_TS4_TC4), TC-015372 (BR9_TS4_TC5), TC-015374 (BR9_TS4_TC6), TC-015375 (BR9_TS4_TC7), TC-015376 (BR9_TS4_TC8), TC-015377 (BR9_TS4_TC9), TC-015380 (BR9_TS4_TC12), TC-015382 (BR9_TS4_TC13), TC-015390 (BR9_TS4_TC21), TC-015391 (BR9_TS4_TC22), TC-015392 (BR9_TS4_TC23), TC-015395 (BR9_TS5_TC1), TC-015397 (BR9_TS5_TC2), TC-015398 (BR9_TS5_TC3), TC-015399 (BR9_TS5_TC4), TC-015400 (BR9_TS5_TC5), TC-015402 (BR9_TS5_TC6), TC-015403 (BR9_TS5_TC7), TC-015404 (BR9_TS5_TC8), TC-015405 (BR9_TS5_TC9), TC-015408 (BR9_TS5_TC12), TC-015410 (BR9_TS5_TC13), TC-015418 (BR9_TS5_TC21), TC-015419 (BR9_TS5_TC22), TC-015420 (BR9_TS5_TC23), TC-015423 (BR9_TS6_TC1), TC-015425 (BR9_TS6_TC2), TC-015426 (BR9_TS6_TC3), TC-015427 (BR9_TS6_TC4), TC-015428 (BR9_TS6_TC5), TC-015430 (BR9_TS6_TC6), TC-015431 (BR9_TS6_TC7), TC-015432 (BR9_TS6_TC8), TC-015433 (BR9_TS6_TC9), TC-015436 (BR9_TS6_TC12), TC-015438 (BR9_TS6_TC13), TC-015446 (BR9_TS6_TC21), TC-015447 (BR9_TS6_TC22), TC-015448 (BR9_TS6_TC23), TC-015451 (BR9_TS7_TC1), TC-015453 (BR9_TS7_TC2), TC-015454 (BR9_TS7_TC3), TC-015455 (BR9_TS7_TC4), TC-015456 (BR9_TS7_TC5), TC-015458 (BR9_TS7_TC6), TC-015459 (BR9_TS7_TC7), TC-015460 (BR9_TS7_TC8), TC-015461 (BR9_TS7_TC9), TC-015464 (BR9_TS7_TC12), TC-015465 (BR9_TS7_TC13), TC-015473 (BR9_TS7_TC21), TC-015474 (BR9_TS7_TC22), TC-015478 (BR9_TS7_TC24), TC-015479 (BR9_TS7_TC25), TC-015480 (BR9_TS8_TC1), TC-015482 (BR9_TS8_TC2), TC-015483 (BR9_TS8_TC3), TC-015484 (BR9_TS8_TC4), TC-015485 (BR9_TS8_TC5), TC-015487 (BR9_TS8_TC6), TC-015488 (BR9_TS8_TC7), TC-015489 (BR9_TS8_TC8), TC-015490 (BR9_TS8_TC9), TC-015493 (BR9_TS8_TC12), TC-015495 (BR9_TS8_TC13), TC-015503 (BR9_TS8_TC21), TC-015504 (BR9_TS8_TC22), TC-015505 (BR9_TS8_TC23), TC-015508 (BR9_TS9_TC2), TC-015510 (BR9_TS9_TC4), TC-015512 (BR9_TS10_TC1), TC-015514 (BR9_TS10_TC3), TC-015516 (BR9_TS11_TC1), TC-015519 (BR9_TS12_TC1), TC-015522 (BR9_TS13_TC1), TC-015525 (BR9_TS14_TC1), TC-015528 (BR9_TS15_TC1), TC-015531 (BR9_TS16_TC1), TC-015534 (BR9_TS17_TC1), TC-015535 (BR9_TS18_TC1), TC-015536 (BR9_TS19_TC1), TC-015537 (BR9_TS20_TC1), TC-015538 (BR9_TS21_TC1), TC-015539 (BR9_TS22_TC1), TC-015540 (BR9_TS23_TC1), TC-015541 (BR9_TS66_TC2), TC-015542 (BR9_TS66_TC3), TC-015543 (BR9_TS67_TC1), TC-015544 (BR9_TS67_TC2), TC-015545 (BR9_TS68_TC1), TC-015546 (BR9_TS69_TC1), TC-015547 (BR9_TS70_TC1), TC-015548 (BR9_TS71_TC1), TC-015549 (BR9_TS72_TC1), TC-015550 (BR9_TS73_TC1), TC-015551 (BR9_TS74_TC2), TC-015552 (BR9_TS75_TC1), TC-015553 (BR9_TS76_TC1), TC-015554 (BR9_TS77_TC1), TC-015555 (BR9_TS78_TC1), TC-015556 (BR9_TS79_TC1), TC-015557 (BR9_TS80_TC1), TC-015558 (BR9_TS81_TC1), TC-015559 (BR9_TS82_TC1), TC-015560 (BR9_TS83_TC1), TC-015561 (BR9_TS84_TC1), TC-015562 (BR9_TS85_TC1), TC-015563 (BR9_TS86_TC1)

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 63 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [PULSE_PINless_Defect_Demo_Sheet.md - Defect 1](PULSE_PINless_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-015280** (BR9_TS1_TC16) - BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-015280.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json) · **step 2: [TD-TC-015280.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-015280.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0232` |
| **Expected** | `CardDiscretionaryBlockData` = `3202` - the expiry as YYMM (the original's MMYY `0232` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0232' (February 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3202'; the file repeats '0232', which read as YYMM is month '32' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-015280.step2.timeout-reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0232",
// expected
"CardDiscretionaryBlockData": "3202",  // INFO: the wire message sends AccountNumber '=' this value: 5567116104165996=0232; D-16: expiry as YYMM - the original's MMYY 0232 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-015279 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-015279.step1.purchase.json and TD-TC-015279.step2.timeout-reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0330) and repeats 0330, which read in the storage format YYMM is month 30 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for PINless POS Debit card processing; that statement is not generalized to PULSE PINless. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 62 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015284](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L18) | BR9_TS1_TC20 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015285](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L19) | BR9_TS1_TC21 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015286](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L20) | BR9_TS1_TC22 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015287](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L21) | BR9_TS1_TC23 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015288](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L22) | BR9_TS1_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015289](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L23) | BR9_TS1_TC25 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015311](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L45) | BR9_TS2_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015312](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L46) | BR9_TS2_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015317](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L51) | BR9_TS2_TC21 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015318](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L52) | BR9_TS2_TC22 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015319](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L53) | BR9_TS2_TC23 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015320](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L54) | BR9_TS2_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015321](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L55) | BR9_TS2_TC25 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015322](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L56) | BR9_TS2_TC26 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015341](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L73) | BR9_TS3_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015342](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L74) | BR9_TS3_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015346](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L77) | BR9_TS3_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015347](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L78) | BR9_TS3_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015348](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L79) | BR9_TS3_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015349](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L80) | BR9_TS3_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015350](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L81) | BR9_TS3_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015351](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L82) | BR9_TS3_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015378](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L106) | BR9_TS4_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015379](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L107) | BR9_TS4_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015383](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L110) | BR9_TS4_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015384](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L111) | BR9_TS4_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015385](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L112) | BR9_TS4_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015386](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L113) | BR9_TS4_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015387](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L114) | BR9_TS4_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015388](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L115) | BR9_TS4_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015406](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L130) | BR9_TS5_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015407](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L131) | BR9_TS5_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015411](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L134) | BR9_TS5_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015412](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L135) | BR9_TS5_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015413](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L136) | BR9_TS5_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015414](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L137) | BR9_TS5_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015415](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L138) | BR9_TS5_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015416](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L139) | BR9_TS5_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015434](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L154) | BR9_TS6_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015435](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L155) | BR9_TS6_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015439](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L158) | BR9_TS6_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015440](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L159) | BR9_TS6_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015441](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L160) | BR9_TS6_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015442](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L161) | BR9_TS6_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015443](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L162) | BR9_TS6_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015444](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L163) | BR9_TS6_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015462](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L178) | BR9_TS7_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015463](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L179) | BR9_TS7_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015466](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L182) | BR9_TS7_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015467](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L183) | BR9_TS7_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015468](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L184) | BR9_TS7_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015469](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L185) | BR9_TS7_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015470](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L186) | BR9_TS7_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015471](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L187) | BR9_TS7_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015491](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L203) | BR9_TS8_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015492](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L204) | BR9_TS8_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015496](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L207) | BR9_TS8_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015497](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L208) | BR9_TS8_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015498](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L209) | BR9_TS8_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015499](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L210) | BR9_TS8_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015500](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L211) | BR9_TS8_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015501](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L212) | BR9_TS8_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |

</details>

<a id="p4"></a>

### 4. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [PULSE_PINless_Defect_Demo_Sheet.md - Defect 2](PULSE_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-015463** (BR9_TS7_TC11) - BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 179](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L179)) |
| **Test data** | **step 1: [TD-TC-015463.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015463.step1.purchase.json)** · **step 2: [TD-TC-015463.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015463.step2.timeout-reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-015463.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015463.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-015463.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-015462 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-015462.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a PULSE PINless test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015467](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L183) | BR9_TS7_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015468](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L184) | BR9_TS7_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015476](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L191) | BR9_TS7_TC23 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-015530](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L240) | BR9_TS15_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |

</details>

<a id="p5"></a>

### 5. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 54 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [PULSE_PINless_Defect_Demo_Sheet.md - Defect 3](PULSE_PINless_Defect_Demo_Sheet.md#d3)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-015280** (BR9_TS1_TC16) - BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L14)) |
| **Test data** | **step 1: [TD-TC-015280.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json)** · step 2: [TD-TC-015280.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step2.timeout-reversal.json) |
| **Where is the issue** | step 1, [TD-TC-015280.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0232` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '0232' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-015280.step1.purchase.json`):

```jsonc
// line 7 - actual
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// line 15 - actual
"CardDiscretionaryBlockData": "0232",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 3202 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3202 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-015279 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C3: Opened TD-TC-015279.step1.purchase.json (line 15) and the sidecar. The request is a contact chip test (Table 005 = 051, a negative test: Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined). The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 53 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015284](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L18) | BR9_TS1_TC20 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015285](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L19) | BR9_TS1_TC21 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015286](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L20) | BR9_TS1_TC22 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015287](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L21) | BR9_TS1_TC23 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015288](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L22) | BR9_TS1_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015289](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L23) | BR9_TS1_TC25 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015290](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L24) | BR9_TS1_TC26 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015311](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L45) | BR9_TS2_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015312](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L46) | BR9_TS2_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015317](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L51) | BR9_TS2_TC21 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015318](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L52) | BR9_TS2_TC22 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015319](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L53) | BR9_TS2_TC23 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015320](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L54) | BR9_TS2_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015321](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L55) | BR9_TS2_TC25 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015322](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L56) | BR9_TS2_TC26 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015323](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L57) | BR9_TS2_TC27 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015341](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L73) | BR9_TS3_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015342](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L74) | BR9_TS3_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015346](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L77) | BR9_TS3_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015347](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L78) | BR9_TS3_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015348](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L79) | BR9_TS3_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015349](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L80) | BR9_TS3_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015350](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L81) | BR9_TS3_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015351](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L82) | BR9_TS3_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015352](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L83) | BR9_TS3_TC20 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015378](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L106) | BR9_TS4_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015379](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L107) | BR9_TS4_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015383](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L110) | BR9_TS4_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015384](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L111) | BR9_TS4_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015385](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L112) | BR9_TS4_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015386](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L113) | BR9_TS4_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015387](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L114) | BR9_TS4_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015388](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L115) | BR9_TS4_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015389](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L116) | BR9_TS4_TC20 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015491](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L203) | BR9_TS8_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-015492](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L204) | BR9_TS8_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-015496](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L207) | BR9_TS8_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015497](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L208) | BR9_TS8_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015498](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L209) | BR9_TS8_TC16 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-015499](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L210) | BR9_TS8_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015500](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L211) | BR9_TS8_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015501](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L212) | BR9_TS8_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015502](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L213) | BR9_TS8_TC20 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015509](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219) | BR9_TS9_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015513](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L223) | BR9_TS10_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015517](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L227) | BR9_TS11_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015520](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L230) | BR9_TS12_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015532](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L242) | BR9_TS16_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015564](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L274) | BR9_TS1_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-015565](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L275) | BR9_TS2_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-015566](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L276) | BR9_TS2_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-015569](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L277) | BR9_TS66_TC1 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-015570](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L278) | BR9_TS74_TC1 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p6"></a>

### 6. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 21 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [PULSE_PINless_Defect_Demo_Sheet.md - Defect 6](PULSE_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-015453** (BR9_TS7_TC2) - BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 170](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L170)) |
| **Test data** | **step 1: [TD-TC-015453.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015453.json)** |
| **Where is the issue** | step 1, [TD-TC-015453.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015453.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-015453.json`):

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

**Note:** the AI review checked this same validator finding on TC-015451 and rejected it (high confidence): Additional review of easy-read card P7 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-015451.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a PULSE PINless test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 20 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015454](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L171) | BR9_TS7_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-015455](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L172) | BR9_TS7_TC4 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-015456](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L173) | BR9_TS7_TC5 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-015458](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L174) | BR9_TS7_TC6 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-015459](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L175) | BR9_TS7_TC7 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-015460](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L176) | BR9_TS7_TC8 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-015461](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L177) | BR9_TS7_TC9 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-015464](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L180) | BR9_TS7_TC12 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-015465](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L181) | BR9_TS7_TC13 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-015466](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L182) | BR9_TS7_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015469](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L185) | BR9_TS7_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015470](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L186) | BR9_TS7_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015471](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L187) | BR9_TS7_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015472](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L188) | BR9_TS7_TC20 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-015473](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L189) | BR9_TS7_TC21 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-015474](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L190) | BR9_TS7_TC22 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-015478](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L192) | BR9_TS7_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-015479](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L193) | BR9_TS7_TC25 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (no match), result returned → approved |
| [TC-015528](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L238) | BR9_TS15_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-015529](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L239) | BR9_TS15_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p7"></a>

### 7. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [PULSE_PINless_Defect_Demo_Sheet.md - Defect 6](PULSE_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-015362** (BR9_TS3_TC29) - BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved ([test case line 92](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L92)) |
| **Test data** | **step 1: [TD-TC-015362.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json)** |
| **Where is the issue** | step 1, [TD-TC-015362.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015362.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a reversal. |

**The test data lines - actual, then expected** (`TD-TC-015362.json`):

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
| [TC-015364](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L94) | BR9_TS3_TC31 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p8"></a>

### 8. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 67 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [PULSE_PINless_Defect_Demo_Sheet.md - Defect 11](PULSE_PINless_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-015284** (BR9_TS1_TC20) - BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] ([test case line 18](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L18)) |
| **Test data** | step 1: [TD-TC-015284.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015284.step1.purchase.json) · step 2: [TD-TC-015284.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015284.step2.timeout-reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 18](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L18)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-015362 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-015362.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 66 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015285](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L19) | BR9_TS1_TC21 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015287](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L21) | BR9_TS1_TC23 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015288](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L22) | BR9_TS1_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015289](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L23) | BR9_TS1_TC25 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015317](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L51) | BR9_TS2_TC21 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015318](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L52) | BR9_TS2_TC22 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015320](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L54) | BR9_TS2_TC24 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015321](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L55) | BR9_TS2_TC25 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015322](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L56) | BR9_TS2_TC26 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015346](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L77) | BR9_TS3_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015347](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L78) | BR9_TS3_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015349](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L80) | BR9_TS3_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015350](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L81) | BR9_TS3_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015351](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L82) | BR9_TS3_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015364](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L94) | BR9_TS3_TC31 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-015366](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L96) | BR9_TS3_TC33 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-015383](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L110) | BR9_TS4_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015384](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L111) | BR9_TS4_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015386](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L113) | BR9_TS4_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015387](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L114) | BR9_TS4_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015388](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L115) | BR9_TS4_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015411](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L134) | BR9_TS5_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015412](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L135) | BR9_TS5_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015414](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L137) | BR9_TS5_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015415](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L138) | BR9_TS5_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015416](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L139) | BR9_TS5_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015439](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L158) | BR9_TS6_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015440](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L159) | BR9_TS6_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015442](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L161) | BR9_TS6_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015443](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L162) | BR9_TS6_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015444](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L163) | BR9_TS6_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015466](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L182) | BR9_TS7_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015467](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L183) | BR9_TS7_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015469](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L185) | BR9_TS7_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015470](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L186) | BR9_TS7_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015471](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L187) | BR9_TS7_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015496](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L207) | BR9_TS8_TC14 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-015497](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L208) | BR9_TS8_TC15 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-015499](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L210) | BR9_TS8_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-015500](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L211) | BR9_TS8_TC18 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-015501](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L212) | BR9_TS8_TC19 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-015508](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L218) | BR9_TS9_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved |
| [TC-015509](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L219) | BR9_TS9_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015510](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L220) | BR9_TS9_TC4 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-015512](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L222) | BR9_TS10_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved |
| [TC-015513](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L223) | BR9_TS10_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015514](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L224) | BR9_TS10_TC3 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-015516](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L226) | BR9_TS11_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-015517](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L227) | BR9_TS11_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015519](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L229) | BR9_TS12_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-015520](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L230) | BR9_TS12_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015522](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L232) | BR9_TS13_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-015523](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L233) | BR9_TS13_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015525](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L235) | BR9_TS14_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-015526](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L236) | BR9_TS14_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015528](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L238) | BR9_TS15_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-015529](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L239) | BR9_TS15_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015531](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L241) | BR9_TS16_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-015532](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L242) | BR9_TS16_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-015550](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L260) | BR9_TS73_TC1 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Merchandise Return → approved |
| [TC-015551](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L261) | BR9_TS74_TC2 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return → approved |
| [TC-015552](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L262) | BR9_TS75_TC1 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-015553](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L263) | BR9_TS76_TC1 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-015554](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L264) | BR9_TS77_TC1 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-015555](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L265) | BR9_TS78_TC1 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-015556](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L266) | BR9_TS79_TC1 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p9"></a>

### 9. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 31 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [PULSE_PINless_Defect_Demo_Sheet.md - Defect 14](PULSE_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-015268** (BR9_TS1_TC4) - BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-015268.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015268.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 30 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-015274](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L8) | BR9_TS1_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-015275](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L9) | BR9_TS1_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-015281](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L15) | BR9_TS1_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-015300](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L34) | BR9_TS2_TC4 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-015306](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L40) | BR9_TS2_TC10 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-015307](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L41) | BR9_TS2_TC11 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-015313](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L47) | BR9_TS2_TC17 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-015330](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L64) | BR9_TS3_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-015337](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L69) | BR9_TS3_TC6 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-015343](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L75) | BR9_TS3_TC12 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-015367](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L97) | BR9_TS4_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-015374](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L102) | BR9_TS4_TC6 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-015380](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L108) | BR9_TS4_TC12 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-015395](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L121) | BR9_TS5_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-015402](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L126) | BR9_TS5_TC6 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-015408](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L132) | BR9_TS5_TC12 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-015423](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L145) | BR9_TS6_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-015430](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L150) | BR9_TS6_TC6 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-015436](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L156) | BR9_TS6_TC12 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-015451](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L169) | BR9_TS7_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-015458](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L174) | BR9_TS7_TC6 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-015464](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L180) | BR9_TS7_TC12 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-015480](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L194) | BR9_TS8_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-015487](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L199) | BR9_TS8_TC6 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-015493](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L205) | BR9_TS8_TC12 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-015564](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L274) | BR9_TS1_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-015565](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L275) | BR9_TS2_TC2 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-015566](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L276) | BR9_TS2_TC1 | BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-015569](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L277) | BR9_TS66_TC1 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-015570](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L278) | BR9_TS74_TC1 | BUYPASS ATL105 PULSE PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p10"></a>

### 10. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [PULSE_PINless_Defect_Demo_Sheet.md - Defect 14](PULSE_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-015573** (BR9_TS1_TC2) - BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 280](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L280)) |
| **Test data** | step 1: [TD-TC-015573.json](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_data/TD-TC-015573.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 280](../../../../../../../Downloads/65_BR_dump_27_11/pulse_pinless_debit/test_cases/test_cases.jsonl#L280)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `pulse_pinless_debit:main:20261130-173303-70ab3d` (validated 2026-11-30T17:33, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (44 test cases), 6 kinds of value awaited from the client or at run time (279 test cases), 4 findings the AI review checked and rejected (4 test cases), 130 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [PULSE_PINless_Defect_Demo_Sheet.md](PULSE_PINless_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key pulse_pinless_debit:main:20261130-173303-70ab3d`
