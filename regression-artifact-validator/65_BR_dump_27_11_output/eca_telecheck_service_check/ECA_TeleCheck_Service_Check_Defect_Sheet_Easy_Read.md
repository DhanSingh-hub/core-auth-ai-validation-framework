# ECA/ TeleCheck Service Check run 65BR-27-11 - defects explained simply

This is the easy-read version of [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `eca_telecheck_service_check`, main part, 178 test cases · run key `eca_telecheck_service_check:main:20261130-174118-cdc250` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**11 defects** in 175 test cases of the 178 test cases of this part · priority High 8 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [CardLabel - new defect found by the AI review](#p1) | High | TC-016665 | - | found by the AI review |
| 2 | [The file is not a Financial Transaction Request (Other negative tests that break a second rule besides the one under test)](#p2) | High | TC-016676 | 6 | not reviewed - the same finding was rejected on TC-016671 |
| 3 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p3) | High | TC-016809 | 4 | not reviewed |
| 4 | [Totals Request does not match the transactions of the flow](#p4) | High | TC-016697 | 5 | not reviewed - the same finding was rejected on TC-016665 |
| 5 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p5) | High | TC-016807 | 3 | not reviewed - the same finding was rejected on TC-016678 |
| 6 | [The file is not a Financial Transaction Request (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-016651 | 113 | not reviewed |
| 7 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-016605 | 52 | not reviewed - the same finding was rejected on TC-016604 |
| 8 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-016644 | 7 | not reviewed - the same finding was rejected on TC-016619 |
| 9 | [Expected Response Code not stated for a step, or several codes accepted](#p9) | Medium | TC-016677 | 4 | not reviewed - the same finding was sent to BUYPASS / SME on TC-016675 |
| 10 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-016605 | 30 | not reviewed |
| 11 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p11) | Low | TC-016816 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. CardLabel - new defect found by the AI review

**Result:** ❌ Defect - fix needed - found by the AI review (not by the validator) · **Test cases with this defect:** see below · **Priority:** High · **Defect id:** NEW

| Example | |
|---|---|
| **Test case** | **TC-016665** (BR13_TS3_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 57](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57)) |
| **Test data** | step 1: [TD-TC-016665.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json) · step 2: [TD-TC-016665.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json) |
| **Where is the issue** | Step 2 Segment 105 -> CardLabel |
| **Actual** | 'CK  ' |
| **Expected** | 'ECA ' for the ECA TeleCheck Service Check transactions of this flow |
| **What is the issue** | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-016665.step1.purchase.json, TD-TC-016665.step2.totals.json. The financial steps are ECA TeleCheck Service Check transactions (Prompt Code card type 041), but the totals request (line 20) puts them in the 'CK' category; Section 9.2 lists the 'ECA' category for them. The validator checks the arithmetic of the bucket only, not its label. |
| **AI review** | **NEW_DEFECT** (high) - recorded by copilot |

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.69** [AI review]: "ECA ECA/ TeleCheck® service" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

The other test cases with this defect are named in 'What is the issue'.

<a id="p2"></a>

### 2. The file is not a Financial Transaction Request (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 6 · **Priority:** High · **Defect id:** D-09 / MESSAGE_TYPE · technical details: [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md - Defect 1](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-016676** (BR13_TS3_TC22) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) ([test case line 66](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L66)) |
| **Test data** | **step 1: [TD-TC-016676.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016676.json)** |
| **Where is the issue** | TD-TC-016676.json |
| **Actual** | `ECA/TeleCheck Service Transaction Request` |
| **Expected** | Regenerate the test data file. |
| **What is the issue** | The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164)

**Note:** the AI review checked this same validator finding on TC-016671 and rejected it (high confidence): Worklist main C1: Opened TD-TC-016671.json. The validator accepts only 'Financial Transaction Request' or 'EMV Financial Transaction Request', but this is a test of ECA TeleCheck Service Check and Section 11.3 defines a separate ECA/TeleCheck service transaction request for it, so the message type is right and is not a second violation. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 5 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016678](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68) | BR13_TS3_TC24 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-016681](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L71) | BR13_TS3_TC27 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (not supported for this card) → declined (to confirm) |
| [TC-016807](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L171) | BR13_TS3_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture Check Data Segment omitted where requires it → declined |
| [TC-016808](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) | BR13_TS5_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined |
| [TC-016812](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L176) | BR13_TS7_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture Purchase Card Data Segment omitted where requires it → declined |

</details>

<a id="p3"></a>

### 3. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 4 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md - Defect 1](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-016809** (BR13_TS1_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined ([test case line 173](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173)) |
| **Test data** | **step 1: [TD-TC-016809.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json)** |
| **Where is the issue** | step 1, [TD-TC-016809.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0041` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| **What is the issue** | '0041' has Card Type '041', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-016809.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

<details><summary>The other 3 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016810](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L174) | BR13_TS1_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-016811](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L175) | BR13_TS2_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-016816](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L178) | BR13_TS1_TC3 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p4"></a>

### 4. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md - Defect 2](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d2)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-016697** (BR13_TS4_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 84](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84)) |
| **Test data** | step 1: [TD-TC-016697.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json) · **step 2: [TD-TC-016697.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-016697.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00001500, grand total 00001500` |
| **Expected** | Count 00001, amount 00000000, grand total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $0.00: count +1, amount +$0.00. Card Type Total Amount should be 00000000 ($0.00), the file has 00001500; Grand Total should be 00000000, the file has 00001500. |

**The test data lines - actual, then expected** (`TD-TC-016697.step2.totals.json`):

```jsonc
// line 5 - actual
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00000000, grand total 00000000
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232)
- **CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=292)
- **SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)
- **SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=39)

**Note:** the AI review checked this same validator finding on TC-016665 and rejected it (high confidence): Worklist main C2: Opened all 2 requests and sidecars and recomputed the Section 9.2 effect (step1 type 0 purchase 1500): the file's totals (count 00001, amount 00001500, grand total 00001500) match it. The validator counts the ECA/TeleCheck Service Transaction Request as $0.00, but a Purchase/Capture adds its dollar amount to its category and the grand total. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016718](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L99) | BR13_TS5_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016738](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L114) | BR13_TS6_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016757](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L129) | BR13_TS7_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016778](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L144) | BR13_TS8_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |

</details>

<a id="p5"></a>

### 5. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md - Defect 3](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d3)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-016807** (BR13_TS3_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture Check Data Segment omitted where requires it → declined ([test case line 171](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L171)) |
| **Test data** | step 1: [TD-TC-016807.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016807.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 171](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L171)) → `test_objective` |
| **Actual** | `test_objective` = `Check Data Segment (segment 110) omitted where p.177 requires it`; expected Response Code `1`; `spec_basis[0]` = p.177: "Data Section No. 3 The ECA/ TeleCheck Service Transaction Request contains the following segments in Field Nos. 4-6." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-4 PDF p.177 (printed 11-14) mentions the segment but does not make it required. The test case's own citation for p.177 (spec_basis, ATL105) reads "Data Section No. 3 The ECA/ TeleCheck Service Transaction Request contains the following segments in Field Nos. 4-6." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)

**Note:** the AI review checked this same validator finding on TC-016678 and rejected it (high confidence): Worklist main C3: Opened TD-TC-016678.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of ECA TeleCheck Service Check: the check list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016808](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) | BR13_TS5_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined |
| [TC-016812](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L176) | BR13_TS7_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture Purchase Card Data Segment omitted where requires it → declined |

</details>

<a id="p6"></a>

### 6. The file is not a Financial Transaction Request (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 113 · **Priority:** High · **Defect id:** D-11 / MESSAGE_TYPE · technical details: [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md - Defect 5](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-016651** (BR13_TS3_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved ([test case line 46](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L46)) |
| **Test data** | **step 1: [TD-TC-016651.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016651.json)** |
| **Where is the issue** | TD-TC-016651.json |
| **Actual** | `ECA/TeleCheck Service Transaction Request` |
| **Expected** | Regenerate the test data file. |
| **What is the issue** | The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164)

<details><summary>The other 112 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016653](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L47) | BR13_TS3_TC3 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved |
| [TC-016654](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L48) | BR13_TS3_TC4 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-016655](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L49) | BR13_TS3_TC5 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with User Data Information → approved |
| [TC-016656](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L50) | BR13_TS3_TC6 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-016657](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L51) | BR13_TS3_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved |
| [TC-016659](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L52) | BR13_TS3_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-016660](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L53) | BR13_TS3_TC9 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved |
| [TC-016661](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L54) | BR13_TS3_TC10 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Experience Provider Value → approved |
| [TC-016662](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L55) | BR13_TS3_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-016663](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L56) | BR13_TS3_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-016665](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) | BR13_TS3_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016666](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L58) | BR13_TS3_TC14 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved |
| [TC-016667](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L59) | BR13_TS3_TC15 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-016668](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L60) | BR13_TS3_TC16 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Transaction Attributes Segment returned) → approved |
| [TC-016672](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L62) | BR13_TS3_TC18 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → approved (to confirm) |
| [TC-016673](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L63) | BR13_TS3_TC19 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → approved (to confirm) |
| [TC-016674](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L64) | BR13_TS3_TC20 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → approved (to confirm) |
| [TC-016675](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65) | BR13_TS3_TC21 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved |
| [TC-016677](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L67) | BR13_TS3_TC23 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved |
| [TC-016679](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L69) | BR13_TS3_TC25 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → approved |
| [TC-016680](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L70) | BR13_TS3_TC26 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-016682](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L72) | BR13_TS3_TC28 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |
| [TC-016683](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L73) | BR13_TS4_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-016685](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L74) | BR13_TS4_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved |
| [TC-016686](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L75) | BR13_TS4_TC3 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-016687](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L76) | BR13_TS4_TC4 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with User Data Information → approved |
| [TC-016688](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L77) | BR13_TS4_TC5 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-016689](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L78) | BR13_TS4_TC6 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved |
| [TC-016691](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L79) | BR13_TS4_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-016692](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L80) | BR13_TS4_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved |
| [TC-016693](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L81) | BR13_TS4_TC9 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Experience Provider Value → approved |
| [TC-016694](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L82) | BR13_TS4_TC10 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-016695](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L83) | BR13_TS4_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-016697](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84) | BR13_TS4_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016698](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L85) | BR13_TS4_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved |
| [TC-016699](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L86) | BR13_TS4_TC14 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-016700](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L87) | BR13_TS4_TC15 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Transaction Attributes Segment returned) → approved |
| [TC-016703](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L88) | BR13_TS5_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-016705](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L89) | BR13_TS5_TC3 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved |
| [TC-016706](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L90) | BR13_TS5_TC4 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-016707](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L91) | BR13_TS5_TC5 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with User Data Information → approved |
| [TC-016708](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L92) | BR13_TS5_TC6 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-016709](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L93) | BR13_TS5_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved |
| [TC-016711](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L94) | BR13_TS5_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-016712](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L95) | BR13_TS5_TC9 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved |
| [TC-016713](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L96) | BR13_TS5_TC10 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Experience Provider Value → approved |
| [TC-016714](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L97) | BR13_TS5_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-016716](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L98) | BR13_TS5_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-016718](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L99) | BR13_TS5_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016719](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L100) | BR13_TS5_TC14 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture on a POS terminal with online pin → approved |
| [TC-016720](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L101) | BR13_TS5_TC15 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-016721](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L102) | BR13_TS5_TC16 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (Transaction Attributes Segment returned) → approved |
| [TC-016724](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L103) | BR13_TS6_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-016726](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L104) | BR13_TS6_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved |
| [TC-016727](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L105) | BR13_TS6_TC3 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-016728](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L106) | BR13_TS6_TC4 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with User Data Information → approved |
| [TC-016729](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L107) | BR13_TS6_TC5 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-016730](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L108) | BR13_TS6_TC6 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved |
| [TC-016732](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L109) | BR13_TS6_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-016733](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L110) | BR13_TS6_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved |
| [TC-016734](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L111) | BR13_TS6_TC9 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with Experience Provider Value → approved |
| [TC-016735](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L112) | BR13_TS6_TC10 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-016736](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L113) | BR13_TS6_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-016738](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L114) | BR13_TS6_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016739](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L115) | BR13_TS6_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS terminal with online pin → approved |
| [TC-016740](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L116) | BR13_TS6_TC14 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-016741](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L117) | BR13_TS6_TC15 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture (Transaction Attributes Segment returned) → approved |
| [TC-016744](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L118) | BR13_TS7_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-016746](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L119) | BR13_TS7_TC3 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved |
| [TC-016747](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L120) | BR13_TS7_TC4 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-016748](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L121) | BR13_TS7_TC5 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved |
| [TC-016749](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L122) | BR13_TS7_TC6 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-016750](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L123) | BR13_TS7_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Customer Name → approved |
| [TC-016752](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L124) | BR13_TS7_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-016753](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L125) | BR13_TS7_TC9 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved |
| [TC-016754](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L126) | BR13_TS7_TC10 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Experience Provider Value → approved |
| [TC-016755](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L127) | BR13_TS7_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-016756](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L128) | BR13_TS7_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-016757](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L129) | BR13_TS7_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016758](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L130) | BR13_TS7_TC14 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-016759](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L131) | BR13_TS7_TC15 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-016763](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L132) | BR13_TS7_TC16 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved |
| [TC-016764](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L133) | BR13_TS8_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-016766](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L134) | BR13_TS8_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved |
| [TC-016767](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L135) | BR13_TS8_TC3 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-016768](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L136) | BR13_TS8_TC4 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with User Data Information → approved |
| [TC-016769](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L137) | BR13_TS8_TC5 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-016770](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L138) | BR13_TS8_TC6 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved |
| [TC-016772](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L139) | BR13_TS8_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-016773](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L140) | BR13_TS8_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved |
| [TC-016774](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L141) | BR13_TS8_TC9 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Experience Provider Value → approved |
| [TC-016775](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L142) | BR13_TS8_TC10 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-016776](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L143) | BR13_TS8_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-016778](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L144) | BR13_TS8_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016779](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L145) | BR13_TS8_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture on a POS terminal with online pin → approved |
| [TC-016780](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L146) | BR13_TS8_TC14 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-016781](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L147) | BR13_TS8_TC15 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (Transaction Attributes Segment returned) → approved |
| [TC-016786](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L150) | BR13_TS11_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Hospitality POS Magnetic Stripe Purchase/Capture → approved |
| [TC-016787](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L151) | BR13_TS12_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Hospitality POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-016788](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L152) | BR13_TS13_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Hospitality POS Manual / Keyed Purchase/Capture → approved |
| [TC-016789](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L153) | BR13_TS14_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Hospitality POS Chip Fallback Purchase/Capture → approved |
| [TC-016790](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L154) | BR13_TS15_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Hospitality POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-016795](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L159) | BR13_TS39_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture → approved |
| [TC-016796](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L160) | BR13_TS40_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-016797](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L161) | BR13_TS41_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS Manual / Keyed Purchase/Capture → approved |
| [TC-016798](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L162) | BR13_TS42_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS Chip Fallback Purchase/Capture → approved |
| [TC-016799](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L163) | BR13_TS43_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-016802](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L166) | BR13_TS46_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE MCC 5542 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-016803](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L167) | BR13_TS47_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE MCC 5542 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-016804](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L168) | BR13_TS48_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE MCC 5542 POS Manual / Keyed Purchase/Capture → approved |
| [TC-016805](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L169) | BR13_TS49_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE MCC 5542 POS Chip Fallback Purchase/Capture → approved |
| [TC-016806](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L170) | BR13_TS50_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE MCC 5542 POS Contactless Mobile Commerce Device Purchase/Capture → approved |

</details>

<a id="p7"></a>

### 7. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 52 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md - Defect 5](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-016605** (BR13_TS1_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L2)) |
| **Test data** | **step 1: [TD-TC-016605.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016605.json)** |
| **Where is the issue** | step 1, [TD-TC-016605.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016605.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0041` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| **What is the issue** | '0041' has Card Type '041', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-016605.json`):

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

**Note:** the AI review checked this same validator finding on TC-016604 and rejected it (high confidence): Worklist main C4: Opened TD-TC-016604.json. The validator expects card type 020 (Credit) on every request, but this is a ECA TeleCheck Service Check test and Appendix E-2b lists 041 as a financial Prompt Code card type of the check family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 51 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016606](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L3) | BR13_TS1_TC6 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved |
| [TC-016607](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L4) | BR13_TS1_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-016608](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L5) | BR13_TS1_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with User Data Information → approved |
| [TC-016609](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L6) | BR13_TS1_TC9 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-016610](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L7) | BR13_TS1_TC10 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved |
| [TC-016611](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L8) | BR13_TS1_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved |
| [TC-016612](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L9) | BR13_TS1_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-016613](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L10) | BR13_TS1_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-016614](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L11) | BR13_TS1_TC14 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved |
| [TC-016615](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L12) | BR13_TS1_TC15 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Experience Provider Value → approved |
| [TC-016616](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L13) | BR13_TS1_TC16 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-016617](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L14) | BR13_TS1_TC17 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-016618](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L15) | BR13_TS1_TC18 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved |
| [TC-016619](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16) | BR13_TS1_TC19 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016620](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L17) | BR13_TS1_TC20 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved |
| [TC-016621](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L18) | BR13_TS1_TC21 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved [about 'All EMV Financial Transaction Responses contain Data Section'] |
| [TC-016622](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L19) | BR13_TS1_TC22 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved [about 'All chip data elements in the authorization response'] |
| [TC-016623](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L20) | BR13_TS1_TC23 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved [about 'A maximum of one Issuer Script'] |
| [TC-016624](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L21) | BR13_TS1_TC24 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-016625](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L22) | BR13_TS1_TC25 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture (Transaction Attributes Segment returned) → approved |
| [TC-016627](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L23) | BR13_TS1_TC26 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved |
| [TC-016628](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L24) | BR13_TS2_TC3 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved |
| [TC-016629](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L25) | BR13_TS2_TC4 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-016630](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L26) | BR13_TS2_TC5 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved |
| [TC-016631](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L27) | BR13_TS2_TC6 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Market-Specific Data Indicator Information → approved |
| [TC-016632](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L28) | BR13_TS2_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with User Data Information → approved |
| [TC-016633](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L29) | BR13_TS2_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved |
| [TC-016634](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L30) | BR13_TS2_TC9 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved |
| [TC-016635](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L31) | BR13_TS2_TC10 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved |
| [TC-016636](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L32) | BR13_TS2_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-016637](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L33) | BR13_TS2_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-016638](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L34) | BR13_TS2_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved |
| [TC-016639](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L35) | BR13_TS2_TC14 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Experience Provider Value → approved |
| [TC-016640](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L36) | BR13_TS2_TC15 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Real Time Account Updater Request Data → approved |
| [TC-016641](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L37) | BR13_TS2_TC16 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-016642](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L38) | BR13_TS2_TC17 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved |
| [TC-016643](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L39) | BR13_TS2_TC18 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved |
| [TC-016644](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L40) | BR13_TS2_TC19 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016645](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L41) | BR13_TS2_TC20 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved [about 'All chip data elements in the authorization response'] |
| [TC-016646](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L42) | BR13_TS2_TC21 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved [about 'A maximum of one Issuer Script'] |
| [TC-016647](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L43) | BR13_TS2_TC22 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (Real Time Account Updater Response Segment returned) → approved |
| [TC-016648](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L44) | BR13_TS2_TC23 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (Transaction Attributes Segment returned) → approved |
| [TC-016650](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L45) | BR13_TS2_TC24 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved |
| [TC-016784](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L148) | BR13_TS9_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Hospitality POS EMV Contact Chip Purchase/Capture → approved |
| [TC-016785](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L149) | BR13_TS10_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Hospitality POS EMV Contactless Chip Purchase/Capture → approved |
| [TC-016791](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L155) | BR13_TS37_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture → approved |
| [TC-016792](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L156) | BR13_TS37_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved |
| [TC-016793](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L157) | BR13_TS38_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture → approved |
| [TC-016794](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L158) | BR13_TS38_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved |
| [TC-016800](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L164) | BR13_TS44_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE MCC 5542 POS EMV Contact Chip Purchase/Capture → approved |
| [TC-016801](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L165) | BR13_TS45_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE MCC 5542 POS EMV Contactless Chip Purchase/Capture → approved |

</details>

<a id="p8"></a>

### 8. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md - Defect 5](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-016644** (BR13_TS2_TC19) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 40](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L40)) |
| **Test data** | step 1: [TD-TC-016644.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016644.step1.purchase.json) · **step 2: [TD-TC-016644.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016644.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-016644.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016644.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `CK  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'CK  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-016644.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-016619 and rejected it (high confidence): Additional review of easy-read card P7 (FIELD_105_13, not in the worklist): opened TD-TC-016619.step1.purchase.json, TD-TC-016619.step2.totals.json. The totals request (line 20) uses the 'CK' category and check transactions, which Section 9.2 groups under 'CK'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 6 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016665](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) | BR13_TS3_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016697](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84) | BR13_TS4_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016718](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L99) | BR13_TS5_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016738](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L114) | BR13_TS6_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016757](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L129) | BR13_TS7_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-016778](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L144) | BR13_TS8_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |

</details>

<a id="p9"></a>

### 9. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 4 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md - Defect 10](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d10)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-016677** (BR13_TS3_TC23) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved ([test case line 67](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L67)) |
| **Test data** | step 1: [TD-TC-016677.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016677.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 67](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L67)) → `expected_response.response_code (step 1)` |
| **Actual** | `expected_response.response_code (step 1)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-016675 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-016675.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 3 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016679](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L69) | BR13_TS3_TC25 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → approved |
| [TC-016680](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L70) | BR13_TS3_TC26 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved |
| [TC-016682](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L72) | BR13_TS3_TC28 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved |

</details>

<a id="p10"></a>

### 10. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 30 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md - Defect 11](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d11)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-016605** (BR13_TS1_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-016605.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016605.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 29 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016612](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L9) | BR13_TS1_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-016613](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L10) | BR13_TS1_TC13 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-016617](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L14) | BR13_TS1_TC17 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved |
| [TC-016629](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L25) | BR13_TS2_TC4 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-016636](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L32) | BR13_TS2_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-016637](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L33) | BR13_TS2_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-016641](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L37) | BR13_TS2_TC16 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved |
| [TC-016651](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L46) | BR13_TS3_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved |
| [TC-016659](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L52) | BR13_TS3_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-016663](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L56) | BR13_TS3_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-016683](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L73) | BR13_TS4_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-016691](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L79) | BR13_TS4_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-016695](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L83) | BR13_TS4_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-016703](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L88) | BR13_TS5_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-016711](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L94) | BR13_TS5_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-016716](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L98) | BR13_TS5_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-016724](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L103) | BR13_TS6_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-016732](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L109) | BR13_TS6_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-016736](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L113) | BR13_TS6_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-016744](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L118) | BR13_TS7_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved |
| [TC-016752](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L124) | BR13_TS7_TC8 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-016756](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L128) | BR13_TS7_TC12 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved |
| [TC-016764](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L133) | BR13_TS8_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-016772](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L139) | BR13_TS8_TC7 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-016776](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L143) | BR13_TS8_TC11 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-016808](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) | BR13_TS5_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined |
| [TC-016809](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) | BR13_TS1_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length omitted → declined |
| [TC-016810](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L174) | BR13_TS1_TC2 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field EMV Chip Data Length sent empty → declined |
| [TC-016811](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L175) | BR13_TS2_TC1 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Chip Data Length one byte over its documented maximum length (3) → declined |

</details>

<a id="p11"></a>

### 11. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md - Defect 11](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md#d11)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-016816** (BR13_TS1_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 178](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L178)) |
| **Test data** | step 1: [TD-TC-016816.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016816.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 178](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L178)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.96 (printed 10-17) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `eca_telecheck_service_check:main:20261130-174118-cdc250` (validated 2026-11-30T17:41, status `finalized`).
- Only defects are listed. Not listed here: 1 point to confirm with BUYPASS / SME (1 test case), 6 kinds of value awaited from the client or at run time (177 test cases), 6 findings the AI review checked and rejected (6 test cases), 18 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md](ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key eca_telecheck_service_check:main:20261130-174118-cdc250`
