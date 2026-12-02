# Shazam PINless run 65BR-27-11 - defects explained simply

This is the easy-read version of [Shazam_PINless_Defect_Demo_Sheet.md](Shazam_PINless_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `shazam_pinless_debit`, main part, 279 test cases · run key `shazam_pinless_debit:main:20261130-173720-d32666` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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
| 1 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-038634 | 20 | confirmed |
| 2 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p2) | High | TC-038604 | 173 | confirmed |
| 3 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p3) | High | TC-038617 | 63 | not reviewed - the same finding was sent to BUYPASS / SME on TC-038616 |
| 4 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-038800 | 5 | not reviewed - the same finding was rejected on TC-038799 |
| 5 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p5) | High | TC-038617 | 54 | not reviewed - the same finding was sent to BUYPASS / SME on TC-038616 |
| 6 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-038790 | 20 | not reviewed - the same finding was rejected on TC-038788 |
| 7 | [Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-038699 | 2 | not reviewed |
| 8 | [Expected Response Code not stated for a step, or several codes accepted](#p8) | Medium | TC-038621 | 67 | not reviewed - the same finding was sent to BUYPASS / SME on TC-038699 |
| 9 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p9) | Low | TC-038605 | 31 | not reviewed |
| 10 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-038909 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 20 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Shazam_PINless_Defect_Demo_Sheet.md - Defect 2](Shazam_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-038634** (BR65_TS1_TC33) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined ([test case line 31](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L31)) |
| **Test data** | **step 1: [TD-TC-038634.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038634.json)** |
| **Where is the issue** | step 1, [TD-TC-038634.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038634.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C2: Opened TD-TC-038634.json. This test of Shazam PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 193 files. |

**The test data lines - actual, then expected** (`TD-TC-038634.json`):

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
| [TC-038665](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L62) | BR65_TS2_TC32 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined |
| [TC-038693](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L87) | BR65_TS3_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-038698](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L91) | BR65_TS3_TC28 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-038700](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L93) | BR65_TS3_TC30 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-038702](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L95) | BR65_TS3_TC32 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-038730](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L120) | BR65_TS4_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined |
| [TC-038758](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L144) | BR65_TS5_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined |
| [TC-038786](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L168) | BR65_TS6_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined |
| [TC-038813](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L191) | BR65_TS7_TC23 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-038842](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L216) | BR65_TS8_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined |
| [TC-038847](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L220) | BR65_TS9_TC5 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined |
| [TC-038851](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L224) | BR65_TS10_TC4 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined |
| [TC-038854](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L227) | BR65_TS11_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-038857](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L230) | BR65_TS12_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined |
| [TC-038860](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L233) | BR65_TS13_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined |
| [TC-038863](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L236) | BR65_TS14_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined |
| [TC-038866](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L239) | BR65_TS15_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-038869](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L242) | BR65_TS16_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined |
| [TC-038909](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L279) | BR65_TS1_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p2"></a>

### 2. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 173 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Shazam_PINless_Defect_Demo_Sheet.md - Defect 6](Shazam_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-038604** (BR65_TS1_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved ([test case line 1](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L1)) |
| **Test data** | **step 1: [TD-TC-038604.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038604.json)** |
| **Where is the issue** | step 1, [TD-TC-038604.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038604.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0001` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| **What is the issue** | '0001' has Card Type '001', not 020 (Credit). |
| **AI review** | **CONFIRMED** (medium): Worklist main C5: Opened TD-TC-038604.json. This test of Shazam PINless sends Prompt Code 0001; Appendix E-2b lists 001 as the BUYPASS fleet card type, and the request also carries fleet data. A PINless POS Debit card must be issued by a debit network, so 001 does not describe this card. The network's test data files use card type 020 in 171 and 001 in 193 files. |

**The test data lines - actual, then expected** (`TD-TC-038604.json`):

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

TC-038605 (BR65_TS1_TC4), TC-038606 (BR65_TS1_TC5), TC-038607 (BR65_TS1_TC6), TC-038608 (BR65_TS1_TC7), TC-038609 (BR65_TS1_TC8), TC-038610 (BR65_TS1_TC9), TC-038611 (BR65_TS1_TC10), TC-038612 (BR65_TS1_TC11), TC-038613 (BR65_TS1_TC12), TC-038614 (BR65_TS1_TC13), TC-038615 (BR65_TS1_TC14), TC-038618 (BR65_TS1_TC17), TC-038619 (BR65_TS1_TC18), TC-038620 (BR65_TS1_TC19), TC-038628 (BR65_TS1_TC27), TC-038629 (BR65_TS1_TC28), TC-038630 (BR65_TS1_TC29), TC-038631 (BR65_TS1_TC30), TC-038632 (BR65_TS1_TC31), TC-038633 (BR65_TS1_TC32), TC-038635 (BR65_TS1_TC34), TC-038636 (BR65_TS2_TC3), TC-038637 (BR65_TS2_TC4), TC-038638 (BR65_TS2_TC5), TC-038639 (BR65_TS2_TC6), TC-038640 (BR65_TS2_TC7), TC-038641 (BR65_TS2_TC8), TC-038642 (BR65_TS2_TC9), TC-038643 (BR65_TS2_TC10), TC-038644 (BR65_TS2_TC11), TC-038645 (BR65_TS2_TC12), TC-038646 (BR65_TS2_TC13), TC-038647 (BR65_TS2_TC14), TC-038650 (BR65_TS2_TC17), TC-038651 (BR65_TS2_TC18), TC-038652 (BR65_TS2_TC19), TC-038653 (BR65_TS2_TC20), TC-038661 (BR65_TS2_TC28), TC-038662 (BR65_TS2_TC29), TC-038663 (BR65_TS2_TC30), TC-038664 (BR65_TS2_TC31), TC-038666 (BR65_TS2_TC33), TC-038667 (BR65_TS3_TC1), TC-038669 (BR65_TS3_TC2), TC-038670 (BR65_TS3_TC3), TC-038671 (BR65_TS3_TC4), TC-038672 (BR65_TS3_TC5), TC-038674 (BR65_TS3_TC6), TC-038675 (BR65_TS3_TC7), TC-038676 (BR65_TS3_TC8), TC-038677 (BR65_TS3_TC9), TC-038680 (BR65_TS3_TC12), TC-038682 (BR65_TS3_TC13), TC-038690 (BR65_TS3_TC21), TC-038691 (BR65_TS3_TC22), TC-038692 (BR65_TS3_TC23), TC-038695 (BR65_TS3_TC25), TC-038696 (BR65_TS3_TC26), TC-038697 (BR65_TS3_TC27), TC-038699 (BR65_TS3_TC29), TC-038701 (BR65_TS3_TC31), TC-038703 (BR65_TS3_TC33), TC-038704 (BR65_TS4_TC1), TC-038706 (BR65_TS4_TC2), TC-038707 (BR65_TS4_TC3), TC-038708 (BR65_TS4_TC4), TC-038709 (BR65_TS4_TC5), TC-038711 (BR65_TS4_TC6), TC-038712 (BR65_TS4_TC7), TC-038713 (BR65_TS4_TC8), TC-038714 (BR65_TS4_TC9), TC-038717 (BR65_TS4_TC12), TC-038719 (BR65_TS4_TC13), TC-038727 (BR65_TS4_TC21), TC-038728 (BR65_TS4_TC22), TC-038729 (BR65_TS4_TC23), TC-038732 (BR65_TS5_TC1), TC-038734 (BR65_TS5_TC2), TC-038735 (BR65_TS5_TC3), TC-038736 (BR65_TS5_TC4), TC-038737 (BR65_TS5_TC5), TC-038739 (BR65_TS5_TC6), TC-038740 (BR65_TS5_TC7), TC-038741 (BR65_TS5_TC8), TC-038742 (BR65_TS5_TC9), TC-038745 (BR65_TS5_TC12), TC-038747 (BR65_TS5_TC13), TC-038755 (BR65_TS5_TC21), TC-038756 (BR65_TS5_TC22), TC-038757 (BR65_TS5_TC23), TC-038760 (BR65_TS6_TC1), TC-038762 (BR65_TS6_TC2), TC-038763 (BR65_TS6_TC3), TC-038764 (BR65_TS6_TC4), TC-038765 (BR65_TS6_TC5), TC-038767 (BR65_TS6_TC6), TC-038768 (BR65_TS6_TC7), TC-038769 (BR65_TS6_TC8), TC-038770 (BR65_TS6_TC9), TC-038773 (BR65_TS6_TC12), TC-038775 (BR65_TS6_TC13), TC-038783 (BR65_TS6_TC21), TC-038784 (BR65_TS6_TC22), TC-038785 (BR65_TS6_TC23), TC-038788 (BR65_TS7_TC1), TC-038790 (BR65_TS7_TC2), TC-038791 (BR65_TS7_TC3), TC-038792 (BR65_TS7_TC4), TC-038793 (BR65_TS7_TC5), TC-038795 (BR65_TS7_TC6), TC-038796 (BR65_TS7_TC7), TC-038797 (BR65_TS7_TC8), TC-038798 (BR65_TS7_TC9), TC-038801 (BR65_TS7_TC12), TC-038802 (BR65_TS7_TC13), TC-038810 (BR65_TS7_TC21), TC-038811 (BR65_TS7_TC22), TC-038815 (BR65_TS7_TC24), TC-038816 (BR65_TS8_TC1), TC-038818 (BR65_TS8_TC2), TC-038819 (BR65_TS8_TC3), TC-038820 (BR65_TS8_TC4), TC-038821 (BR65_TS8_TC5), TC-038823 (BR65_TS8_TC6), TC-038824 (BR65_TS8_TC7), TC-038825 (BR65_TS8_TC8), TC-038826 (BR65_TS8_TC9), TC-038829 (BR65_TS8_TC12), TC-038831 (BR65_TS8_TC13), TC-038839 (BR65_TS8_TC21), TC-038840 (BR65_TS8_TC22), TC-038841 (BR65_TS8_TC23), TC-038844 (BR65_TS9_TC2), TC-038846 (BR65_TS9_TC4), TC-038848 (BR65_TS10_TC1), TC-038850 (BR65_TS10_TC3), TC-038852 (BR65_TS11_TC1), TC-038855 (BR65_TS12_TC1), TC-038858 (BR65_TS13_TC1), TC-038861 (BR65_TS14_TC1), TC-038864 (BR65_TS15_TC1), TC-038867 (BR65_TS16_TC1), TC-038870 (BR65_TS17_TC1), TC-038871 (BR65_TS18_TC1), TC-038872 (BR65_TS19_TC1), TC-038873 (BR65_TS20_TC1), TC-038874 (BR65_TS21_TC1), TC-038875 (BR65_TS22_TC1), TC-038876 (BR65_TS23_TC1), TC-038877 (BR65_TS66_TC2), TC-038878 (BR65_TS66_TC3), TC-038879 (BR65_TS67_TC1), TC-038880 (BR65_TS67_TC2), TC-038881 (BR65_TS68_TC1), TC-038882 (BR65_TS69_TC1), TC-038883 (BR65_TS70_TC1), TC-038884 (BR65_TS71_TC1), TC-038885 (BR65_TS72_TC1), TC-038886 (BR65_TS73_TC1), TC-038887 (BR65_TS74_TC2), TC-038888 (BR65_TS75_TC1), TC-038889 (BR65_TS76_TC1), TC-038890 (BR65_TS77_TC1), TC-038891 (BR65_TS78_TC1), TC-038892 (BR65_TS79_TC1), TC-038893 (BR65_TS80_TC1), TC-038894 (BR65_TS81_TC1), TC-038895 (BR65_TS82_TC1), TC-038896 (BR65_TS83_TC1), TC-038897 (BR65_TS84_TC1), TC-038898 (BR65_TS85_TC1), TC-038899 (BR65_TS86_TC1)

</details>

<a id="p3"></a>

### 3. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 63 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Shazam_PINless_Defect_Demo_Sheet.md - Defect 1](Shazam_PINless_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-038617** (BR65_TS1_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-038617.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038617.step1.purchase.json) · **step 2: [TD-TC-038617.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038617.step2.timeout-reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-038617.step2.timeout-reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038617.step2.timeout-reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0331` |
| **Expected** | `CardDiscretionaryBlockData` = `3103` - the expiry as YYMM (the original's MMYY `0331` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0331' (March 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3103'; the file repeats '0331', which read as YYMM is month '31' - not a valid month. |

**The test data lines - actual, then expected** (`TD-TC-038617.step2.timeout-reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0331",
// expected
"CardDiscretionaryBlockData": "3103",  // INFO: the wire message sends AccountNumber '=' this value: 5533427140027392=0331; D-16: expiry as YYMM - the original's MMYY 0331 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-038616 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C1: Opened TD-TC-038616.step1.purchase.json and TD-TC-038616.step2.timeout-reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0728) and repeats 0728, which read in the storage format YYMM is month 28 - not a valid month. ATL105 states the YYMM follow-on storage format for credit, debit and stored value processing, but not for PINless POS Debit card processing; that statement is not generalized to Shazam PINless. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 62 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-038621](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L18) | BR65_TS1_TC20 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038622](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L19) | BR65_TS1_TC21 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038623](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L20) | BR65_TS1_TC22 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038624](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L21) | BR65_TS1_TC23 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038625](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L22) | BR65_TS1_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038626](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L23) | BR65_TS1_TC25 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038648](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L45) | BR65_TS2_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038649](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L46) | BR65_TS2_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038654](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L51) | BR65_TS2_TC21 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038655](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L52) | BR65_TS2_TC22 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038656](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L53) | BR65_TS2_TC23 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038657](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L54) | BR65_TS2_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038658](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L55) | BR65_TS2_TC25 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038659](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L56) | BR65_TS2_TC26 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038678](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L73) | BR65_TS3_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038679](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L74) | BR65_TS3_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038683](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L77) | BR65_TS3_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038684](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L78) | BR65_TS3_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038685](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L79) | BR65_TS3_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038686](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L80) | BR65_TS3_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038687](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L81) | BR65_TS3_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038688](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L82) | BR65_TS3_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038715](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L106) | BR65_TS4_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038716](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L107) | BR65_TS4_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038720](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L110) | BR65_TS4_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038721](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L111) | BR65_TS4_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038722](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L112) | BR65_TS4_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038723](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L113) | BR65_TS4_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038724](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L114) | BR65_TS4_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038725](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L115) | BR65_TS4_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038743](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L130) | BR65_TS5_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038744](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L131) | BR65_TS5_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038748](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L134) | BR65_TS5_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038749](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L135) | BR65_TS5_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038750](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L136) | BR65_TS5_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038751](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L137) | BR65_TS5_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038752](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L138) | BR65_TS5_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038753](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L139) | BR65_TS5_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038771](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L154) | BR65_TS6_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038772](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L155) | BR65_TS6_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038776](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L158) | BR65_TS6_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038777](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L159) | BR65_TS6_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038778](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L160) | BR65_TS6_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038779](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L161) | BR65_TS6_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038780](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L162) | BR65_TS6_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038781](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L163) | BR65_TS6_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038799](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L178) | BR65_TS7_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038800](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L179) | BR65_TS7_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038803](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L182) | BR65_TS7_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038804](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L183) | BR65_TS7_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038805](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L184) | BR65_TS7_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038806](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L185) | BR65_TS7_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038807](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L186) | BR65_TS7_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038808](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L187) | BR65_TS7_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038827](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L202) | BR65_TS8_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038828](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L203) | BR65_TS8_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038832](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L206) | BR65_TS8_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038833](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L207) | BR65_TS8_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038834](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L208) | BR65_TS8_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038835](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L209) | BR65_TS8_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038836](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L210) | BR65_TS8_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038837](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L211) | BR65_TS8_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |

</details>

<a id="p4"></a>

### 4. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Shazam_PINless_Defect_Demo_Sheet.md - Defect 2](Shazam_PINless_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-038800** (BR65_TS7_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 179](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L179)) |
| **Test data** | **step 1: [TD-TC-038800.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038800.step1.purchase.json)** · **step 2: [TD-TC-038800.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038800.step2.timeout-reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-038800.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038800.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-038800.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-038799 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-038799.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Shazam PINless test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-038804](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L183) | BR65_TS7_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038805](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L184) | BR65_TS7_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038813](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L191) | BR65_TS7_TC23 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-038866](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L239) | BR65_TS15_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |

</details>

<a id="p5"></a>

### 5. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 54 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [Shazam_PINless_Defect_Demo_Sheet.md - Defect 3](Shazam_PINless_Defect_Demo_Sheet.md#d3)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-038617** (BR65_TS1_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L14)) |
| **Test data** | **step 1: [TD-TC-038617.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038617.step1.purchase.json)** · step 2: [TD-TC-038617.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038617.step2.timeout-reversal.json) |
| **Where is the issue** | step 1, [TD-TC-038617.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038617.step1.purchase.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0331` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '0331' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-038617.step1.purchase.json`):

```jsonc
// line 7 - actual
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// line 15 - actual
"CardDiscretionaryBlockData": "0331",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 3103 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3103 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-038616 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C3: Opened TD-TC-038616.step1.purchase.json (line 15) and the sidecar. The request is a contact chip test (Table 005 = 051, a negative test: Single rule broken: Purchase/Capture -> Time-out Reversal with Sequence Number not matching the original -> declined). The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 53 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-038621](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L18) | BR65_TS1_TC20 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038622](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L19) | BR65_TS1_TC21 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038623](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L20) | BR65_TS1_TC22 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038624](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L21) | BR65_TS1_TC23 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038625](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L22) | BR65_TS1_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038626](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L23) | BR65_TS1_TC25 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038627](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L24) | BR65_TS1_TC26 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-038648](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L45) | BR65_TS2_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038649](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L46) | BR65_TS2_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038654](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L51) | BR65_TS2_TC21 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038655](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L52) | BR65_TS2_TC22 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038656](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L53) | BR65_TS2_TC23 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038657](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L54) | BR65_TS2_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038658](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L55) | BR65_TS2_TC25 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038659](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L56) | BR65_TS2_TC26 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038660](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L57) | BR65_TS2_TC27 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-038678](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L73) | BR65_TS3_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038679](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L74) | BR65_TS3_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038683](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L77) | BR65_TS3_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038684](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L78) | BR65_TS3_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038685](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L79) | BR65_TS3_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038686](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L80) | BR65_TS3_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038687](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L81) | BR65_TS3_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038688](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L82) | BR65_TS3_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038689](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L83) | BR65_TS3_TC20 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-038715](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L106) | BR65_TS4_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038716](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L107) | BR65_TS4_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038720](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L110) | BR65_TS4_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038721](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L111) | BR65_TS4_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038722](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L112) | BR65_TS4_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038723](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L113) | BR65_TS4_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038724](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L114) | BR65_TS4_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038725](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L115) | BR65_TS4_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038726](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L116) | BR65_TS4_TC20 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-038827](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L202) | BR65_TS8_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-038828](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L203) | BR65_TS8_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-038832](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L206) | BR65_TS8_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038833](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L207) | BR65_TS8_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038834](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L208) | BR65_TS8_TC16 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-038835](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L209) | BR65_TS8_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038836](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L210) | BR65_TS8_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038837](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L211) | BR65_TS8_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038838](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L212) | BR65_TS8_TC20 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-038845](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L218) | BR65_TS9_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038849](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L222) | BR65_TS10_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038853](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L226) | BR65_TS11_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038856](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L229) | BR65_TS12_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038868](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L241) | BR65_TS16_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038900](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L273) | BR65_TS1_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-038901](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L274) | BR65_TS2_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-038902](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L275) | BR65_TS2_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-038905](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L276) | BR65_TS66_TC1 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-038906](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L277) | BR65_TS74_TC1 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p6"></a>

### 6. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 20 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Shazam_PINless_Defect_Demo_Sheet.md - Defect 6](Shazam_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-038790** (BR65_TS7_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 170](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L170)) |
| **Test data** | **step 1: [TD-TC-038790.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038790.json)** |
| **Where is the issue** | step 1, [TD-TC-038790.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038790.json#L58) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-038790.json`):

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

**Note:** the AI review checked this same validator finding on TC-038788 and rejected it (high confidence): Additional review of easy-read card P7 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-038788.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Shazam PINless test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 19 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-038791](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L171) | BR65_TS7_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-038792](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L172) | BR65_TS7_TC4 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-038793](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L173) | BR65_TS7_TC5 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-038795](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L174) | BR65_TS7_TC6 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-038796](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L175) | BR65_TS7_TC7 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-038797](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L176) | BR65_TS7_TC8 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-038798](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L177) | BR65_TS7_TC9 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-038801](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L180) | BR65_TS7_TC12 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-038802](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L181) | BR65_TS7_TC13 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-038803](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L182) | BR65_TS7_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038806](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L185) | BR65_TS7_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038807](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L186) | BR65_TS7_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038808](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L187) | BR65_TS7_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038809](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L188) | BR65_TS7_TC20 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-038810](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L189) | BR65_TS7_TC21 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-038811](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L190) | BR65_TS7_TC22 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-038815](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L192) | BR65_TS7_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-038864](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L237) | BR65_TS15_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-038865](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L238) | BR65_TS15_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p7"></a>

### 7. Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-11 / FIELD_EMPTY · technical details: [Shazam_PINless_Defect_Demo_Sheet.md - Defect 6](Shazam_PINless_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-038699** (BR65_TS3_TC29) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved ([test case line 92](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L92)) |
| **Test data** | **step 1: [TD-TC-038699.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038699.json)** |
| **Where is the issue** | step 1, [TD-TC-038699.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038699.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Populate Approval Number. |
| **What is the issue** | The field is empty, but the Approval Number is required on a reversal. |

**The test data lines - actual, then expected** (`TD-TC-038699.json`):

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
| [TC-038701](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L94) | BR65_TS3_TC31 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |

</details>

<a id="p8"></a>

### 8. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 67 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Shazam_PINless_Defect_Demo_Sheet.md - Defect 11](Shazam_PINless_Defect_Demo_Sheet.md#d11)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-038621** (BR65_TS1_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] ([test case line 18](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L18)) |
| **Test data** | step 1: [TD-TC-038621.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038621.step1.purchase.json) · step 2: [TD-TC-038621.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038621.step2.timeout-reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 18](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L18)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-038699 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-038699.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 66 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-038622](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L19) | BR65_TS1_TC21 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038624](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L21) | BR65_TS1_TC23 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038625](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L22) | BR65_TS1_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038626](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L23) | BR65_TS1_TC25 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038654](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L51) | BR65_TS2_TC21 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038655](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L52) | BR65_TS2_TC22 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038657](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L54) | BR65_TS2_TC24 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038658](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L55) | BR65_TS2_TC25 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038659](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L56) | BR65_TS2_TC26 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038683](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L77) | BR65_TS3_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038684](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L78) | BR65_TS3_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038686](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L80) | BR65_TS3_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038687](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L81) | BR65_TS3_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038688](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L82) | BR65_TS3_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038701](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L94) | BR65_TS3_TC31 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-038703](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L96) | BR65_TS3_TC33 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-038720](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L110) | BR65_TS4_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038721](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L111) | BR65_TS4_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038723](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L113) | BR65_TS4_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038724](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L114) | BR65_TS4_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038725](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L115) | BR65_TS4_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038748](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L134) | BR65_TS5_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038749](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L135) | BR65_TS5_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038751](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L137) | BR65_TS5_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038752](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L138) | BR65_TS5_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038753](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L139) | BR65_TS5_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038776](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L158) | BR65_TS6_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038777](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L159) | BR65_TS6_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038779](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L161) | BR65_TS6_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038780](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L162) | BR65_TS6_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038781](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L163) | BR65_TS6_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038803](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L182) | BR65_TS7_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038804](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L183) | BR65_TS7_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038806](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L185) | BR65_TS7_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038807](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L186) | BR65_TS7_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038808](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L187) | BR65_TS7_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038832](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L206) | BR65_TS8_TC14 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-038833](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L207) | BR65_TS8_TC15 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-038835](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L209) | BR65_TS8_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-038836](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L210) | BR65_TS8_TC18 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-038837](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L211) | BR65_TS8_TC19 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-038844](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L217) | BR65_TS9_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved |
| [TC-038845](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L218) | BR65_TS9_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038846](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L219) | BR65_TS9_TC4 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-038848](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L221) | BR65_TS10_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved |
| [TC-038849](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L222) | BR65_TS10_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038850](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L223) | BR65_TS10_TC3 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved |
| [TC-038852](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L225) | BR65_TS11_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved |
| [TC-038853](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L226) | BR65_TS11_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038855](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L228) | BR65_TS12_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-038856](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L229) | BR65_TS12_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038858](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L231) | BR65_TS13_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved |
| [TC-038859](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L232) | BR65_TS13_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038861](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L234) | BR65_TS14_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved |
| [TC-038862](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L235) | BR65_TS14_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038864](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L237) | BR65_TS15_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-038865](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L238) | BR65_TS15_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038867](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L240) | BR65_TS16_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved |
| [TC-038868](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L241) | BR65_TS16_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-038886](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L259) | BR65_TS73_TC1 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Merchandise Return → approved |
| [TC-038887](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L260) | BR65_TS74_TC2 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return → approved |
| [TC-038888](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L261) | BR65_TS75_TC1 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved |
| [TC-038889](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L262) | BR65_TS76_TC1 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved |
| [TC-038890](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L263) | BR65_TS77_TC1 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved |
| [TC-038891](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L264) | BR65_TS78_TC1 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved |
| [TC-038892](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L265) | BR65_TS79_TC1 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved |

</details>

<a id="p9"></a>

### 9. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 31 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Shazam_PINless_Defect_Demo_Sheet.md - Defect 14](Shazam_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-038605** (BR65_TS1_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-038605.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038605.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 30 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-038611](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L8) | BR65_TS1_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-038612](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L9) | BR65_TS1_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-038618](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L15) | BR65_TS1_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-038637](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L34) | BR65_TS2_TC4 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-038643](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L40) | BR65_TS2_TC10 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-038644](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L41) | BR65_TS2_TC11 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-038650](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L47) | BR65_TS2_TC17 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-038667](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L64) | BR65_TS3_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-038674](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L69) | BR65_TS3_TC6 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-038680](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L75) | BR65_TS3_TC12 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-038704](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L97) | BR65_TS4_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-038711](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L102) | BR65_TS4_TC6 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-038717](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L108) | BR65_TS4_TC12 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-038732](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L121) | BR65_TS5_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-038739](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L126) | BR65_TS5_TC6 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-038745](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L132) | BR65_TS5_TC12 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-038760](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L145) | BR65_TS6_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-038767](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L150) | BR65_TS6_TC6 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-038773](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L156) | BR65_TS6_TC12 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-038788](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L169) | BR65_TS7_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-038795](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L174) | BR65_TS7_TC6 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-038801](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L180) | BR65_TS7_TC12 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-038816](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L193) | BR65_TS8_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-038823](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L198) | BR65_TS8_TC6 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-038829](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L204) | BR65_TS8_TC12 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-038900](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L273) | BR65_TS1_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-038901](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L274) | BR65_TS2_TC2 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-038902](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L275) | BR65_TS2_TC1 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-038905](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L276) | BR65_TS66_TC1 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code sent empty → declined |
| [TC-038906](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L277) | BR65_TS74_TC1 | BUYPASS ATL105 Shazam PINless POS Debit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined |

</details>

<a id="p10"></a>

### 10. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [Shazam_PINless_Defect_Demo_Sheet.md - Defect 14](Shazam_PINless_Defect_Demo_Sheet.md#d14)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-038909** (BR65_TS1_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 279](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L279)) |
| **Test data** | step 1: [TD-TC-038909.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_data/TD-TC-038909.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 279](../../../../../../../Downloads/65_BR_dump_27_11/shazam_pinless_debit/test_cases/test_cases.jsonl#L279)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `shazam_pinless_debit:main:20261130-173720-d32666` (validated 2026-11-30T17:37, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (43 test cases), 6 kinds of value awaited from the client or at run time (278 test cases), 4 findings the AI review checked and rejected (4 test cases), 129 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Shazam_PINless_Defect_Demo_Sheet.md](Shazam_PINless_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key shazam_pinless_debit:main:20261130-173720-d32666`
