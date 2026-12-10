# Visa Credit run 65BR-27-11 - defects explained simply

This is the easy-read version of [Visa_Credit_Defect_Demo_Sheet.md](Visa_Credit_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `visa_credit`, main part, 844 test cases · run key `visa_credit:main:20261130-165656-52a756` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**12 defects** in 840 test cases of the 844 test cases of this part · priority High 8 · Medium 1 · Low 3

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Totals Request does not match the transactions of the flow](#p1) | High | TC-012860 | 28 | confirmed |
| 2 | [Account Number is not valid (Other negative tests that break a second rule besides the one under test)](#p2) | High | TC-012482 | 265 | not reviewed - the same finding was rejected on TC-012507 |
| 3 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p3) | High | TC-012743 | 32 | not reviewed - the same finding was rejected on TC-012742 |
| 4 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p4) | High | TC-013343 | 1 | not reviewed |
| 5 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p5) | High | TC-013344 | 1 | not reviewed - the same finding was sent to BUYPASS / SME on TC-013343 |
| 6 | [Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-012466 | 574 | not reviewed - the same finding was rejected on TC-012598 |
| 7 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-012729 | 66 | not reviewed - the same finding was rejected on TC-012727 |
| 8 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-012884 | 9 | not reviewed - the same finding was rejected on TC-012861 |
| 9 | [Expected Response Code not stated for a step, or several codes accepted](#p9) | Medium | TC-012488 | 296 | not reviewed - the same finding was sent to BUYPASS / SME on TC-012487 |
| 10 | [The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-012489 | 50 | not reviewed |
| 11 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p11) | Low | TC-012466 | 43 | not reviewed |
| 12 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p12) | Low | TC-013347 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 28 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 3](Visa_Credit_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-012860** (BR2_TS11_TC21) - BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 358](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358)) |
| **Test data** | step 1: [TD-TC-012860.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json) · step 2: [TD-TC-012860.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json) · **step 3: [TD-TC-012860.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-012860.step3.totals.json`):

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

<details><summary>The other 27 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-012861](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L359) | BR2_TS11_TC22 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-012883](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L381) | BR2_TS12_TC19 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-012884](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L382) | BR2_TS12_TC20 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-012906](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L404) | BR2_TS13_TC19 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-012907](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L405) | BR2_TS13_TC20 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-012926](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L424) | BR2_TS14_TC17 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-012927](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L425) | BR2_TS14_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-012946](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L444) | BR2_TS15_TC17 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-012947](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L445) | BR2_TS15_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-012966](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L464) | BR2_TS16_TC17 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-012967](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L465) | BR2_TS16_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-012986](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L484) | BR2_TS17_TC17 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-012987](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L485) | BR2_TS17_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013006](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L504) | BR2_TS18_TC17 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-013007](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L505) | BR2_TS18_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013020](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L518) | BR2_TS19_TC11 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-013021](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L519) | BR2_TS19_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013046](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L544) | BR2_TS20_TC11 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-013047](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L545) | BR2_TS20_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013056](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L554) | BR2_TS21_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013065](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L563) | BR2_TS22_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013074](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L572) | BR2_TS23_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013083](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L581) | BR2_TS24_TC7 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013091](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L589) | BR2_TS25_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013099](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L597) | BR2_TS26_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013107](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L605) | BR2_TS27_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013115](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L613) | BR2_TS28_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p2"></a>

### 2. Account Number is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 265 · **Priority:** High · **Defect id:** D-09 / FIELD_2 · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 1](Visa_Credit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-012482** (BR2_TS1_TC19) - BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 18](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L18)) |
| **Test data** | **step 1: [TD-TC-012482.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012482.step1.purchase.json)** · **step 2: [TD-TC-012482.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012482.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-012482.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012482.step1.purchase.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105 |
| **Actual** | `4301405462589788` |
| **Expected** | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| **What is the issue** | '4301405462589788' has BIN 430140, which is not in the MasterCard range. |

**The test data lines - actual, then expected** (`TD-TC-012482.step1.purchase.json`):

```jsonc
// line 14 - actual
"AccountNumber": "4301405462589788",
// expected
"AccountNumber": "4301405462589788",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)
- **ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356)
- **Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=56)

**Note:** the AI review checked this same validator finding on TC-012507 and rejected it (high confidence): Worklist main E2: Opened TD-TC-012507.json line 14 and its sidecar (Account Number declared as an awaited client value). The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Visa Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the MasterCard-range finding is a framework false positive for this network. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 264 test cases with the same defect (ids only - click to open)</summary>

TC-012483 (BR2_TS1_TC20), TC-012484 (BR2_TS1_TC21), TC-012491 (BR2_TS1_TC28), TC-012492 (BR2_TS1_TC29), TC-012526 (BR2_TS2_TC18), TC-012527 (BR2_TS2_TC19), TC-012528 (BR2_TS2_TC20), TC-012529 (BR2_TS2_TC21), TC-012537 (BR2_TS2_TC29), TC-012538 (BR2_TS2_TC30), TC-012551 (BR2_TS2_TC43), TC-012570 (BR2_TS3_TC12), TC-012571 (BR2_TS3_TC13), TC-012572 (BR2_TS3_TC14), TC-012573 (BR2_TS3_TC15), TC-012581 (BR2_TS3_TC22), TC-012582 (BR2_TS3_TC23), TC-012593 (BR2_TS3_TC34), TC-012595 (BR2_TS3_TC36), TC-012596 (BR2_TS3_TC37), TC-012597 (BR2_TS3_TC38), TC-012621 (BR2_TS4_TC11), TC-012622 (BR2_TS4_TC12), TC-012623 (BR2_TS4_TC13), TC-012624 (BR2_TS4_TC14), TC-012631 (BR2_TS4_TC20), TC-012632 (BR2_TS4_TC21), TC-012643 (BR2_TS4_TC32), TC-012660 (BR2_TS5_TC11), TC-012661 (BR2_TS5_TC12), TC-012662 (BR2_TS5_TC13), TC-012663 (BR2_TS5_TC14), TC-012671 (BR2_TS5_TC20), TC-012672 (BR2_TS5_TC21), TC-012683 (BR2_TS5_TC32), TC-012702 (BR2_TS6_TC11), TC-012703 (BR2_TS6_TC12), TC-012704 (BR2_TS6_TC13), TC-012705 (BR2_TS6_TC14), TC-012712 (BR2_TS6_TC20), TC-012713 (BR2_TS6_TC21), TC-012724 (BR2_TS6_TC32), TC-012742 (BR2_TS7_TC11), TC-012743 (BR2_TS7_TC12), TC-012744 (BR2_TS7_TC13), TC-012745 (BR2_TS7_TC14), TC-012753 (BR2_TS7_TC22), TC-012754 (BR2_TS7_TC23), TC-012765 (BR2_TS7_TC33), TC-012788 (BR2_TS8_TC11), TC-012789 (BR2_TS8_TC12), TC-012790 (BR2_TS8_TC13), TC-012791 (BR2_TS8_TC14), TC-012798 (BR2_TS8_TC20), TC-012799 (BR2_TS8_TC21), TC-012810 (BR2_TS8_TC32), TC-012814 (BR2_TS9_TC4), TC-012815 (BR2_TS9_TC5), TC-012816 (BR2_TS9_TC6), TC-012817 (BR2_TS9_TC7), TC-012821 (BR2_TS9_TC11), TC-012822 (BR2_TS9_TC12), TC-012826 (BR2_TS9_TC16), TC-012828 (BR2_TS10_TC2), TC-012829 (BR2_TS10_TC3), TC-012830 (BR2_TS10_TC4), TC-012831 (BR2_TS10_TC5), TC-012835 (BR2_TS10_TC9), TC-012836 (BR2_TS10_TC10), TC-012840 (BR2_TS10_TC14), TC-012843 (BR2_TS11_TC4), TC-012844 (BR2_TS11_TC5), TC-012845 (BR2_TS11_TC6), TC-012846 (BR2_TS11_TC7), TC-012857 (BR2_TS11_TC18), TC-012863 (BR2_TS11_TC24), TC-012864 (BR2_TS11_TC25), TC-012866 (BR2_TS12_TC2), TC-012867 (BR2_TS12_TC3), TC-012868 (BR2_TS12_TC4), TC-012869 (BR2_TS12_TC5), TC-012880 (BR2_TS12_TC16), TC-012886 (BR2_TS12_TC22), TC-012887 (BR2_TS12_TC23), TC-012891 (BR2_TS13_TC4), TC-012892 (BR2_TS13_TC5), TC-012893 (BR2_TS13_TC6), TC-012894 (BR2_TS13_TC7), TC-012903 (BR2_TS13_TC16), TC-012908 (BR2_TS13_TC21), TC-012909 (BR2_TS13_TC22), TC-012911 (BR2_TS14_TC2), TC-012912 (BR2_TS14_TC3), TC-012913 (BR2_TS14_TC4), TC-012914 (BR2_TS14_TC5), TC-012923 (BR2_TS14_TC14), TC-012928 (BR2_TS14_TC19), TC-012929 (BR2_TS14_TC20), TC-012931 (BR2_TS15_TC2), TC-012932 (BR2_TS15_TC3), TC-012933 (BR2_TS15_TC4), TC-012934 (BR2_TS15_TC5), TC-012943 (BR2_TS15_TC14), TC-012948 (BR2_TS15_TC19), TC-012949 (BR2_TS15_TC20), TC-012951 (BR2_TS16_TC2), TC-012952 (BR2_TS16_TC3), TC-012953 (BR2_TS16_TC4), TC-012954 (BR2_TS16_TC5), TC-012963 (BR2_TS16_TC14), TC-012968 (BR2_TS16_TC19), TC-012969 (BR2_TS16_TC20), TC-012971 (BR2_TS17_TC2), TC-012972 (BR2_TS17_TC3), TC-012973 (BR2_TS17_TC4), TC-012974 (BR2_TS17_TC5), TC-012983 (BR2_TS17_TC14), TC-012988 (BR2_TS17_TC19), TC-012989 (BR2_TS17_TC20), TC-012991 (BR2_TS18_TC2), TC-012992 (BR2_TS18_TC3), TC-012993 (BR2_TS18_TC4), TC-012994 (BR2_TS18_TC5), TC-013003 (BR2_TS18_TC14), TC-013008 (BR2_TS18_TC19), TC-013009 (BR2_TS18_TC20), TC-013011 (BR2_TS19_TC2), TC-013012 (BR2_TS19_TC3), TC-013013 (BR2_TS19_TC4), TC-013014 (BR2_TS19_TC5), TC-013017 (BR2_TS19_TC8), TC-013022 (BR2_TS19_TC13), TC-013023 (BR2_TS19_TC14), TC-013030 (BR2_TS19_TC21), TC-013031 (BR2_TS19_TC22), TC-013032 (BR2_TS19_TC23), TC-013033 (BR2_TS19_TC24), TC-013034 (BR2_TS19_TC25), TC-013035 (BR2_TS19_TC26), TC-013037 (BR2_TS20_TC2), TC-013038 (BR2_TS20_TC3), TC-013039 (BR2_TS20_TC4), TC-013040 (BR2_TS20_TC5), TC-013043 (BR2_TS20_TC8), TC-013048 (BR2_TS20_TC13), TC-013049 (BR2_TS20_TC14), TC-013052 (BR2_TS21_TC2), TC-013053 (BR2_TS21_TC3), TC-013055 (BR2_TS21_TC5), TC-013059 (BR2_TS21_TC9), TC-013061 (BR2_TS22_TC2), TC-013062 (BR2_TS22_TC3), TC-013064 (BR2_TS22_TC5), TC-013068 (BR2_TS22_TC9), TC-013070 (BR2_TS23_TC2), TC-013071 (BR2_TS23_TC3), TC-013073 (BR2_TS23_TC5), TC-013076 (BR2_TS23_TC8), TC-013079 (BR2_TS24_TC3), TC-013080 (BR2_TS24_TC4), TC-013082 (BR2_TS24_TC6), TC-013085 (BR2_TS24_TC9), TC-013087 (BR2_TS25_TC2), TC-013088 (BR2_TS25_TC3), TC-013090 (BR2_TS25_TC5), TC-013093 (BR2_TS25_TC8), TC-013095 (BR2_TS26_TC2), TC-013096 (BR2_TS26_TC3), TC-013098 (BR2_TS26_TC5), TC-013101 (BR2_TS26_TC8), TC-013103 (BR2_TS27_TC2), TC-013104 (BR2_TS27_TC3), TC-013106 (BR2_TS27_TC5), TC-013109 (BR2_TS27_TC8), TC-013111 (BR2_TS28_TC2), TC-013112 (BR2_TS28_TC3), TC-013114 (BR2_TS28_TC5), TC-013117 (BR2_TS28_TC8), TC-013121 (BR2_TS29_TC5), TC-013125 (BR2_TS30_TC4), TC-013128 (BR2_TS31_TC3), TC-013131 (BR2_TS32_TC3), TC-013134 (BR2_TS33_TC3), TC-013137 (BR2_TS34_TC3), TC-013140 (BR2_TS35_TC3), TC-013143 (BR2_TS36_TC3), TC-013145 (BR2_TS47_TC2), TC-013147 (BR2_TS48_TC2), TC-013149 (BR2_TS49_TC2), TC-013151 (BR2_TS50_TC2), TC-013153 (BR2_TS51_TC2), TC-013155 (BR2_TS52_TC2), TC-013157 (BR2_TS53_TC2), TC-013159 (BR2_TS54_TC2), TC-013161 (BR2_TS55_TC2), TC-013163 (BR2_TS56_TC2), TC-013165 (BR2_TS57_TC2), TC-013167 (BR2_TS58_TC2), TC-013169 (BR2_TS59_TC2), TC-013171 (BR2_TS60_TC2), TC-013173 (BR2_TS147_TC2), TC-013175 (BR2_TS147_TC4), TC-013177 (BR2_TS148_TC2), TC-013179 (BR2_TS148_TC4), TC-013181 (BR2_TS149_TC2), TC-013182 (BR2_TS149_TC3), TC-013184 (BR2_TS150_TC2), TC-013185 (BR2_TS150_TC3), TC-013187 (BR2_TS151_TC2), TC-013188 (BR2_TS151_TC3), TC-013190 (BR2_TS152_TC2), TC-013191 (BR2_TS152_TC3), TC-013193 (BR2_TS153_TC2), TC-013194 (BR2_TS153_TC3), TC-013196 (BR2_TS154_TC2), TC-013198 (BR2_TS155_TC2), TC-013200 (BR2_TS156_TC2), TC-013202 (BR2_TS157_TC2), TC-013204 (BR2_TS158_TC2), TC-013206 (BR2_TS159_TC2), TC-013208 (BR2_TS160_TC2), TC-013218 (BR2_TS168_TC4), TC-013219 (BR2_TS168_TC5), TC-013221 (BR2_TS168_TC7), TC-013224 (BR2_TS169_TC3), TC-013225 (BR2_TS169_TC4), TC-013227 (BR2_TS169_TC6), TC-013230 (BR2_TS170_TC3), TC-013231 (BR2_TS170_TC4), TC-013232 (BR2_TS170_TC5), TC-013235 (BR2_TS171_TC3), TC-013236 (BR2_TS171_TC4), TC-013237 (BR2_TS171_TC5), TC-013240 (BR2_TS172_TC3), TC-013241 (BR2_TS172_TC4), TC-013242 (BR2_TS172_TC5), TC-013253 (BR2_TS173_TC12), TC-013254 (BR2_TS173_TC13), TC-013265 (BR2_TS174_TC12), TC-013266 (BR2_TS174_TC13), TC-013277 (BR2_TS175_TC12), TC-013278 (BR2_TS175_TC13), TC-013287 (BR2_TS176_TC9), TC-013288 (BR2_TS176_TC10), TC-013297 (BR2_TS177_TC9), TC-013298 (BR2_TS177_TC10), TC-013302 (BR2_TS178_TC4), TC-013303 (BR2_TS178_TC5), TC-013308 (BR2_TS179_TC4), TC-013309 (BR2_TS179_TC5), TC-013313 (BR2_TS180_TC3), TC-013314 (BR2_TS180_TC4), TC-013317 (BR2_TS181_TC3), TC-013318 (BR2_TS181_TC4), TC-013321 (BR2_TS182_TC3), TC-013322 (BR2_TS182_TC4), TC-013337 (BR2_TS9_TC1), TC-013338 (BR2_TS11_TC2), TC-013340 (BR2_TS11_TC1), TC-013342 (BR2_TS168_TC1), TC-013343 (BR2_TS175_TC1), TC-013344 (BR2_TS174_TC1), TC-013346 (BR2_TS173_TC1), TC-013347 (BR2_TS1_TC1)

</details>

<a id="p3"></a>

### 3. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 32 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 1](Visa_Credit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-012743** (BR2_TS7_TC12) - BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 249](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L249)) |
| **Test data** | **step 1: [TD-TC-012743.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012743.step1.purchase.json)** · **step 2: [TD-TC-012743.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012743.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-012743.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012743.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-012743.step1.purchase.json`):

```jsonc
// line 14 - actual
"AccountNumber": "4578200140091265",
// expected
"AccountNumber": "4578200140091265",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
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

**Note:** the AI review checked this same validator finding on TC-012742 and rejected it (high confidence): Additional review of easy-read card P2 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-012742.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Visa Credit test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 31 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-012744](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L250) | BR2_TS7_TC13 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-012745](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L251) | BR2_TS7_TC14 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-012753](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L259) | BR2_TS7_TC22 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-012754](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L260) | BR2_TS7_TC23 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-012765](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L270) | BR2_TS7_TC33 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined |
| [TC-012828](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L326) | BR2_TS10_TC2 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-012829](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L327) | BR2_TS10_TC3 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-012830](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L328) | BR2_TS10_TC4 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-012831](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L329) | BR2_TS10_TC5 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-012835](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L333) | BR2_TS10_TC9 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-012836](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L334) | BR2_TS10_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-012840](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L338) | BR2_TS10_TC14 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (card issuer declines) → declined |
| [TC-012971](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L469) | BR2_TS17_TC2 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-012972](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L470) | BR2_TS17_TC3 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-012973](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L471) | BR2_TS17_TC4 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-012974](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L472) | BR2_TS17_TC5 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-012983](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L481) | BR2_TS17_TC14 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-012988](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L486) | BR2_TS17_TC19 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-012989](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L487) | BR2_TS17_TC20 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined |
| [TC-013037](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L535) | BR2_TS20_TC2 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-013038](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L536) | BR2_TS20_TC3 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013039](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L537) | BR2_TS20_TC4 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) |
| [TC-013040](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L538) | BR2_TS20_TC5 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013043](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L541) | BR2_TS20_TC8 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013048](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L546) | BR2_TS20_TC13 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined |
| [TC-013049](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L547) | BR2_TS20_TC14 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only (card issuer declines) → declined |
| [TC-013103](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L601) | BR2_TS27_TC2 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-013104](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L602) | BR2_TS27_TC3 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-013106](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L604) | BR2_TS27_TC5 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-013109](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L607) | BR2_TS27_TC8 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined |
| [TC-013140](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L638) | BR2_TS35_TC3 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Balance Inquiry (card issuer declines) → declined |

</details>

<a id="p4"></a>

### 4. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 1](Visa_Credit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-013343** (BR2_TS175_TC1) - BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined ([test case line 840](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840)) |
| **Test data** | **step 1: [TD-TC-013343.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json)** |
| **Where is the issue** | step 1, [TD-TC-013343.json line 35](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L35) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**The test data lines - actual, then expected** (`TD-TC-013343.json`):

```jsonc
// line 11 - actual
"AccountNumber": "4503747657183513",
// expected
"AccountNumber": "4503747657183513",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).; I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)

Only this test case has this defect.

<a id="p5"></a>

### 5. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 2](Visa_Credit_Defect_Demo_Sheet.md#d2)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-013344** (BR2_TS174_TC1) - BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined ([test case line 841](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841)) |
| **Test data** | **step 1: [TD-TC-013344.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json)** |
| **Where is the issue** | step 1, [TD-TC-013344.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L12) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `1227` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '1227' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-013344.json`):

```jsonc
// line 7 - actual
"SegmentLength": "070",
// expected
"SegmentLength": "070",  // D-13/I-01: recalculate: 053 + length of the track data + length of the real Terminal Identifier
// line 12 - actual
"CardDiscretionaryBlockData": "1227",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2712 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2712 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

Only this test case has this defect.

<a id="p6"></a>

### 6. Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 574 · **Priority:** High · **Defect id:** D-11 / FIELD_2 · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 5](Visa_Credit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-012466** (BR2_TS1_TC3) - BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-012466.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012466.json)** |
| **Where is the issue** | step 1, [TD-TC-012466.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012466.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105 |
| **Actual** | `4870813597449052` |
| **Expected** | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| **What is the issue** | '4870813597449052' has BIN 487081, which is not in the MasterCard range. |

**The test data lines - actual, then expected** (`TD-TC-012466.json`):

```jsonc
// line 14 - actual
"AccountNumber": "4870813597449052",
// expected
"AccountNumber": "4870813597449052",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)
- **ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356)
- **Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=56)

**Note:** the AI review checked this same validator finding on TC-012598 and rejected it (high confidence): Worklist main E4: Opened TD-TC-012598.json line 14 and its sidecar (Account Number declared as an awaited client value). The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Visa Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the MasterCard-range finding is a framework false positive for this network. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 573 test cases with the same defect (ids only - click to open)</summary>

TC-012467 (BR2_TS1_TC4), TC-012468 (BR2_TS1_TC5), TC-012469 (BR2_TS1_TC6), TC-012470 (BR2_TS1_TC7), TC-012471 (BR2_TS1_TC8), TC-012472 (BR2_TS1_TC9), TC-012473 (BR2_TS1_TC10), TC-012474 (BR2_TS1_TC11), TC-012475 (BR2_TS1_TC12), TC-012476 (BR2_TS1_TC13), TC-012477 (BR2_TS1_TC14), TC-012478 (BR2_TS1_TC15), TC-012479 (BR2_TS1_TC16), TC-012480 (BR2_TS1_TC17), TC-012485 (BR2_TS1_TC22), TC-012486 (BR2_TS1_TC23), TC-012487 (BR2_TS1_TC24), TC-012488 (BR2_TS1_TC25), TC-012489 (BR2_TS1_TC26), TC-012490 (BR2_TS1_TC27), TC-012493 (BR2_TS1_TC30), TC-012494 (BR2_TS1_TC31), TC-012495 (BR2_TS1_TC32), TC-012496 (BR2_TS1_TC33), TC-012497 (BR2_TS1_TC34), TC-012498 (BR2_TS1_TC35), TC-012499 (BR2_TS1_TC36), TC-012500 (BR2_TS1_TC37), TC-012501 (BR2_TS1_TC38), TC-012502 (BR2_TS1_TC39), TC-012503 (BR2_TS1_TC40), TC-012504 (BR2_TS1_TC41), TC-012505 (BR2_TS1_TC42), TC-012506 (BR2_TS1_TC43), TC-012508 (BR2_TS1_TC45), TC-012509 (BR2_TS1_TC46), TC-012510 (BR2_TS2_TC2), TC-012511 (BR2_TS2_TC3), TC-012512 (BR2_TS2_TC4), TC-012513 (BR2_TS2_TC5), TC-012514 (BR2_TS2_TC6), TC-012515 (BR2_TS2_TC7), TC-012516 (BR2_TS2_TC8), TC-012517 (BR2_TS2_TC9), TC-012518 (BR2_TS2_TC10), TC-012519 (BR2_TS2_TC11), TC-012520 (BR2_TS2_TC12), TC-012521 (BR2_TS2_TC13), TC-012522 (BR2_TS2_TC14), TC-012523 (BR2_TS2_TC15), TC-012524 (BR2_TS2_TC16), TC-012525 (BR2_TS2_TC17), TC-012530 (BR2_TS2_TC22), TC-012531 (BR2_TS2_TC23), TC-012532 (BR2_TS2_TC24), TC-012533 (BR2_TS2_TC25), TC-012534 (BR2_TS2_TC26), TC-012535 (BR2_TS2_TC27), TC-012536 (BR2_TS2_TC28), TC-012539 (BR2_TS2_TC31), TC-012540 (BR2_TS2_TC32), TC-012541 (BR2_TS2_TC33), TC-012542 (BR2_TS2_TC34), TC-012543 (BR2_TS2_TC35), TC-012544 (BR2_TS2_TC36), TC-012545 (BR2_TS2_TC37), TC-012546 (BR2_TS2_TC38), TC-012547 (BR2_TS2_TC39), TC-012548 (BR2_TS2_TC40), TC-012549 (BR2_TS2_TC41), TC-012550 (BR2_TS2_TC42), TC-012552 (BR2_TS2_TC44), TC-012553 (BR2_TS2_TC45), TC-012554 (BR2_TS3_TC1), TC-012555 (BR2_TS3_TC2), TC-012557 (BR2_TS3_TC3), TC-012558 (BR2_TS3_TC4), TC-012559 (BR2_TS3_TC5), TC-012560 (BR2_TS3_TC6), TC-012562 (BR2_TS3_TC7), TC-012563 (BR2_TS3_TC8), TC-012564 (BR2_TS3_TC9), TC-012565 (BR2_TS3_TC10), TC-012566 (BR2_TS3_TC11), TC-012575 (BR2_TS3_TC16), TC-012576 (BR2_TS3_TC17), TC-012577 (BR2_TS3_TC18), TC-012578 (BR2_TS3_TC19), TC-012579 (BR2_TS3_TC20), TC-012580 (BR2_TS3_TC21), TC-012583 (BR2_TS3_TC24), TC-012584 (BR2_TS3_TC25), TC-012585 (BR2_TS3_TC26), TC-012586 (BR2_TS3_TC27), TC-012587 (BR2_TS3_TC28), TC-012588 (BR2_TS3_TC29), TC-012589 (BR2_TS3_TC30), TC-012590 (BR2_TS3_TC31), TC-012591 (BR2_TS3_TC32), TC-012592 (BR2_TS3_TC33), TC-012594 (BR2_TS3_TC35), TC-012599 (BR2_TS3_TC40), TC-012600 (BR2_TS3_TC41), TC-012601 (BR2_TS3_TC42), TC-012602 (BR2_TS3_TC43), TC-012603 (BR2_TS3_TC44), TC-012604 (BR2_TS3_TC45), TC-012605 (BR2_TS3_TC46), TC-012606 (BR2_TS4_TC1), TC-012608 (BR2_TS4_TC2), TC-012609 (BR2_TS4_TC3), TC-012610 (BR2_TS4_TC4), TC-012611 (BR2_TS4_TC5), TC-012613 (BR2_TS4_TC6), TC-012614 (BR2_TS4_TC7), TC-012615 (BR2_TS4_TC8), TC-012616 (BR2_TS4_TC9), TC-012617 (BR2_TS4_TC10), TC-012626 (BR2_TS4_TC15), TC-012627 (BR2_TS4_TC16), TC-012628 (BR2_TS4_TC17), TC-012629 (BR2_TS4_TC18), TC-012630 (BR2_TS4_TC19), TC-012633 (BR2_TS4_TC22), TC-012634 (BR2_TS4_TC23), TC-012635 (BR2_TS4_TC24), TC-012636 (BR2_TS4_TC25), TC-012637 (BR2_TS4_TC26), TC-012638 (BR2_TS4_TC27), TC-012639 (BR2_TS4_TC28), TC-012640 (BR2_TS4_TC29), TC-012641 (BR2_TS4_TC30), TC-012642 (BR2_TS4_TC31), TC-012644 (BR2_TS4_TC33), TC-012645 (BR2_TS5_TC1), TC-012647 (BR2_TS5_TC2), TC-012648 (BR2_TS5_TC3), TC-012649 (BR2_TS5_TC4), TC-012650 (BR2_TS5_TC5), TC-012652 (BR2_TS5_TC6), TC-012653 (BR2_TS5_TC7), TC-012654 (BR2_TS5_TC8), TC-012655 (BR2_TS5_TC9), TC-012656 (BR2_TS5_TC10), TC-012665 (BR2_TS5_TC15), TC-012667 (BR2_TS5_TC16), TC-012668 (BR2_TS5_TC17), TC-012669 (BR2_TS5_TC18), TC-012670 (BR2_TS5_TC19), TC-012673 (BR2_TS5_TC22), TC-012674 (BR2_TS5_TC23), TC-012675 (BR2_TS5_TC24), TC-012676 (BR2_TS5_TC25), TC-012677 (BR2_TS5_TC26), TC-012678 (BR2_TS5_TC27), TC-012679 (BR2_TS5_TC28), TC-012680 (BR2_TS5_TC29), TC-012681 (BR2_TS5_TC30), TC-012682 (BR2_TS5_TC31), TC-012684 (BR2_TS5_TC33), TC-012685 (BR2_TS5_TC34), TC-012686 (BR2_TS5_TC35), TC-012687 (BR2_TS6_TC1), TC-012689 (BR2_TS6_TC2), TC-012690 (BR2_TS6_TC3), TC-012691 (BR2_TS6_TC4), TC-012692 (BR2_TS6_TC5), TC-012694 (BR2_TS6_TC6), TC-012695 (BR2_TS6_TC7), TC-012696 (BR2_TS6_TC8), TC-012697 (BR2_TS6_TC9), TC-012698 (BR2_TS6_TC10), TC-012707 (BR2_TS6_TC15), TC-012708 (BR2_TS6_TC16), TC-012709 (BR2_TS6_TC17), TC-012710 (BR2_TS6_TC18), TC-012711 (BR2_TS6_TC19), TC-012714 (BR2_TS6_TC22), TC-012715 (BR2_TS6_TC23), TC-012716 (BR2_TS6_TC24), TC-012717 (BR2_TS6_TC25), TC-012718 (BR2_TS6_TC26), TC-012719 (BR2_TS6_TC27), TC-012720 (BR2_TS6_TC28), TC-012721 (BR2_TS6_TC29), TC-012722 (BR2_TS6_TC30), TC-012723 (BR2_TS6_TC31), TC-012725 (BR2_TS6_TC33), TC-012726 (BR2_TS6_TC34), TC-012727 (BR2_TS7_TC1), TC-012729 (BR2_TS7_TC2), TC-012730 (BR2_TS7_TC3), TC-012731 (BR2_TS7_TC4), TC-012732 (BR2_TS7_TC5), TC-012734 (BR2_TS7_TC6), TC-012735 (BR2_TS7_TC7), TC-012736 (BR2_TS7_TC8), TC-012737 (BR2_TS7_TC9), TC-012738 (BR2_TS7_TC10), TC-012746 (BR2_TS7_TC15), TC-012747 (BR2_TS7_TC16), TC-012748 (BR2_TS7_TC17), TC-012749 (BR2_TS7_TC18), TC-012750 (BR2_TS7_TC19), TC-012751 (BR2_TS7_TC20), TC-012752 (BR2_TS7_TC21), TC-012755 (BR2_TS7_TC24), TC-012756 (BR2_TS7_TC25), TC-012757 (BR2_TS7_TC26), TC-012758 (BR2_TS7_TC27), TC-012759 (BR2_TS7_TC28), TC-012760 (BR2_TS7_TC29), TC-012761 (BR2_TS7_TC30), TC-012762 (BR2_TS7_TC31), TC-012763 (BR2_TS7_TC32), TC-012766 (BR2_TS7_TC34), TC-012767 (BR2_TS7_TC35), TC-012768 (BR2_TS7_TC36), TC-012769 (BR2_TS7_TC37), TC-012771 (BR2_TS7_TC38), TC-012772 (BR2_TS7_TC39), TC-012773 (BR2_TS8_TC1), TC-012775 (BR2_TS8_TC2), TC-012776 (BR2_TS8_TC3), TC-012777 (BR2_TS8_TC4), TC-012778 (BR2_TS8_TC5), TC-012780 (BR2_TS8_TC6), TC-012781 (BR2_TS8_TC7), TC-012782 (BR2_TS8_TC8), TC-012783 (BR2_TS8_TC9), TC-012784 (BR2_TS8_TC10), TC-012793 (BR2_TS8_TC15), TC-012794 (BR2_TS8_TC16), TC-012795 (BR2_TS8_TC17), TC-012796 (BR2_TS8_TC18), TC-012797 (BR2_TS8_TC19), TC-012800 (BR2_TS8_TC22), TC-012801 (BR2_TS8_TC23), TC-012802 (BR2_TS8_TC24), TC-012803 (BR2_TS8_TC25), TC-012804 (BR2_TS8_TC26), TC-012805 (BR2_TS8_TC27), TC-012806 (BR2_TS8_TC28), TC-012807 (BR2_TS8_TC29), TC-012808 (BR2_TS8_TC30), TC-012809 (BR2_TS8_TC31), TC-012811 (BR2_TS8_TC33), TC-012812 (BR2_TS9_TC2), TC-012813 (BR2_TS9_TC3), TC-012818 (BR2_TS9_TC8), TC-012819 (BR2_TS9_TC9), TC-012820 (BR2_TS9_TC10), TC-012823 (BR2_TS9_TC13), TC-012824 (BR2_TS9_TC14), TC-012825 (BR2_TS9_TC15), TC-012827 (BR2_TS10_TC1), TC-012832 (BR2_TS10_TC6), TC-012833 (BR2_TS10_TC7), TC-012834 (BR2_TS10_TC8), TC-012837 (BR2_TS10_TC11), TC-012838 (BR2_TS10_TC12), TC-012839 (BR2_TS10_TC13), TC-012841 (BR2_TS10_TC15), TC-012842 (BR2_TS11_TC3), TC-012847 (BR2_TS11_TC8), TC-012848 (BR2_TS11_TC9), TC-012849 (BR2_TS11_TC10), TC-012850 (BR2_TS11_TC11), TC-012851 (BR2_TS11_TC12), TC-012852 (BR2_TS11_TC13), TC-012853 (BR2_TS11_TC14), TC-012854 (BR2_TS11_TC15), TC-012855 (BR2_TS11_TC16), TC-012856 (BR2_TS11_TC17), TC-012858 (BR2_TS11_TC19), TC-012859 (BR2_TS11_TC20), TC-012860 (BR2_TS11_TC21), TC-012861 (BR2_TS11_TC22), TC-012862 (BR2_TS11_TC23), TC-012865 (BR2_TS12_TC1), TC-012870 (BR2_TS12_TC6), TC-012871 (BR2_TS12_TC7), TC-012872 (BR2_TS12_TC8), TC-012873 (BR2_TS12_TC9), TC-012874 (BR2_TS12_TC10), TC-012875 (BR2_TS12_TC11), TC-012876 (BR2_TS12_TC12), TC-012877 (BR2_TS12_TC13), TC-012878 (BR2_TS12_TC14), TC-012879 (BR2_TS12_TC15), TC-012881 (BR2_TS12_TC17), TC-012882 (BR2_TS12_TC18), TC-012883 (BR2_TS12_TC19), TC-012884 (BR2_TS12_TC20), TC-012885 (BR2_TS12_TC21), TC-012888 (BR2_TS13_TC1), TC-012889 (BR2_TS13_TC2), TC-012890 (BR2_TS13_TC3), TC-012895 (BR2_TS13_TC8), TC-012896 (BR2_TS13_TC9), TC-012897 (BR2_TS13_TC10), TC-012898 (BR2_TS13_TC11), TC-012899 (BR2_TS13_TC12), TC-012900 (BR2_TS13_TC13), TC-012901 (BR2_TS13_TC14), TC-012902 (BR2_TS13_TC15), TC-012904 (BR2_TS13_TC17), TC-012905 (BR2_TS13_TC18), TC-012906 (BR2_TS13_TC19), TC-012907 (BR2_TS13_TC20), TC-012910 (BR2_TS14_TC1), TC-012915 (BR2_TS14_TC6), TC-012916 (BR2_TS14_TC7), TC-012917 (BR2_TS14_TC8), TC-012918 (BR2_TS14_TC9), TC-012919 (BR2_TS14_TC10), TC-012920 (BR2_TS14_TC11), TC-012921 (BR2_TS14_TC12), TC-012922 (BR2_TS14_TC13), TC-012924 (BR2_TS14_TC15), TC-012925 (BR2_TS14_TC16), TC-012926 (BR2_TS14_TC17), TC-012927 (BR2_TS14_TC18), TC-012930 (BR2_TS15_TC1), TC-012935 (BR2_TS15_TC6), TC-012936 (BR2_TS15_TC7), TC-012937 (BR2_TS15_TC8), TC-012938 (BR2_TS15_TC9), TC-012939 (BR2_TS15_TC10), TC-012940 (BR2_TS15_TC11), TC-012941 (BR2_TS15_TC12), TC-012942 (BR2_TS15_TC13), TC-012944 (BR2_TS15_TC15), TC-012945 (BR2_TS15_TC16), TC-012946 (BR2_TS15_TC17), TC-012947 (BR2_TS15_TC18), TC-012950 (BR2_TS16_TC1), TC-012955 (BR2_TS16_TC6), TC-012956 (BR2_TS16_TC7), TC-012957 (BR2_TS16_TC8), TC-012958 (BR2_TS16_TC9), TC-012959 (BR2_TS16_TC10), TC-012960 (BR2_TS16_TC11), TC-012961 (BR2_TS16_TC12), TC-012962 (BR2_TS16_TC13), TC-012964 (BR2_TS16_TC15), TC-012965 (BR2_TS16_TC16), TC-012966 (BR2_TS16_TC17), TC-012967 (BR2_TS16_TC18), TC-012970 (BR2_TS17_TC1), TC-012975 (BR2_TS17_TC6), TC-012976 (BR2_TS17_TC7), TC-012977 (BR2_TS17_TC8), TC-012978 (BR2_TS17_TC9), TC-012979 (BR2_TS17_TC10), TC-012980 (BR2_TS17_TC11), TC-012981 (BR2_TS17_TC12), TC-012982 (BR2_TS17_TC13), TC-012984 (BR2_TS17_TC15), TC-012985 (BR2_TS17_TC16), TC-012986 (BR2_TS17_TC17), TC-012987 (BR2_TS17_TC18), TC-012990 (BR2_TS18_TC1), TC-012995 (BR2_TS18_TC6), TC-012996 (BR2_TS18_TC7), TC-012997 (BR2_TS18_TC8), TC-012998 (BR2_TS18_TC9), TC-012999 (BR2_TS18_TC10), TC-013000 (BR2_TS18_TC11), TC-013001 (BR2_TS18_TC12), TC-013002 (BR2_TS18_TC13), TC-013004 (BR2_TS18_TC15), TC-013005 (BR2_TS18_TC16), TC-013006 (BR2_TS18_TC17), TC-013007 (BR2_TS18_TC18), TC-013010 (BR2_TS19_TC1), TC-013015 (BR2_TS19_TC6), TC-013016 (BR2_TS19_TC7), TC-013018 (BR2_TS19_TC9), TC-013019 (BR2_TS19_TC10), TC-013020 (BR2_TS19_TC11), TC-013021 (BR2_TS19_TC12), TC-013024 (BR2_TS19_TC15), TC-013025 (BR2_TS19_TC16), TC-013026 (BR2_TS19_TC17), TC-013027 (BR2_TS19_TC18), TC-013028 (BR2_TS19_TC19), TC-013029 (BR2_TS19_TC20), TC-013036 (BR2_TS20_TC1), TC-013041 (BR2_TS20_TC6), TC-013042 (BR2_TS20_TC7), TC-013044 (BR2_TS20_TC9), TC-013045 (BR2_TS20_TC10), TC-013046 (BR2_TS20_TC11), TC-013047 (BR2_TS20_TC12), TC-013050 (BR2_TS20_TC15), TC-013051 (BR2_TS21_TC1), TC-013054 (BR2_TS21_TC4), TC-013056 (BR2_TS21_TC6), TC-013057 (BR2_TS21_TC7), TC-013058 (BR2_TS21_TC8), TC-013060 (BR2_TS22_TC1), TC-013063 (BR2_TS22_TC4), TC-013065 (BR2_TS22_TC6), TC-013066 (BR2_TS22_TC7), TC-013067 (BR2_TS22_TC8), TC-013069 (BR2_TS23_TC1), TC-013072 (BR2_TS23_TC4), TC-013074 (BR2_TS23_TC6), TC-013075 (BR2_TS23_TC7), TC-013077 (BR2_TS24_TC1), TC-013078 (BR2_TS24_TC2), TC-013081 (BR2_TS24_TC5), TC-013083 (BR2_TS24_TC7), TC-013084 (BR2_TS24_TC8), TC-013086 (BR2_TS25_TC1), TC-013089 (BR2_TS25_TC4), TC-013091 (BR2_TS25_TC6), TC-013092 (BR2_TS25_TC7), TC-013094 (BR2_TS26_TC1), TC-013097 (BR2_TS26_TC4), TC-013099 (BR2_TS26_TC6), TC-013100 (BR2_TS26_TC7), TC-013102 (BR2_TS27_TC1), TC-013105 (BR2_TS27_TC4), TC-013107 (BR2_TS27_TC6), TC-013108 (BR2_TS27_TC7), TC-013110 (BR2_TS28_TC1), TC-013113 (BR2_TS28_TC4), TC-013115 (BR2_TS28_TC6), TC-013116 (BR2_TS28_TC7), TC-013118 (BR2_TS29_TC2), TC-013119 (BR2_TS29_TC3), TC-013120 (BR2_TS29_TC4), TC-013122 (BR2_TS30_TC1), TC-013123 (BR2_TS30_TC2), TC-013124 (BR2_TS30_TC3), TC-013126 (BR2_TS31_TC1), TC-013127 (BR2_TS31_TC2), TC-013129 (BR2_TS32_TC1), TC-013130 (BR2_TS32_TC2), TC-013132 (BR2_TS33_TC1), TC-013133 (BR2_TS33_TC2), TC-013135 (BR2_TS34_TC1), TC-013136 (BR2_TS34_TC2), TC-013138 (BR2_TS35_TC1), TC-013139 (BR2_TS35_TC2), TC-013141 (BR2_TS36_TC1), TC-013142 (BR2_TS36_TC2), TC-013144 (BR2_TS47_TC1), TC-013146 (BR2_TS48_TC1), TC-013148 (BR2_TS49_TC1), TC-013150 (BR2_TS50_TC1), TC-013152 (BR2_TS51_TC1), TC-013154 (BR2_TS52_TC1), TC-013156 (BR2_TS53_TC1), TC-013158 (BR2_TS54_TC1), TC-013160 (BR2_TS55_TC1), TC-013162 (BR2_TS56_TC1), TC-013164 (BR2_TS57_TC1), TC-013166 (BR2_TS58_TC1), TC-013168 (BR2_TS59_TC1), TC-013170 (BR2_TS60_TC1), TC-013172 (BR2_TS147_TC1), TC-013174 (BR2_TS147_TC3), TC-013176 (BR2_TS148_TC1), TC-013178 (BR2_TS148_TC3), TC-013180 (BR2_TS149_TC1), TC-013183 (BR2_TS150_TC1), TC-013186 (BR2_TS151_TC1), TC-013189 (BR2_TS152_TC1), TC-013192 (BR2_TS153_TC1), TC-013195 (BR2_TS154_TC1), TC-013197 (BR2_TS155_TC1), TC-013199 (BR2_TS156_TC1), TC-013201 (BR2_TS157_TC1), TC-013203 (BR2_TS158_TC1), TC-013205 (BR2_TS159_TC1), TC-013207 (BR2_TS160_TC1), TC-013209 (BR2_TS161_TC1), TC-013210 (BR2_TS162_TC1), TC-013211 (BR2_TS163_TC1), TC-013212 (BR2_TS164_TC1), TC-013213 (BR2_TS165_TC1), TC-013214 (BR2_TS166_TC1), TC-013215 (BR2_TS167_TC1), TC-013216 (BR2_TS168_TC2), TC-013217 (BR2_TS168_TC3), TC-013220 (BR2_TS168_TC6), TC-013222 (BR2_TS169_TC1), TC-013223 (BR2_TS169_TC2), TC-013226 (BR2_TS169_TC5), TC-013228 (BR2_TS170_TC1), TC-013229 (BR2_TS170_TC2), TC-013233 (BR2_TS171_TC1), TC-013234 (BR2_TS171_TC2), TC-013238 (BR2_TS172_TC1), TC-013239 (BR2_TS172_TC2), TC-013243 (BR2_TS173_TC2), TC-013244 (BR2_TS173_TC3), TC-013245 (BR2_TS173_TC4), TC-013246 (BR2_TS173_TC5), TC-013247 (BR2_TS173_TC6), TC-013248 (BR2_TS173_TC7), TC-013249 (BR2_TS173_TC8), TC-013250 (BR2_TS173_TC9), TC-013251 (BR2_TS173_TC10), TC-013252 (BR2_TS173_TC11), TC-013255 (BR2_TS174_TC2), TC-013256 (BR2_TS174_TC3), TC-013257 (BR2_TS174_TC4), TC-013258 (BR2_TS174_TC5), TC-013259 (BR2_TS174_TC6), TC-013260 (BR2_TS174_TC7), TC-013261 (BR2_TS174_TC8), TC-013262 (BR2_TS174_TC9), TC-013263 (BR2_TS174_TC10), TC-013264 (BR2_TS174_TC11), TC-013267 (BR2_TS175_TC2), TC-013268 (BR2_TS175_TC3), TC-013269 (BR2_TS175_TC4), TC-013270 (BR2_TS175_TC5), TC-013271 (BR2_TS175_TC6), TC-013272 (BR2_TS175_TC7), TC-013273 (BR2_TS175_TC8), TC-013274 (BR2_TS175_TC9), TC-013275 (BR2_TS175_TC10), TC-013276 (BR2_TS175_TC11), TC-013279 (BR2_TS176_TC1), TC-013280 (BR2_TS176_TC2), TC-013281 (BR2_TS176_TC3), TC-013282 (BR2_TS176_TC4), TC-013283 (BR2_TS176_TC5), TC-013284 (BR2_TS176_TC6), TC-013285 (BR2_TS176_TC7), TC-013286 (BR2_TS176_TC8), TC-013289 (BR2_TS177_TC1), TC-013290 (BR2_TS177_TC2), TC-013291 (BR2_TS177_TC3), TC-013292 (BR2_TS177_TC4), TC-013293 (BR2_TS177_TC5), TC-013294 (BR2_TS177_TC6), TC-013295 (BR2_TS177_TC7), TC-013296 (BR2_TS177_TC8), TC-013299 (BR2_TS178_TC1), TC-013300 (BR2_TS178_TC2), TC-013301 (BR2_TS178_TC3), TC-013304 (BR2_TS178_TC6), TC-013305 (BR2_TS179_TC1), TC-013306 (BR2_TS179_TC2), TC-013307 (BR2_TS179_TC3), TC-013310 (BR2_TS179_TC6), TC-013311 (BR2_TS180_TC1), TC-013312 (BR2_TS180_TC2), TC-013315 (BR2_TS181_TC1), TC-013316 (BR2_TS181_TC2), TC-013319 (BR2_TS182_TC1), TC-013320 (BR2_TS182_TC2), TC-013323 (BR2_TS183_TC1), TC-013324 (BR2_TS184_TC1), TC-013325 (BR2_TS185_TC1), TC-013326 (BR2_TS186_TC1), TC-013327 (BR2_TS187_TC1), TC-013328 (BR2_TS188_TC1), TC-013329 (BR2_TS189_TC1), TC-013330 (BR2_TS190_TC1), TC-013331 (BR2_TS191_TC1), TC-013332 (BR2_TS192_TC1), TC-013333 (BR2_TS193_TC1), TC-013334 (BR2_TS194_TC1), TC-013335 (BR2_TS195_TC1), TC-013336 (BR2_TS196_TC1), TC-013348 (BR2_TS2_TC1)

</details>

<a id="p7"></a>

### 7. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 66 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 5](Visa_Credit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-012729** (BR2_TS7_TC2) - BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved ([test case line 239](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L239)) |
| **Test data** | **step 1: [TD-TC-012729.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012729.json)** |
| **Where is the issue** | step 1, [TD-TC-012729.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012729.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 006` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-012729.json`):

```jsonc
// line 14 - actual
"AccountNumber": "4049118607944712",
// expected
"AccountNumber": "4049118607944712",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
// line 27 - actual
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

**Note:** the AI review checked this same validator finding on TC-012727 and rejected it (high confidence): Additional review of easy-read card P7 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-012727.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Visa Credit test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 65 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-012730](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L240) | BR2_TS7_TC3 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-012731](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L241) | BR2_TS7_TC4 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-012732](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L242) | BR2_TS7_TC5 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-012734](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L243) | BR2_TS7_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-012735](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L244) | BR2_TS7_TC7 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-012736](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L245) | BR2_TS7_TC8 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-012737](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L246) | BR2_TS7_TC9 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-012738](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L247) | BR2_TS7_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Enabler Verification Value → approved |
| [TC-012746](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L252) | BR2_TS7_TC15 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved |
| [TC-012747](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L253) | BR2_TS7_TC16 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = I → approved |
| [TC-012748](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L254) | BR2_TS7_TC17 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = R → approved |
| [TC-012749](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L255) | BR2_TS7_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-012750](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L256) | BR2_TS7_TC19 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-012751](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L257) | BR2_TS7_TC20 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-012752](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L258) | BR2_TS7_TC21 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-012755](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L261) | BR2_TS7_TC24 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-012756](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L262) | BR2_TS7_TC25 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-012757](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L263) | BR2_TS7_TC26 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-012758](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L264) | BR2_TS7_TC27 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-012759](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L265) | BR2_TS7_TC28 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-012760](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L266) | BR2_TS7_TC29 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-012761](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L267) | BR2_TS7_TC30 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (Cardholder Additional Information Result Code returned) → approved |
| [TC-012762](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L268) | BR2_TS7_TC31 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-012763](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L269) | BR2_TS7_TC32 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'When initiating MIT recurring transaction, transaction'] |
| [TC-012766](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L271) | BR2_TS7_TC34 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved |
| [TC-012767](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L272) | BR2_TS7_TC35 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved |
| [TC-012768](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L273) | BR2_TS7_TC36 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture sending initiation = M (Transaction Identifier and Table ID 029 - Reserved for Internal Use returned) → approved |
| [TC-012769](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L274) | BR2_TS7_TC37 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture sending initiation = M (Transaction Identifier returned) → approved |
| [TC-012771](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L275) | BR2_TS7_TC38 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-012772](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L276) | BR2_TS7_TC39 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (no match), result returned → approved |
| [TC-012827](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L325) | BR2_TS10_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase → approved |
| [TC-012832](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L330) | BR2_TS10_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase with incremental = original → approved |
| [TC-012833](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L331) | BR2_TS10_TC7 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved |
| [TC-012834](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L332) | BR2_TS10_TC8 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-012837](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L335) | BR2_TS10_TC11 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-012838](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L336) | BR2_TS10_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals include it) → approved |
| [TC-012839](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L337) | BR2_TS10_TC13 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-012841](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L339) | BR2_TS10_TC15 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved |
| [TC-012970](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L468) | BR2_TS17_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-012975](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L473) | BR2_TS17_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-012976](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L474) | BR2_TS17_TC7 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-012977](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L475) | BR2_TS17_TC8 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-012978](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L476) | BR2_TS17_TC9 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-012979](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L477) | BR2_TS17_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-012980](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L478) | BR2_TS17_TC11 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-012981](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L479) | BR2_TS17_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-012982](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L480) | BR2_TS17_TC13 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-012984](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L482) | BR2_TS17_TC15 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation after 72 hours, at the limit → approved |
| [TC-012985](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L483) | BR2_TS17_TC16 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-012986](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L484) | BR2_TS17_TC17 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-012987](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L485) | BR2_TS17_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013036](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L534) | BR2_TS20_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only → approved |
| [TC-013041](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L539) | BR2_TS20_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation → approved |
| [TC-013042](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L540) | BR2_TS20_TC7 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase → approved |
| [TC-013044](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L542) | BR2_TS20_TC9 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation after 72 hours, at the limit → approved |
| [TC-013045](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L543) | BR2_TS20_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-013046](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L544) | BR2_TS20_TC11 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-013047](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L545) | BR2_TS20_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013050](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L548) | BR2_TS20_TC15 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved |
| [TC-013102](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L600) | BR2_TS27_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-013105](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L603) | BR2_TS27_TC4 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-013107](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L605) | BR2_TS27_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013108](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L606) | BR2_TS27_TC7 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-013138](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L636) | BR2_TS35_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Balance Inquiry → approved |
| [TC-013139](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L637) | BR2_TS35_TC2 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals include it) → approved |

</details>

<a id="p8"></a>

### 8. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 9 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 5](Visa_Credit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-012884** (BR2_TS12_TC20) - BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved ([test case line 382](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L382)) |
| **Test data** | step 1: [TD-TC-012884.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012884.step1.auth-only.json) · **step 2: [TD-TC-012884.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012884.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-012884.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012884.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `AO  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'AO  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-012884.step2.totals.json`):

```jsonc
// line 20 - actual
"CardLabel": "AO  ",
// expected
"CardLabel": "AO  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

**Note:** the AI review checked this same validator finding on TC-012861 and rejected it (high confidence): Additional review of easy-read card P8 (FIELD_105_13, not in the worklist): opened TD-TC-012861.step1.auth-only.json, TD-TC-012861.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 8 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-012907](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L405) | BR2_TS13_TC20 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-012927](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L425) | BR2_TS14_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-012947](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L445) | BR2_TS15_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-012967](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L465) | BR2_TS16_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-012987](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L485) | BR2_TS17_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013007](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L505) | BR2_TS18_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013021](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L519) | BR2_TS19_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-013047](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L545) | BR2_TS20_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p9"></a>

### 9. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 296 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 14](Visa_Credit_Defect_Demo_Sheet.md#d14)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-012488** (BR2_TS1_TC25) - BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] ([test case line 24](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L24)) |
| **Test data** | step 1: [TD-TC-012488.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012488.step1.purchase.json) · step 2: [TD-TC-012488.step2.timeout-reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012488.step2.timeout-reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 24](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L24)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-012487 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-012487.step1.purchase.json, TD-TC-012487.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 295 test cases with the same defect (ids only - click to open)</summary>

TC-012489 (BR2_TS1_TC26), TC-012491 (BR2_TS1_TC28), TC-012493 (BR2_TS1_TC30), TC-012494 (BR2_TS1_TC31), TC-012495 (BR2_TS1_TC32), TC-012496 (BR2_TS1_TC33), TC-012497 (BR2_TS1_TC34), TC-012533 (BR2_TS2_TC25), TC-012534 (BR2_TS2_TC26), TC-012535 (BR2_TS2_TC27), TC-012537 (BR2_TS2_TC29), TC-012539 (BR2_TS2_TC31), TC-012540 (BR2_TS2_TC32), TC-012541 (BR2_TS2_TC33), TC-012542 (BR2_TS2_TC34), TC-012543 (BR2_TS2_TC35), TC-012554 (BR2_TS3_TC1), TC-012577 (BR2_TS3_TC18), TC-012578 (BR2_TS3_TC19), TC-012579 (BR2_TS3_TC20), TC-012581 (BR2_TS3_TC22), TC-012583 (BR2_TS3_TC24), TC-012584 (BR2_TS3_TC25), TC-012585 (BR2_TS3_TC26), TC-012586 (BR2_TS3_TC27), TC-012587 (BR2_TS3_TC28), TC-012598 (BR2_TS3_TC39), TC-012599 (BR2_TS3_TC40), TC-012600 (BR2_TS3_TC41), TC-012601 (BR2_TS3_TC42), TC-012602 (BR2_TS3_TC43), TC-012603 (BR2_TS3_TC44), TC-012604 (BR2_TS3_TC45), TC-012605 (BR2_TS3_TC46), TC-012627 (BR2_TS4_TC16), TC-012628 (BR2_TS4_TC17), TC-012629 (BR2_TS4_TC18), TC-012631 (BR2_TS4_TC20), TC-012633 (BR2_TS4_TC22), TC-012634 (BR2_TS4_TC23), TC-012635 (BR2_TS4_TC24), TC-012636 (BR2_TS4_TC25), TC-012637 (BR2_TS4_TC26), TC-012667 (BR2_TS5_TC16), TC-012668 (BR2_TS5_TC17), TC-012669 (BR2_TS5_TC18), TC-012671 (BR2_TS5_TC20), TC-012673 (BR2_TS5_TC22), TC-012674 (BR2_TS5_TC23), TC-012675 (BR2_TS5_TC24), TC-012676 (BR2_TS5_TC25), TC-012677 (BR2_TS5_TC26), TC-012708 (BR2_TS6_TC16), TC-012709 (BR2_TS6_TC17), TC-012710 (BR2_TS6_TC18), TC-012712 (BR2_TS6_TC20), TC-012714 (BR2_TS6_TC22), TC-012715 (BR2_TS6_TC23), TC-012716 (BR2_TS6_TC24), TC-012717 (BR2_TS6_TC25), TC-012718 (BR2_TS6_TC26), TC-012749 (BR2_TS7_TC18), TC-012750 (BR2_TS7_TC19), TC-012751 (BR2_TS7_TC20), TC-012753 (BR2_TS7_TC22), TC-012755 (BR2_TS7_TC24), TC-012756 (BR2_TS7_TC25), TC-012757 (BR2_TS7_TC26), TC-012758 (BR2_TS7_TC27), TC-012759 (BR2_TS7_TC28), TC-012794 (BR2_TS8_TC16), TC-012795 (BR2_TS8_TC17), TC-012796 (BR2_TS8_TC18), TC-012798 (BR2_TS8_TC20), TC-012800 (BR2_TS8_TC22), TC-012801 (BR2_TS8_TC23), TC-012802 (BR2_TS8_TC24), TC-012803 (BR2_TS8_TC25), TC-012804 (BR2_TS8_TC26), TC-012812 (BR2_TS9_TC2), TC-012819 (BR2_TS9_TC9), TC-012820 (BR2_TS9_TC10), TC-012821 (BR2_TS9_TC11), TC-012822 (BR2_TS9_TC12), TC-012823 (BR2_TS9_TC13), TC-012824 (BR2_TS9_TC14), TC-012833 (BR2_TS10_TC7), TC-012834 (BR2_TS10_TC8), TC-012835 (BR2_TS10_TC9), TC-012836 (BR2_TS10_TC10), TC-012837 (BR2_TS10_TC11), TC-012838 (BR2_TS10_TC12), TC-012847 (BR2_TS11_TC8), TC-012849 (BR2_TS11_TC10), TC-012850 (BR2_TS11_TC11), TC-012853 (BR2_TS11_TC14), TC-012857 (BR2_TS11_TC18), TC-012858 (BR2_TS11_TC19), TC-012859 (BR2_TS11_TC20), TC-012870 (BR2_TS12_TC6), TC-012872 (BR2_TS12_TC8), TC-012873 (BR2_TS12_TC9), TC-012876 (BR2_TS12_TC12), TC-012880 (BR2_TS12_TC16), TC-012881 (BR2_TS12_TC17), TC-012882 (BR2_TS12_TC18), TC-012888 (BR2_TS13_TC1), TC-012895 (BR2_TS13_TC8), TC-012897 (BR2_TS13_TC10), TC-012898 (BR2_TS13_TC11), TC-012901 (BR2_TS13_TC14), TC-012903 (BR2_TS13_TC16), TC-012904 (BR2_TS13_TC17), TC-012905 (BR2_TS13_TC18), TC-012915 (BR2_TS14_TC6), TC-012917 (BR2_TS14_TC8), TC-012918 (BR2_TS14_TC9), TC-012921 (BR2_TS14_TC12), TC-012923 (BR2_TS14_TC14), TC-012924 (BR2_TS14_TC15), TC-012925 (BR2_TS14_TC16), TC-012935 (BR2_TS15_TC6), TC-012937 (BR2_TS15_TC8), TC-012938 (BR2_TS15_TC9), TC-012941 (BR2_TS15_TC12), TC-012943 (BR2_TS15_TC14), TC-012944 (BR2_TS15_TC15), TC-012945 (BR2_TS15_TC16), TC-012955 (BR2_TS16_TC6), TC-012957 (BR2_TS16_TC8), TC-012958 (BR2_TS16_TC9), TC-012961 (BR2_TS16_TC12), TC-012963 (BR2_TS16_TC14), TC-012964 (BR2_TS16_TC15), TC-012965 (BR2_TS16_TC16), TC-012975 (BR2_TS17_TC6), TC-012977 (BR2_TS17_TC8), TC-012978 (BR2_TS17_TC9), TC-012981 (BR2_TS17_TC12), TC-012983 (BR2_TS17_TC14), TC-012984 (BR2_TS17_TC15), TC-012985 (BR2_TS17_TC16), TC-012995 (BR2_TS18_TC6), TC-012997 (BR2_TS18_TC8), TC-012998 (BR2_TS18_TC9), TC-013001 (BR2_TS18_TC12), TC-013003 (BR2_TS18_TC14), TC-013004 (BR2_TS18_TC15), TC-013005 (BR2_TS18_TC16), TC-013015 (BR2_TS19_TC6), TC-013017 (BR2_TS19_TC8), TC-013018 (BR2_TS19_TC9), TC-013019 (BR2_TS19_TC10), TC-013024 (BR2_TS19_TC15), TC-013025 (BR2_TS19_TC16), TC-013026 (BR2_TS19_TC17), TC-013027 (BR2_TS19_TC18), TC-013028 (BR2_TS19_TC19), TC-013029 (BR2_TS19_TC20), TC-013041 (BR2_TS20_TC6), TC-013043 (BR2_TS20_TC8), TC-013044 (BR2_TS20_TC9), TC-013045 (BR2_TS20_TC10), TC-013051 (BR2_TS21_TC1), TC-013052 (BR2_TS21_TC2), TC-013053 (BR2_TS21_TC3), TC-013054 (BR2_TS21_TC4), TC-013055 (BR2_TS21_TC5), TC-013056 (BR2_TS21_TC6), TC-013057 (BR2_TS21_TC7), TC-013058 (BR2_TS21_TC8), TC-013060 (BR2_TS22_TC1), TC-013061 (BR2_TS22_TC2), TC-013062 (BR2_TS22_TC3), TC-013063 (BR2_TS22_TC4), TC-013064 (BR2_TS22_TC5), TC-013065 (BR2_TS22_TC6), TC-013066 (BR2_TS22_TC7), TC-013067 (BR2_TS22_TC8), TC-013069 (BR2_TS23_TC1), TC-013070 (BR2_TS23_TC2), TC-013071 (BR2_TS23_TC3), TC-013072 (BR2_TS23_TC4), TC-013073 (BR2_TS23_TC5), TC-013074 (BR2_TS23_TC6), TC-013075 (BR2_TS23_TC7), TC-013077 (BR2_TS24_TC1), TC-013078 (BR2_TS24_TC2), TC-013079 (BR2_TS24_TC3), TC-013080 (BR2_TS24_TC4), TC-013081 (BR2_TS24_TC5), TC-013082 (BR2_TS24_TC6), TC-013083 (BR2_TS24_TC7), TC-013084 (BR2_TS24_TC8), TC-013086 (BR2_TS25_TC1), TC-013087 (BR2_TS25_TC2), TC-013088 (BR2_TS25_TC3), TC-013089 (BR2_TS25_TC4), TC-013090 (BR2_TS25_TC5), TC-013091 (BR2_TS25_TC6), TC-013092 (BR2_TS25_TC7), TC-013094 (BR2_TS26_TC1), TC-013095 (BR2_TS26_TC2), TC-013096 (BR2_TS26_TC3), TC-013097 (BR2_TS26_TC4), TC-013098 (BR2_TS26_TC5), TC-013099 (BR2_TS26_TC6), TC-013100 (BR2_TS26_TC7), TC-013102 (BR2_TS27_TC1), TC-013103 (BR2_TS27_TC2), TC-013104 (BR2_TS27_TC3), TC-013105 (BR2_TS27_TC4), TC-013106 (BR2_TS27_TC5), TC-013107 (BR2_TS27_TC6), TC-013108 (BR2_TS27_TC7), TC-013110 (BR2_TS28_TC1), TC-013111 (BR2_TS28_TC2), TC-013112 (BR2_TS28_TC3), TC-013113 (BR2_TS28_TC4), TC-013114 (BR2_TS28_TC5), TC-013115 (BR2_TS28_TC6), TC-013116 (BR2_TS28_TC7), TC-013118 (BR2_TS29_TC2), TC-013119 (BR2_TS29_TC3), TC-013120 (BR2_TS29_TC4), TC-013122 (BR2_TS30_TC1), TC-013123 (BR2_TS30_TC2), TC-013124 (BR2_TS30_TC3), TC-013126 (BR2_TS31_TC1), TC-013127 (BR2_TS31_TC2), TC-013129 (BR2_TS32_TC1), TC-013130 (BR2_TS32_TC2), TC-013132 (BR2_TS33_TC1), TC-013133 (BR2_TS33_TC2), TC-013135 (BR2_TS34_TC1), TC-013136 (BR2_TS34_TC2), TC-013138 (BR2_TS35_TC1), TC-013139 (BR2_TS35_TC2), TC-013141 (BR2_TS36_TC1), TC-013142 (BR2_TS36_TC2), TC-013173 (BR2_TS147_TC2), TC-013177 (BR2_TS148_TC2), TC-013181 (BR2_TS149_TC2), TC-013184 (BR2_TS150_TC2), TC-013187 (BR2_TS151_TC2), TC-013190 (BR2_TS152_TC2), TC-013193 (BR2_TS153_TC2), TC-013209 (BR2_TS161_TC1), TC-013210 (BR2_TS162_TC1), TC-013211 (BR2_TS163_TC1), TC-013212 (BR2_TS164_TC1), TC-013213 (BR2_TS165_TC1), TC-013214 (BR2_TS166_TC1), TC-013215 (BR2_TS167_TC1), TC-013217 (BR2_TS168_TC3), TC-013218 (BR2_TS168_TC4), TC-013223 (BR2_TS169_TC2), TC-013224 (BR2_TS169_TC3), TC-013229 (BR2_TS170_TC2), TC-013230 (BR2_TS170_TC3), TC-013234 (BR2_TS171_TC2), TC-013235 (BR2_TS171_TC3), TC-013239 (BR2_TS172_TC2), TC-013240 (BR2_TS172_TC3), TC-013244 (BR2_TS173_TC3), TC-013246 (BR2_TS173_TC5), TC-013249 (BR2_TS173_TC8), TC-013253 (BR2_TS173_TC12), TC-013256 (BR2_TS174_TC3), TC-013258 (BR2_TS174_TC5), TC-013261 (BR2_TS174_TC8), TC-013265 (BR2_TS174_TC12), TC-013267 (BR2_TS175_TC2), TC-013270 (BR2_TS175_TC5), TC-013272 (BR2_TS175_TC7), TC-013275 (BR2_TS175_TC10), TC-013277 (BR2_TS175_TC12), TC-013280 (BR2_TS176_TC2), TC-013282 (BR2_TS176_TC4), TC-013285 (BR2_TS176_TC7), TC-013287 (BR2_TS176_TC9), TC-013290 (BR2_TS177_TC2), TC-013292 (BR2_TS177_TC4), TC-013295 (BR2_TS177_TC7), TC-013297 (BR2_TS177_TC9), TC-013301 (BR2_TS178_TC3), TC-013302 (BR2_TS178_TC4), TC-013307 (BR2_TS179_TC3), TC-013308 (BR2_TS179_TC4), TC-013312 (BR2_TS180_TC2), TC-013313 (BR2_TS180_TC3), TC-013316 (BR2_TS181_TC2), TC-013317 (BR2_TS181_TC3), TC-013320 (BR2_TS182_TC2), TC-013321 (BR2_TS182_TC3)

</details>

<a id="p10"></a>

### 10. The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 50 · **Priority:** Low · **Defect id:** Q-04 / QUOTE_CONTEXT · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 16](Visa_Credit_Defect_Demo_Sheet.md#d16)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-012489** (BR2_TS1_TC26) - BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved ([test case line 25](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L25)) |
| **Test data** | step 1: [TD-TC-012489.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012489.step1.purchase.json) · step 2: [TD-TC-012489.step2.void.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012489.step2.void.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 25](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L25)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." |
| **Expected** | Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card. |
| **What is the issue** | The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85)
- **ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)

<details><summary>The other 49 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-012490](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L26) | BR2_TS1_TC27 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-012494](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L30) | BR2_TS1_TC31 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-012535](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L71) | BR2_TS2_TC27 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-012536](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L72) | BR2_TS2_TC28 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-012540](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L76) | BR2_TS2_TC32 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-012579](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L109) | BR2_TS3_TC20 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-012580](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L110) | BR2_TS3_TC21 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-012584](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L114) | BR2_TS3_TC25 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-012629](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L153) | BR2_TS4_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-012630](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L154) | BR2_TS4_TC19 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-012634](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L158) | BR2_TS4_TC23 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-012669](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L186) | BR2_TS5_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-012670](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L187) | BR2_TS5_TC19 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-012674](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L191) | BR2_TS5_TC23 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-012710](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L221) | BR2_TS6_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-012711](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L222) | BR2_TS6_TC19 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-012715](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L226) | BR2_TS6_TC23 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-012751](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L257) | BR2_TS7_TC20 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-012752](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L258) | BR2_TS7_TC21 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-012756](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L262) | BR2_TS7_TC25 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-012796](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L294) | BR2_TS8_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-012797](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L295) | BR2_TS8_TC19 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-012801](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L299) | BR2_TS8_TC23 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-012853](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L351) | BR2_TS11_TC14 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-012854](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L352) | BR2_TS11_TC15 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-012876](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L374) | BR2_TS12_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-012877](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L375) | BR2_TS12_TC13 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-012901](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L399) | BR2_TS13_TC14 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-012902](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L400) | BR2_TS13_TC15 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-012921](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L419) | BR2_TS14_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-012922](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L420) | BR2_TS14_TC13 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-012941](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L439) | BR2_TS15_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-012942](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L440) | BR2_TS15_TC13 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-012961](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L459) | BR2_TS16_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-012962](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L460) | BR2_TS16_TC13 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-012981](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L479) | BR2_TS17_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-012982](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L480) | BR2_TS17_TC13 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-013001](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L499) | BR2_TS18_TC12 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-013002](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L500) | BR2_TS18_TC13 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-013249](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L747) | BR2_TS173_TC8 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-013250](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L748) | BR2_TS173_TC9 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-013261](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L759) | BR2_TS174_TC8 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-013262](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L760) | BR2_TS174_TC9 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-013275](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L773) | BR2_TS175_TC10 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-013276](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L774) | BR2_TS175_TC11 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-013285](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L783) | BR2_TS176_TC7 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-013286](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L784) | BR2_TS176_TC8 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-013295](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L793) | BR2_TS177_TC7 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-013296](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L794) | BR2_TS177_TC8 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |

</details>

<a id="p11"></a>

### 11. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 43 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 16](Visa_Credit_Defect_Demo_Sheet.md#d16)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-012466** (BR2_TS1_TC3) - BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-012466.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012466.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 42 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-012472](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L8) | BR2_TS1_TC9 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-012473](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L9) | BR2_TS1_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-012477](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L13) | BR2_TS1_TC14 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Enabler Verification Value → approved |
| [TC-012511](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L47) | BR2_TS2_TC3 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-012517](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L53) | BR2_TS2_TC9 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-012518](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L54) | BR2_TS2_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-012522](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L58) | BR2_TS2_TC14 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Enabler Verification Value → approved |
| [TC-012555](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L91) | BR2_TS3_TC2 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-012562](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L96) | BR2_TS3_TC7 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-012566](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L100) | BR2_TS3_TC11 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Enabler Verification Value → approved |
| [TC-012597](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L127) | BR2_TS3_TC38 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture without Sub Table 22 Merchant Supplementary Data (Transaction Link Identifier not returned) → approved |
| [TC-012606](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L136) | BR2_TS4_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-012613](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L141) | BR2_TS4_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-012617](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L145) | BR2_TS4_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Enabler Verification Value → approved |
| [TC-012645](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L169) | BR2_TS5_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-012652](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L174) | BR2_TS5_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-012656](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L178) | BR2_TS5_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Enabler Verification Value → approved |
| [TC-012687](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L204) | BR2_TS6_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-012694](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L209) | BR2_TS6_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-012698](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L213) | BR2_TS6_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Enabler Verification Value → approved |
| [TC-012727](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L238) | BR2_TS7_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-012734](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L243) | BR2_TS7_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-012738](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L247) | BR2_TS7_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Enabler Verification Value → approved |
| [TC-012773](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L277) | BR2_TS8_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-012780](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L282) | BR2_TS8_TC6 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-012784](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L286) | BR2_TS8_TC10 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Enabler Verification Value → approved |
| [TC-013024](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L522) | BR2_TS19_TC15 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides |
| [TC-013025](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L523) | BR2_TS19_TC16 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns N (Neither ZIP nor address match) → issuer_decides |
| [TC-013026](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L524) | BR2_TS19_TC17 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns R (System unavaila ble, retry) → issuer_decides |
| [TC-013027](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L525) | BR2_TS19_TC18 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns U (Verificati on on Data or Token data not sent) → issuer_decides |
| [TC-013028](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L526) | BR2_TS19_TC19 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns Y (Address & 5- or 9- digit ZIP match) → issuer_decides |
| [TC-013029](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L527) | BR2_TS19_TC20 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns Z (Either 5- or 9-digit ZIP match, address does not) → issuer_decides |
| [TC-013300](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L798) | BR2_TS178_TC2 | BUYPASS ATL105 Visa Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-013306](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L804) | BR2_TS179_TC2 | BUYPASS ATL105 Visa Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-013337](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L835) | BR2_TS9_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase Required field Partial Approval Indicator omitted → declined |
| [TC-013338](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L836) | BR2_TS11_TC2 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-013340](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L838) | BR2_TS11_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Required field EMV Chip Data Length sent empty → declined |
| [TC-013342](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L839) | BR2_TS168_TC1 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Product Amount contains a character outside its character type (N) → declined |
| [TC-013343](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840) | BR2_TS175_TC1 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined |
| [TC-013344](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841) | BR2_TS174_TC1 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined |
| [TC-013346](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L842) | BR2_TS173_TC1 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-013348](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L844) | BR2_TS2_TC1 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture CA Public Key File Checksum exactly at its documented maximum length (25 bytes) is accepted → approved |

</details>

<a id="p12"></a>

### 12. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [Visa_Credit_Defect_Demo_Sheet.md - Defect 16](Visa_Credit_Defect_Demo_Sheet.md#d16)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-013347** (BR2_TS1_TC1) - BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 843](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L843)) |
| **Test data** | step 1: [TD-TC-013347.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013347.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 843](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L843)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `visa_credit:main:20261130-165656-52a756` (validated 2026-11-30T16:57, status `finalized`).
- Only defects are listed. Not listed here: 9 points to confirm with BUYPASS / SME (227 test cases), 6 kinds of value awaited from the client or at run time (843 test cases), 6 findings the AI review checked and rejected (8 test cases), 660 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Visa_Credit_Defect_Demo_Sheet.md](Visa_Credit_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key visa_credit:main:20261130-165656-52a756`
