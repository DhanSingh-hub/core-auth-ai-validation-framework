# MasterCard Credit run 27-11 - defects explained simply

This is the easy-read version of [MasterCard_Credit_Defect_Demo_Sheet.md](MasterCard_Credit_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `mastercard_Credit_27_11_24`, main part, 839 test cases · run key `mastercard_Credit_27_11_24:main:20261127-170637-783596` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

## How to check a defect yourself

1. Open the example's **test data** file at the line given (the link opens it) and find the field named in **Where is the issue**. Its value is the **Actual**; the **Expected** says what it should be.
2. Open the ATL105 specification [BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf) at the **PDF page** given - the page number your PDF viewer shows; the page number printed in the footer is in brackets - and read the quoted sentence or the field definition. Every quoted sentence was found word for word on that page by the tool.
3. Open the [compendium](../ATL105_Reference_Compendium.pdf) at the page given and read the rule.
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

**12 defects** in 376 test cases of the 839 test cases of this part · priority High 7 · Medium 1 · Low 4

Other parts of this run set:

- [data element validation part](Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md): 32 defects in 701 test cases
- [terminal and host operations part](Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet_Easy_Read.md): 5 defects in 40 test cases

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p1) | High | TC-009723 | 1 | not reviewed |
| 2 | [Table 005 length is wrong (Other negative tests that break a second rule besides the one under test)](#p2) | High | TC-009729 | 1 | not reviewed |
| 3 | [The terminal is described two different ways in the same message (Other negative tests that break a second rule besides the one under test)](#p3) | High | TC-009730 | 1 | not reviewed |
| 4 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p4) | High | TC-009723 | 4 | not reviewed |
| 5 | [Totals Request does not match the transactions of the flow](#p5) | High | TC-009226 | 28 | not reviewed |
| 6 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p6) | High | TC-009227 | 10 | not reviewed |
| 7 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p7) | High | TC-009135 | 1 | not reviewed |
| 8 | [Expected Response Code not stated for a step, or several codes accepted](#p8) | Medium | TC-008874 | 299 | not reviewed |
| 9 | [The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p9) | Low | TC-008876 | 50 | not reviewed |
| 10 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-008854 | 44 | not reviewed |
| 11 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p11) | Low | TC-009727 | 1 | not reviewed |
| 12 | [Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p12) | Low | TC-009729 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 1](MasterCard_Credit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009723** (BR1_TS175_TC1) - SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined ([test case line 831](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L831)) |
| **Test data** | **step 1: [TD-TC-009723.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009723.json)** |
| **Where is the issue** | step 1, [TD-TC-009723.json line 35](../mastercard_Credit_27_11_24/test_data/TD-TC-009723.json#L35) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=228)

Only this test case has this defect.

<a id="p2"></a>

### 2. Table 005 length is wrong (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / VARINFO_LENGTH · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 1](MasterCard_Credit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009729** (BR1_TS1_TC1) - EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined ([test case line 836](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L836)) |
| **Test data** | **step 1: [TD-TC-009729.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009729.json)** |
| **Where is the issue** | step 1, [TD-TC-009729.json line 27](../mastercard_Credit_27_11_24/test_data/TD-TC-009729.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | (empty) |
| **Expected** | 983 |
| **What is the issue** | '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA' is 983 characters long. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.243** (printed 12-29), Section 12.10 Variable Information Data Segment: "Identifies the length of Variable Information (Element No. 113)." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=228)

Only this test case has this defect.

<a id="p3"></a>

### 3. The terminal is described two different ways in the same message (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TERMINAL_CAPABILITY_CONFLICT · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 1](MasterCard_Credit_Defect_Demo_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009730** (BR1_TS11_TC3) - EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined ([test case line 837](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L837)) |
| **Test data** | **step 1: [TD-TC-009730.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009730.json)** |
| **Where is the issue** | step 1, [TD-TC-009730.json line 27](../mastercard_Credit_27_11_24/test_data/TD-TC-009730.json#L27) → Variable Information Data Segment (Segment 111) → `Table 005 and Table 031` |
| **Actual** | `Table 005 = 328, Table 031 = 12` |
| **Expected** | Keep Table 005 = 328 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases. |
| **What is the issue** | Table 005 '328' says: 32 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.562** (printed Appendix I-20), Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031): "12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562)
- **ATL105 2026-3, PDF p.562** (printed Appendix I-20), Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031): "07 = Contactless magnetic stripe read capability (no contact or contactless chip capability)" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562)
- **ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "If a Contactless MSR is attached to the POS device and it has no chip capability, then all transactions will use Terminal PIN Entry Capability Mode code 8" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)
- **ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "8 Contactless Magnetic Stripe Read Capability" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)
- **ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "For EMV Contact and Contactless the valid PIN Entry Capability Mode code is 1 and not 8." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.562** (printed Appendix I-20): definition of Table 031 POS Terminal Capability Code (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=228)
- **Compendium p.232**: Table 031 POS Terminal Capability Code, the table in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=232)

Only this test case has this defect.

<a id="p4"></a>

### 4. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 4 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 2](MasterCard_Credit_Defect_Demo_Sheet.md#d2)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-009723** (BR1_TS175_TC1) - SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined ([test case line 831](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L831)) |
| **Test data** | **step 1: [TD-TC-009723.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009723.json)** |
| **Where is the issue** | step 1, [TD-TC-009723.json line 12](../mastercard_Credit_27_11_24/test_data/TD-TC-009723.json#L12) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `1030` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '1030' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-009723.json`):

```jsonc
// line 7 - actual
"SegmentLength": "070",
// expected
"SegmentLength": "070",  // D-13/I-01: recalculate: 053 + length of the track data + length of the real Terminal Identifier
// line 12 - actual
"CardDiscretionaryBlockData": "1030",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 3010 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3010 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=59)

<details><summary>The other 3 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009724](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L832) | BR1_TS174_TC1 | SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined |
| [TC-009730](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L837) | BR1_TS11_TC3 | EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined |
| [TC-009731](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L838) | BR1_TS21_TC1 | EMV Contact Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined |

</details>

<a id="p5"></a>

### 5. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 28 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 3](MasterCard_Credit_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-009226** (BR1_TS11_TC23) - EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 335](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L335)) |
| **Test data** | step 1: [TD-TC-009226.step1.auth-only.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009226.step1.auth-only.json) · step 2: [TD-TC-009226.step2.completion.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009226.step2.completion.json) · **step 3: [TD-TC-009226.step3.totals.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009226.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-009226.step3.totals.json line 5](../mastercard_Credit_27_11_24/test_data/TD-TC-009226.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |

**The test data lines - actual, then expected** (`TD-TC-009226.step3.totals.json`):

```jsonc
// line 5 - actual
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232)
- **CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](../ATL105_Reference_Compendium.pdf#page=292)
- **CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](../ATL105_Reference_Compendium.pdf#page=292)
- **SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](../ATL105_Reference_Compendium.pdf#page=39)
- **SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](../ATL105_Reference_Compendium.pdf#page=39)

<details><summary>The other 27 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009227](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L336) | BR1_TS11_TC24 | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009250](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L359) | BR1_TS12_TC20 | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-009251](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L360) | BR1_TS12_TC21 | EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009276](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L385) | BR1_TS13_TC22 | Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-009277](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L386) | BR1_TS13_TC23 | Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009297](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L406) | BR1_TS14_TC18 | Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-009298](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L407) | BR1_TS14_TC19 | Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009318](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L427) | BR1_TS15_TC18 | Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-009319](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L428) | BR1_TS15_TC19 | Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009339](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L448) | BR1_TS16_TC18 | Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-009340](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L449) | BR1_TS16_TC19 | Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009360](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L469) | BR1_TS17_TC18 | Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-009361](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L470) | BR1_TS17_TC19 | Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009381](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L490) | BR1_TS18_TC18 | Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-009382](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L491) | BR1_TS18_TC19 | Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009395](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L504) | BR1_TS19_TC11 | Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-009396](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L505) | BR1_TS19_TC12 | Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009424](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L533) | BR1_TS20_TC11 | Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-009425](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L534) | BR1_TS20_TC12 | Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009433](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L542) | BR1_TS21_TC7 | EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-009442](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L551) | BR1_TS22_TC6 | EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-009451](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L560) | BR1_TS23_TC6 | Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-009461](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L570) | BR1_TS24_TC8 | Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-009469](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L578) | BR1_TS25_TC6 | Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-009477](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L586) | BR1_TS26_TC6 | Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-009485](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L594) | BR1_TS27_TC6 | Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-009493](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L602) | BR1_TS28_TC6 | Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p6"></a>

### 6. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 10 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 5](MasterCard_Credit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-009227** (BR1_TS11_TC24) - EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved ([test case line 336](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L336)) |
| **Test data** | step 1: [TD-TC-009227.step1.auth-only.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009227.step1.auth-only.json) · **step 2: [TD-TC-009227.step2.totals.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009227.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-009227.step2.totals.json line 20](../mastercard_Credit_27_11_24/test_data/TD-TC-009227.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `AO  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'AO  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-009227.step2.totals.json`):

```jsonc
// line 20 - actual
"CardLabel": "AO  ",
// expected
"CardLabel": "AO  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=60)

<details><summary>The other 9 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009251](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L360) | BR1_TS12_TC21 | EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009277](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L386) | BR1_TS13_TC23 | Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009298](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L407) | BR1_TS14_TC19 | Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009319](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L428) | BR1_TS15_TC19 | Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009340](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L449) | BR1_TS16_TC19 | Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009361](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L470) | BR1_TS17_TC19 | Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009382](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L491) | BR1_TS18_TC19 | Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009396](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L505) | BR1_TS19_TC12 | Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-009425](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L534) | BR1_TS20_TC12 | Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p7"></a>

### 7. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 5](MasterCard_Credit_Defect_Demo_Sheet.md#d5)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-009135** (BR1_TS7_TC32) - Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved ([test case line 250](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L250)) |
| **Test data** | **step 1: [TD-TC-009135.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009135.json)** |
| **Where is the issue** | step 1, [TD-TC-009135.json line 27](../mastercard_Credit_27_11_24/test_data/TD-TC-009135.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 056` |
| **Expected** | Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). |

**The test data lines - actual, then expected** (`TD-TC-009135.json`):

```jsonc
// line 27 - actual
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-11: Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568)
- **ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583)
- **ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)

Only this test case has this defect.

<a id="p8"></a>

### 8. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 299 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 14](MasterCard_Credit_Defect_Demo_Sheet.md#d14)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-008874** (BR1_TS1_TC25) - EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved ([test case line 22](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L22)) |
| **Test data** | step 1: [TD-TC-008874.step1.purchase.json](../mastercard_Credit_27_11_24/test_data/TD-TC-008874.step1.purchase.json) · step 2: [TD-TC-008874.step2.reversal.json](../mastercard_Credit_27_11_24/test_data/TD-TC-008874.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 22](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L22)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

<details><summary>The other 298 test cases with the same defect (ids only - click to open)</summary>

TC-008875 (BR1_TS1_TC26), TC-008876 (BR1_TS1_TC27), TC-008878 (BR1_TS1_TC29), TC-008880 (BR1_TS1_TC31), TC-008881 (BR1_TS1_TC32), TC-008882 (BR1_TS1_TC33), TC-008883 (BR1_TS1_TC34), TC-008884 (BR1_TS1_TC35), TC-008918 (BR1_TS2_TC24), TC-008919 (BR1_TS2_TC25), TC-008920 (BR1_TS2_TC26), TC-008922 (BR1_TS2_TC28), TC-008924 (BR1_TS2_TC30), TC-008925 (BR1_TS2_TC31), TC-008926 (BR1_TS2_TC32), TC-008927 (BR1_TS2_TC33), TC-008928 (BR1_TS2_TC34), TC-008938 (BR1_TS3_TC1), TC-008939 (BR1_TS3_TC2), TC-008961 (BR1_TS3_TC18), TC-008962 (BR1_TS3_TC19), TC-008963 (BR1_TS3_TC20), TC-008965 (BR1_TS3_TC22), TC-008967 (BR1_TS3_TC24), TC-008968 (BR1_TS3_TC25), TC-008969 (BR1_TS3_TC26), TC-008970 (BR1_TS3_TC27), TC-008971 (BR1_TS3_TC28), TC-008979 (BR1_TS3_TC36), TC-009001 (BR1_TS4_TC16), TC-009002 (BR1_TS4_TC17), TC-009003 (BR1_TS4_TC18), TC-009005 (BR1_TS4_TC20), TC-009007 (BR1_TS4_TC22), TC-009008 (BR1_TS4_TC23), TC-009009 (BR1_TS4_TC24), TC-009010 (BR1_TS4_TC25), TC-009011 (BR1_TS4_TC26), TC-009040 (BR1_TS5_TC15), TC-009041 (BR1_TS5_TC16), TC-009042 (BR1_TS5_TC17), TC-009044 (BR1_TS5_TC19), TC-009046 (BR1_TS5_TC21), TC-009047 (BR1_TS5_TC22), TC-009048 (BR1_TS5_TC23), TC-009049 (BR1_TS5_TC24), TC-009050 (BR1_TS5_TC25), TC-009079 (BR1_TS6_TC15), TC-009080 (BR1_TS6_TC16), TC-009081 (BR1_TS6_TC17), TC-009083 (BR1_TS6_TC19), TC-009085 (BR1_TS6_TC21), TC-009086 (BR1_TS6_TC22), TC-009087 (BR1_TS6_TC23), TC-009088 (BR1_TS6_TC24), TC-009089 (BR1_TS6_TC25), TC-009098 (BR1_TS7_TC1), TC-009119 (BR1_TS7_TC17), TC-009120 (BR1_TS7_TC18), TC-009121 (BR1_TS7_TC19), TC-009123 (BR1_TS7_TC21), TC-009125 (BR1_TS7_TC23), TC-009126 (BR1_TS7_TC24), TC-009127 (BR1_TS7_TC25), TC-009128 (BR1_TS7_TC26), TC-009129 (BR1_TS7_TC27), TC-009159 (BR1_TS8_TC15), TC-009160 (BR1_TS8_TC16), TC-009161 (BR1_TS8_TC17), TC-009163 (BR1_TS8_TC19), TC-009165 (BR1_TS8_TC21), TC-009166 (BR1_TS8_TC22), TC-009167 (BR1_TS8_TC23), TC-009168 (BR1_TS8_TC24), TC-009169 (BR1_TS8_TC25), TC-009177 (BR1_TS9_TC2), TC-009178 (BR1_TS9_TC3), TC-009185 (BR1_TS9_TC10), TC-009186 (BR1_TS9_TC11), TC-009187 (BR1_TS9_TC12), TC-009188 (BR1_TS9_TC13), TC-009189 (BR1_TS9_TC14), TC-009190 (BR1_TS9_TC15), TC-009199 (BR1_TS10_TC7), TC-009200 (BR1_TS10_TC8), TC-009201 (BR1_TS10_TC9), TC-009202 (BR1_TS10_TC10), TC-009203 (BR1_TS10_TC11), TC-009204 (BR1_TS10_TC12), TC-009213 (BR1_TS11_TC10), TC-009215 (BR1_TS11_TC12), TC-009216 (BR1_TS11_TC13), TC-009219 (BR1_TS11_TC16), TC-009223 (BR1_TS11_TC20), TC-009224 (BR1_TS11_TC21), TC-009225 (BR1_TS11_TC22), TC-009237 (BR1_TS12_TC7), TC-009239 (BR1_TS12_TC9), TC-009240 (BR1_TS12_TC10), TC-009243 (BR1_TS12_TC13), TC-009247 (BR1_TS12_TC17), TC-009248 (BR1_TS12_TC18), TC-009249 (BR1_TS12_TC19), TC-009255 (BR1_TS13_TC1), TC-009257 (BR1_TS13_TC3), TC-009265 (BR1_TS13_TC11), TC-009267 (BR1_TS13_TC13), TC-009268 (BR1_TS13_TC14), TC-009271 (BR1_TS13_TC17), TC-009273 (BR1_TS13_TC19), TC-009274 (BR1_TS13_TC20), TC-009275 (BR1_TS13_TC21), TC-009286 (BR1_TS14_TC7), TC-009288 (BR1_TS14_TC9), TC-009289 (BR1_TS14_TC10), TC-009292 (BR1_TS14_TC13), TC-009294 (BR1_TS14_TC15), TC-009295 (BR1_TS14_TC16), TC-009296 (BR1_TS14_TC17), TC-009307 (BR1_TS15_TC7), TC-009309 (BR1_TS15_TC9), TC-009310 (BR1_TS15_TC10), TC-009313 (BR1_TS15_TC13), TC-009315 (BR1_TS15_TC15), TC-009316 (BR1_TS15_TC16), TC-009317 (BR1_TS15_TC17), TC-009328 (BR1_TS16_TC7), TC-009330 (BR1_TS16_TC9), TC-009331 (BR1_TS16_TC10), TC-009334 (BR1_TS16_TC13), TC-009336 (BR1_TS16_TC15), TC-009337 (BR1_TS16_TC16), TC-009338 (BR1_TS16_TC17), TC-009349 (BR1_TS17_TC7), TC-009351 (BR1_TS17_TC9), TC-009352 (BR1_TS17_TC10), TC-009355 (BR1_TS17_TC13), TC-009357 (BR1_TS17_TC15), TC-009358 (BR1_TS17_TC16), TC-009359 (BR1_TS17_TC17), TC-009370 (BR1_TS18_TC7), TC-009372 (BR1_TS18_TC9), TC-009373 (BR1_TS18_TC10), TC-009376 (BR1_TS18_TC13), TC-009378 (BR1_TS18_TC15), TC-009379 (BR1_TS18_TC16), TC-009380 (BR1_TS18_TC17), TC-009390 (BR1_TS19_TC6), TC-009392 (BR1_TS19_TC8), TC-009393 (BR1_TS19_TC9), TC-009394 (BR1_TS19_TC10), TC-009399 (BR1_TS19_TC15), TC-009400 (BR1_TS19_TC16), TC-009401 (BR1_TS19_TC17), TC-009402 (BR1_TS19_TC18), TC-009403 (BR1_TS19_TC19), TC-009404 (BR1_TS19_TC20), TC-009405 (BR1_TS19_TC21), TC-009406 (BR1_TS19_TC22), TC-009407 (BR1_TS19_TC23), TC-009419 (BR1_TS20_TC6), TC-009421 (BR1_TS20_TC8), TC-009422 (BR1_TS20_TC9), TC-009423 (BR1_TS20_TC10), TC-009428 (BR1_TS21_TC2), TC-009429 (BR1_TS21_TC3), TC-009430 (BR1_TS21_TC4), TC-009431 (BR1_TS21_TC5), TC-009432 (BR1_TS21_TC6), TC-009433 (BR1_TS21_TC7), TC-009434 (BR1_TS21_TC8), TC-009435 (BR1_TS21_TC9), TC-009437 (BR1_TS22_TC1), TC-009438 (BR1_TS22_TC2), TC-009439 (BR1_TS22_TC3), TC-009440 (BR1_TS22_TC4), TC-009441 (BR1_TS22_TC5), TC-009442 (BR1_TS22_TC6), TC-009443 (BR1_TS22_TC7), TC-009444 (BR1_TS22_TC8), TC-009446 (BR1_TS23_TC1), TC-009447 (BR1_TS23_TC2), TC-009448 (BR1_TS23_TC3), TC-009449 (BR1_TS23_TC4), TC-009450 (BR1_TS23_TC5), TC-009451 (BR1_TS23_TC6), TC-009452 (BR1_TS23_TC7), TC-009454 (BR1_TS24_TC1), TC-009455 (BR1_TS24_TC2), TC-009456 (BR1_TS24_TC3), TC-009457 (BR1_TS24_TC4), TC-009458 (BR1_TS24_TC5), TC-009459 (BR1_TS24_TC6), TC-009460 (BR1_TS24_TC7), TC-009461 (BR1_TS24_TC8), TC-009462 (BR1_TS24_TC9), TC-009464 (BR1_TS25_TC1), TC-009465 (BR1_TS25_TC2), TC-009466 (BR1_TS25_TC3), TC-009467 (BR1_TS25_TC4), TC-009468 (BR1_TS25_TC5), TC-009469 (BR1_TS25_TC6), TC-009470 (BR1_TS25_TC7), TC-009472 (BR1_TS26_TC1), TC-009473 (BR1_TS26_TC2), TC-009474 (BR1_TS26_TC3), TC-009475 (BR1_TS26_TC4), TC-009476 (BR1_TS26_TC5), TC-009477 (BR1_TS26_TC6), TC-009478 (BR1_TS26_TC7), TC-009480 (BR1_TS27_TC1), TC-009481 (BR1_TS27_TC2), TC-009482 (BR1_TS27_TC3), TC-009483 (BR1_TS27_TC4), TC-009484 (BR1_TS27_TC5), TC-009485 (BR1_TS27_TC6), TC-009486 (BR1_TS27_TC7), TC-009488 (BR1_TS28_TC1), TC-009489 (BR1_TS28_TC2), TC-009490 (BR1_TS28_TC3), TC-009491 (BR1_TS28_TC4), TC-009492 (BR1_TS28_TC5), TC-009493 (BR1_TS28_TC6), TC-009494 (BR1_TS28_TC7), TC-009496 (BR1_TS29_TC2), TC-009497 (BR1_TS29_TC3), TC-009498 (BR1_TS29_TC4), TC-009500 (BR1_TS30_TC1), TC-009501 (BR1_TS30_TC2), TC-009502 (BR1_TS30_TC3), TC-009504 (BR1_TS31_TC1), TC-009505 (BR1_TS31_TC2), TC-009507 (BR1_TS32_TC1), TC-009508 (BR1_TS32_TC2), TC-009510 (BR1_TS33_TC1), TC-009511 (BR1_TS33_TC2), TC-009513 (BR1_TS34_TC1), TC-009514 (BR1_TS34_TC2), TC-009516 (BR1_TS35_TC1), TC-009517 (BR1_TS35_TC2), TC-009519 (BR1_TS36_TC1), TC-009520 (BR1_TS36_TC2), TC-009551 (BR1_TS147_TC2), TC-009555 (BR1_TS148_TC2), TC-009559 (BR1_TS149_TC2), TC-009562 (BR1_TS150_TC2), TC-009565 (BR1_TS151_TC2), TC-009568 (BR1_TS152_TC2), TC-009571 (BR1_TS153_TC2), TC-009587 (BR1_TS161_TC1), TC-009588 (BR1_TS162_TC1), TC-009589 (BR1_TS163_TC1), TC-009590 (BR1_TS164_TC1), TC-009591 (BR1_TS165_TC1), TC-009592 (BR1_TS166_TC1), TC-009593 (BR1_TS167_TC1), TC-009595 (BR1_TS168_TC3), TC-009596 (BR1_TS168_TC4), TC-009601 (BR1_TS169_TC2), TC-009602 (BR1_TS169_TC3), TC-009607 (BR1_TS170_TC2), TC-009608 (BR1_TS170_TC3), TC-009612 (BR1_TS171_TC2), TC-009613 (BR1_TS171_TC3), TC-009617 (BR1_TS172_TC2), TC-009618 (BR1_TS172_TC3), TC-009622 (BR1_TS173_TC3), TC-009624 (BR1_TS173_TC5), TC-009627 (BR1_TS173_TC8), TC-009631 (BR1_TS173_TC12), TC-009634 (BR1_TS174_TC3), TC-009636 (BR1_TS174_TC5), TC-009639 (BR1_TS174_TC8), TC-009643 (BR1_TS174_TC12), TC-009645 (BR1_TS175_TC2), TC-009647 (BR1_TS175_TC4), TC-009650 (BR1_TS175_TC7), TC-009652 (BR1_TS175_TC9), TC-009655 (BR1_TS175_TC12), TC-009657 (BR1_TS175_TC14), TC-009660 (BR1_TS176_TC2), TC-009662 (BR1_TS176_TC4), TC-009665 (BR1_TS176_TC7), TC-009667 (BR1_TS176_TC9), TC-009670 (BR1_TS177_TC2), TC-009672 (BR1_TS177_TC4), TC-009675 (BR1_TS177_TC7), TC-009677 (BR1_TS177_TC9), TC-009681 (BR1_TS178_TC3), TC-009682 (BR1_TS178_TC4), TC-009687 (BR1_TS179_TC3), TC-009688 (BR1_TS179_TC4), TC-009692 (BR1_TS180_TC2), TC-009693 (BR1_TS180_TC3), TC-009696 (BR1_TS181_TC2), TC-009697 (BR1_TS181_TC3), TC-009700 (BR1_TS182_TC2), TC-009701 (BR1_TS182_TC3)

</details>

<a id="p9"></a>

### 9. The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 50 · **Priority:** Low · **Defect id:** Q-04 / QUOTE_CONTEXT · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 16](MasterCard_Credit_Defect_Demo_Sheet.md#d16)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-008876** (BR1_TS1_TC27) - EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved ([test case line 24](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L24)) |
| **Test data** | step 1: [TD-TC-008876.step1.purchase.json](../mastercard_Credit_27_11_24/test_data/TD-TC-008876.step1.purchase.json) · step 2: [TD-TC-008876.step2.void.json](../mastercard_Credit_27_11_24/test_data/TD-TC-008876.step2.void.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 24](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L24)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." |
| **Expected** | Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card. |
| **What is the issue** | The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85)
- **ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)

<details><summary>The other 49 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-008877](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L25) | BR1_TS1_TC28 | EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-008881](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L29) | BR1_TS1_TC32 | EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-008920](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L68) | BR1_TS2_TC26 | EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-008921](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L69) | BR1_TS2_TC27 | EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-008925](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L73) | BR1_TS2_TC31 | EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-008963](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L105) | BR1_TS3_TC20 | Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-008964](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L106) | BR1_TS3_TC21 | Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-008968](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L110) | BR1_TS3_TC25 | Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-009003](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L139) | BR1_TS4_TC18 | Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-009004](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L140) | BR1_TS4_TC19 | Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-009008](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L144) | BR1_TS4_TC23 | Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-009042](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L171) | BR1_TS5_TC17 | Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-009043](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L172) | BR1_TS5_TC18 | Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-009047](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L176) | BR1_TS5_TC22 | Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-009081](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L203) | BR1_TS6_TC17 | Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-009082](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L204) | BR1_TS6_TC18 | Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-009086](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L208) | BR1_TS6_TC22 | Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-009121](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L237) | BR1_TS7_TC19 | Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-009122](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L238) | BR1_TS7_TC20 | Credential on File Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-009126](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L242) | BR1_TS7_TC24 | Credential on File Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-009161](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L270) | BR1_TS8_TC17 | Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-009162](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L271) | BR1_TS8_TC18 | Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-009166](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L275) | BR1_TS8_TC22 | Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-009219](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L328) | BR1_TS11_TC16 | EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009220](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L329) | BR1_TS11_TC17 | EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009243](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L352) | BR1_TS12_TC13 | EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009244](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L353) | BR1_TS12_TC14 | EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009271](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L380) | BR1_TS13_TC17 | Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009272](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L381) | BR1_TS13_TC18 | Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009292](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L401) | BR1_TS14_TC13 | Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009293](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L402) | BR1_TS14_TC14 | Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009313](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L422) | BR1_TS15_TC13 | Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009314](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L423) | BR1_TS15_TC14 | Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009334](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L443) | BR1_TS16_TC13 | Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009335](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L444) | BR1_TS16_TC14 | Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009355](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L464) | BR1_TS17_TC13 | Credential on File Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009356](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L465) | BR1_TS17_TC14 | Credential on File Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009376](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L485) | BR1_TS18_TC13 | Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009377](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L486) | BR1_TS18_TC14 | Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009627](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L736) | BR1_TS173_TC8 | SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009628](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L737) | BR1_TS173_TC9 | SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009639](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L748) | BR1_TS174_TC8 | SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009640](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L749) | BR1_TS174_TC9 | SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009655](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L764) | BR1_TS175_TC12 | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009656](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L765) | BR1_TS175_TC13 | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009665](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L774) | BR1_TS176_TC7 | SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009666](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L775) | BR1_TS176_TC8 | SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-009675](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L784) | BR1_TS177_TC7 | SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-009676](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L785) | BR1_TS177_TC8 | SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |

</details>

<a id="p10"></a>

### 10. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 44 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 16](MasterCard_Credit_Defect_Demo_Sheet.md#d16)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-008854** (BR1_TS1_TC5) - EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-008854.json](../mastercard_Credit_27_11_24/test_data/TD-TC-008854.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 43 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-008860](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L8) | BR1_TS1_TC11 | EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-008861](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L9) | BR1_TS1_TC12 | EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-008866](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L14) | BR1_TS1_TC17 | EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-008897](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L45) | BR1_TS2_TC3 | EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-008903](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L51) | BR1_TS2_TC9 | EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-008904](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L52) | BR1_TS2_TC10 | EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-008909](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L57) | BR1_TS2_TC15 | EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-008940](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L88) | BR1_TS3_TC3 | Magnetic Stripe Purchase/Capture → approved |
| [TC-008947](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L93) | BR1_TS3_TC8 | Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-008980](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L122) | BR1_TS4_TC1 | Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-008987](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L127) | BR1_TS4_TC6 | Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-009019](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L155) | BR1_TS5_TC1 | Manual / Keyed Purchase/Capture → approved |
| [TC-009026](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L160) | BR1_TS5_TC6 | Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-009059](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L187) | BR1_TS6_TC1 | Chip Fallback Purchase/Capture → approved |
| [TC-009066](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L192) | BR1_TS6_TC6 | Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-009098](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L219) | BR1_TS7_TC1 | Credential on File Purchase/Capture, then Purchase Reversal (Purchase Reversal with Suspected Fraud Reversal Indicator Information) → approved |
| [TC-009099](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L220) | BR1_TS7_TC2 | Credential on File Purchase/Capture → approved |
| [TC-009106](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L225) | BR1_TS7_TC7 | Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-009139](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L254) | BR1_TS8_TC1 | Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-009146](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L259) | BR1_TS8_TC6 | Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-009399](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L508) | BR1_TS19_TC15 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides |
| [TC-009400](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L509) | BR1_TS19_TC16 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns N (Neither ZIP nor address match) → issuer_decides |
| [TC-009401](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L510) | BR1_TS19_TC17 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns R (System unavailabl e, retry) → issuer_decides |
| [TC-009402](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L511) | BR1_TS19_TC18 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns S (AVS not supported) → issuer_decides |
| [TC-009403](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L512) | BR1_TS19_TC19 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns U (Information not available) → issuer_decides |
| [TC-009404](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L513) | BR1_TS19_TC20 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns W (For U.S., 9-digit ZIP matches, address does not. For non- US, ZIP matches, address does not) → issuer_decides |
| [TC-009405](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L514) | BR1_TS19_TC21 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns X (For U.S., all digits match. For non-U.S., ZIP and address match) → issuer_decides |
| [TC-009406](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L515) | BR1_TS19_TC22 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns Y (Address & 5-digit ZIP match) → issuer_decides |
| [TC-009407](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L516) | BR1_TS19_TC23 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns Z (5-digit ZIP matches, address does not) → issuer_decides |
| [TC-009680](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L789) | BR1_TS178_TC2 | SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-009686](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L795) | BR1_TS179_TC2 | SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-009717](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L826) | BR1_TS9_TC1 | Manual / Keyed Mail/Phone Purchase Required field Partial Approval Indicator omitted → declined |
| [TC-009718](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L827) | BR1_TS11_TC2 | EMV Contact Chip Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-009720](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L829) | BR1_TS11_TC1 | EMV Contact Chip Authorization Only Required field EMV Chip Data Length sent empty → declined |
| [TC-009722](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L830) | BR1_TS168_TC1 | SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Product Amount contains a character outside its character type (N) → declined |
| [TC-009723](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L831) | BR1_TS175_TC1 | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined |
| [TC-009724](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L832) | BR1_TS174_TC1 | SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined |
| [TC-009726](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L833) | BR1_TS173_TC1 | SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-009728](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L835) | BR1_TS2_TC1 | EMV Contactless Chip Purchase/Capture CA Public Key File Checksum exactly at its documented maximum length (25 bytes) is accepted → approved |
| [TC-009729](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L836) | BR1_TS1_TC1 | EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined |
| [TC-009730](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L837) | BR1_TS11_TC3 | EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined |
| [TC-009731](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L838) | BR1_TS21_TC1 | EMV Contact Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined |
| [TC-009732](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L839) | BR1_TS1_TC2 | EMV Contact Chip Purchase/Capture EMV Chip Data one byte over its documented maximum length → declined |

</details>

<a id="p11"></a>

### 11. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 16](MasterCard_Credit_Defect_Demo_Sheet.md#d16)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-009727** (BR1_TS1_TC3) - EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 834](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L834)) |
| **Test data** | step 1: [TD-TC-009727.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009727.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 834](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L834)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

<a id="p12"></a>

### 12. Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-02 / CITATION_OUTDATED_PAGE · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 16](MasterCard_Credit_Defect_Demo_Sheet.md#d16)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-009729** (BR1_TS1_TC1) - EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined ([test case line 836](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L836)) |
| **Test data** | step 1: [TD-TC-009729.json](../mastercard_Credit_27_11_24/test_data/TD-TC-009729.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 836](../mastercard_Credit_27_11_24/test_cases/test_cases.jsonl#L836)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step` |
| **Actual** | `request -> Variable Information Data Segment -> Variable Information (source_page), every step` = `null` |
| **Expected** | Change the cited page from 246 to 555. The data values are not affected. |
| **What is the issue** | The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, 2026-4 PDF p.246 (printed 12-29) does not contain it; it is on 2026-4 PDF p.555 (printed Appendix I-6). |

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.419** (printed 13-86): definition of Element 113 Variable Information (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=419)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.92**: Element 113 Variable Information, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=92)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=228)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `mastercard_Credit_27_11_24:main:20261127-170637-783596` (validated 2026-11-27T17:07, status `recorded`).
- Only defects are listed. Not listed here: 7 points to confirm with BUYPASS / SME (221 test cases), 6 kinds of value awaited from the client or at run time (838 test cases), 666 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [MasterCard_Credit_Defect_Demo_Sheet.md](MasterCard_Credit_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key mastercard_Credit_27_11_24:main:20261127-170637-783596`
