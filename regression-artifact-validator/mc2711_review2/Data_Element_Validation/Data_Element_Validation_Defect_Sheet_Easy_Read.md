# Run 27-11, data element validation part - defects explained simply

This is the easy-read version of [Data_Element_Validation_Defect_Sheet.md](Data_Element_Validation_Defect_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `mastercard_Credit_27_11_24`, data element validation part, 805 test cases · run key `mastercard_Credit_27_11_24:data_element_validation:20261127-171107-62a3bc` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

## How to check a defect yourself

1. Open the example's **test data** file at the line given (the link opens it) and find the field named in **Where is the issue**. Its value is the **Actual**; the **Expected** says what it should be.
2. Open the ATL105 specification [BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf) at the **PDF page** given - the page number your PDF viewer shows; the page number printed in the footer is in brackets - and read the quoted sentence or the field definition. Every quoted sentence was found word for word on that page by the tool.
3. Open the [compendium](../../ATL105_Reference_Compendium.pdf) at the page given and read the rule.
4. If the example is right, the other test cases listed under it have the same defect.

Page numbers: the **Check it by hand** lines give pages of the 2026-3 PDF. The validator reads the 2026-5 release, so page numbers inside its own texts (Actual, Expected, What is the issue) are pages of the 2026-5 PDF and are marked '2026-5 PDF p.N'; the printed page in the footer is usually the same in both.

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

**33 defects** in 701 test cases of the 805 test cases of this part · priority High 24 · Medium 2 · Low 7

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Account Number is not valid (Negative tests that break a second rule besides the one under test)](#p1) | High | TC-009749 | 3 | confirmed |
| 2 | [Information Byte is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p2) | High | TC-009735 | 1 | confirmed |
| 3 | [Card Type Total Amount (Totals) is not valid (Negative tests that break a second rule besides the one under test)](#p3) | High | TC-009884 | 8 | not reviewed |
| 4 | [Card Type Total Count (Totals) is not valid (Negative tests that break a second rule besides the one under test)](#p4) | High | TC-009884 | 7 | not reviewed |
| 5 | [Card Label (Totals) is not valid (Negative tests that break a second rule besides the one under test)](#p5) | High | TC-009890 | 7 | not reviewed |
| 6 | [Table 005 value is not valid (Negative tests that break a second rule besides the one under test)](#p6) | High | TC-010368 | 6 | not reviewed |
| 7 | [Table 005 length is wrong (Negative tests that break a second rule besides the one under test)](#p7) | High | TC-009981 | 3 | not reviewed |
| 8 | [Table 030 (POS Condition Code) is missing (Negative tests that break a second rule besides the one under test)](#p8) | High | TC-009987 | 3 | not reviewed |
| 9 | [Approval Number is not valid (Negative tests that break a second rule besides the one under test)](#p9) | High | TC-009805 | 2 | not reviewed |
| 10 | [The Credential on File indicators are missing (Negative tests that break a second rule besides the one under test)](#p10) | High | TC-009987 | 2 | not reviewed |
| 11 | [The Totals Request carries the wrong segments (Negative tests that break a second rule besides the one under test)](#p11) | High | TC-010451 | 1 | not reviewed |
| 12 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p12) | High | TC-009744 | 31 | not reviewed - the same finding was sent to BUYPASS / SME on TC-009743 |
| 13 | [Marked 'ready' although the terminal is a placeholder (The Terminal Identifier is a generated placeholder, yet the test cases are marked ready)](#p13) | High | TC-009741 | 3 | not reviewed - the same finding was rejected on TC-009739 |
| 14 | [Terminal Identifier is not at its documented maximum length (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p14) | High | TC-009740 | 21 | not reviewed |
| 15 | [Fuel Purchase Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p15) | High | TC-009765 | 2 | not reviewed |
| 16 | [Tax Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p16) | High | TC-009777 | 2 | not reviewed |
| 17 | [Table 005 value is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p17) | High | TC-009979 | 2 | not reviewed |
| 18 | [Nonfuel Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p18) | High | TC-009771 | 1 | not reviewed |
| 19 | [Test data does not meet the test case's own rule check LEG-NONFUEL-AMOUNT-MAX-LENGTH (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p19) | High | TC-009771 | 1 | not reviewed |
| 20 | [Information Byte (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p20) | High | TC-009828 | 1 | not reviewed |
| 21 | [Totals Date (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p21) | High | TC-009845 | 1 | not reviewed |
| 22 | [EMV Additional Information Indicator (Element 191) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p22) | High | TC-010203 | 1 | not reviewed |
| 23 | [Conditional fields sent although their condition does not apply (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)](#p23) | High | TC-009759 | 6 | not reviewed - the same finding was sent to BUYPASS / SME on TC-009765 |
| 24 | [Approval Number is not valid (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)](#p24) | High | TC-009794 | 1 | not reviewed |
| 25 | [Same request as another test case (difference only on the device / response side)](#p25) | Medium | TC-010462 | 1 | confirmed |
| 26 | [Expected Response Code not stated for a step, or several codes accepted](#p26) | Medium | TC-009833 | 120 | not reviewed - the same finding was sent to BUYPASS / SME on TC-009828 |
| 27 | [The quote cited for p.408 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p27) | Low | TC-009733 | 559 | not reviewed |
| 28 | [The quote cited for p.400 is not in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p28) | Low | TC-009836 | 38 | not reviewed |
| 29 | [The citation of the rule gives no ATL105 page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p29) | Low | TC-010360 | 29 | not reviewed |
| 30 | [The citation of p.575 has no quoted text (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p30) | Low | TC-010362 | 22 | not reviewed |
| 31 | [Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p31) | Low | TC-009974 | 10 | not reviewed |
| 32 | [The quote cited for p.419 is on a different page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p32) | Low | TC-009850 | 5 | not reviewed |
| 33 | [The quote cited for p.401 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p33) | Low | TC-009758 | 3 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Account Number is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-09 / FIELD_2 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009749** (BRDE_TS1_TC17) - Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51) ([test case line 17](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17)) |
| **Test data** | **step 1: [TD-TC-009749.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json)** |
| **Where is the issue** | step 1, [TD-TC-009749.json line 14](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105 |
| **Actual** | `TOTALS REQUEST` |
| **Expected** | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| **What is the issue** | 'TOTALS REQUEST' fails the card-number check digit (Luhn). |
| **AI review** | **CONFIRMED** (high): Worklist DE C1: Opened the request, sidecar and objective. The sole intended violation is oversized Card Discretionary Block Data, but the financial request also replaces Account Number with TOTALS REQUEST; this unrelated field mutation prevents isolating the target defect. |

**The test data lines - actual, then expected** (`TD-TC-009749.json`):

```jsonc
// line 14 - actual
"AccountNumber": "TOTALS REQUEST",
// expected
"AccountNumber": "TOTALS REQUEST",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)
- **ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356)
- **Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=56)

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009751](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L19) | BRDE_TS1_TC31 | Standard Message Data Segment: Card Discretionary Block Data contains a character outside its character type (AN) |
| [TC-009807](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L75) | BRDE_TS1_TC91 | Standard Message Data Segment: Card Discretionary Block Data of a manually entered card is not a valid MMYY expiration date (impossible month) |

</details>

<a id="p2"></a>

### 2. Information Byte is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_44 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-009735** (BRDE_TS1_TC7) - Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted ([test case line 3](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L3)) |
| **Test data** | **step 1: [TD-TC-009735.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json)** |
| **Where is the issue** | step 1, [TD-TC-009735.json line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L8) → Standard Message Data Segment (Segment 100) → `InformationByte` - this is Element 44 of ATL105 |
| **Actual** | `A` |
| **Expected** | A value that meets: 1 character: 'A' = not a valid code. |
| **What is the issue** | 'A' is not a valid Information Byte (?, 0 or 1). |
| **AI review** | **CONFIRMED** (high): Worklist DE C4: Opened the positive boundary definition, request and sidecar. One-byte length does not make A a documented value; the rule's allowed codes directly exclude A. |

**The test data lines - actual, then expected** (`TD-TC-009735.json`):

```jsonc
// line 8 - actual
"InformationByte": "A",
// expected
"InformationByte": "A",  // D-15: A value that meets: 1 character: 'A' = not a valid code.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.379** (printed 13-46), Element 44 Information Byte (Chapter 13): "0 Single-message transmission" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379)
- **ATL105 2026-3, PDF p.379** (printed 13-46): definition of Element 44 Information Byte (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379)
- **ELEM-A-RULE-063** (compendium p.80) [AI review]: "Information Byte (44) ∈ {? download, 0 single-message, 1 multimessage (line remains open)}. p13-46" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **ELEM-A-RULE-063** (compendium p.80): "Information Byte (44) ∈ {? download, 0 single-message, 1 multimessage (line remains open)}. p13-46" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.65**: Element 44 Information Byte, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=65)

Only this test case has this defect.

<a id="p3"></a>

### 3. Card Type Total Amount (Totals) is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 8 · **Priority:** High · **Defect id:** D-09 / FIELD_105_15 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009884** (BRDE_TS6_TC15) - Totals Data Segment: Card Label one byte over its documented maximum length (4) ([test case line 152](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L152)) |
| **Test data** | **step 1: [TD-TC-009884.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json)** |
| **Where is the issue** | step 1, [TD-TC-009884.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5) → Totals Data Segment (Segment 105) → `CardTypeTotalAmount` - this is Element 15 of ATL105 |
| **Actual** | (empty) |
| **Expected** | A value that meets: Required. |
| **What is the issue** | '' Card Type Total Amount is required. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.367** (printed 13-34), Element 15 Card Type Total Amount (Chapter 13): "Fixed length of eight digits with two assumed decimal places" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=367)
- **ATL105 2026-3, PDF p.367** (printed 13-34): definition of Element 15 Card Type Total Amount (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=367)
- **Compendium p.61**: Element 15 Card Type Total Amount, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=61)

<details><summary>The other 7 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009886](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L154) | BRDE_TS6_TC29 | Totals Data Segment: Card Label contains a character outside its character type (AN) |
| [TC-009888](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L156) | BRDE_TS6_TC54 | Totals Data Segment: Card Label value not in its documented valid values |
| [TC-009889](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L157) | BRDE_TS6_TC67 | Totals Data Segment: Card Label one byte under its fixed length (4) |
| [TC-009890](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L158) | BRDE_TS6_TC17 | Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5) |
| [TC-009892](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L160) | BRDE_TS6_TC31 | Totals Data Segment: Card Type Total Count contains a character outside its character type (N) |
| [TC-009894](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L162) | BRDE_TS6_TC69 | Totals Data Segment: Card Type Total Count one byte under its fixed length (5) |
| [TC-009895](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L163) | BRDE_TS6_TC77 | Totals Data Segment: Card Type Total Count one below its documented range (00001-99999) |

</details>

<a id="p4"></a>

### 4. Card Type Total Count (Totals) is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-09 / FIELD_105_16 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009884** (BRDE_TS6_TC15) - Totals Data Segment: Card Label one byte over its documented maximum length (4) ([test case line 152](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L152)) |
| **Test data** | **step 1: [TD-TC-009884.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json)** |
| **Where is the issue** | step 1, [TD-TC-009884.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5) → Totals Data Segment (Segment 105) → `CardTypeTotalCount` - this is Element 16 of ATL105 |
| **Actual** | (empty) |
| **Expected** | A value that meets: Required. |
| **What is the issue** | '' Card Type Total Count is required. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.368** (printed 13-35), Element 16 Card Type Total Count (Chapter 13): "Fixed length of five digits" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=368)
- **ATL105 2026-3, PDF p.368** (printed 13-35), Element 16 Card Type Total Count (Chapter 13): "Valid Codes/Values: 00001–99999" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=368)
- **ATL105 2026-3, PDF p.368** (printed 13-35): definition of Element 16 Card Type Total Count (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=368)
- **Compendium p.61**: Element 16 Card Type Total Count, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=61)

<details><summary>The other 6 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009886](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L154) | BRDE_TS6_TC29 | Totals Data Segment: Card Label contains a character outside its character type (AN) |
| [TC-009888](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L156) | BRDE_TS6_TC54 | Totals Data Segment: Card Label value not in its documented valid values |
| [TC-009889](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L157) | BRDE_TS6_TC67 | Totals Data Segment: Card Label one byte under its fixed length (4) |
| [TC-009898](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L166) | BRDE_TS6_TC16 | Totals Data Segment: Card Type Total Amount one byte over its documented maximum length (8) |
| [TC-009900](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L168) | BRDE_TS6_TC30 | Totals Data Segment: Card Type Total Amount contains a character outside its character type (N) |
| [TC-009902](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L170) | BRDE_TS6_TC68 | Totals Data Segment: Card Type Total Amount one byte under its fixed length (8) |

</details>

<a id="p5"></a>

### 5. Card Label (Totals) is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-09 / FIELD_105_13 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009890** (BRDE_TS6_TC17) - Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5) ([test case line 158](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L158)) |
| **Test data** | **step 1: [TD-TC-009890.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json)** |
| **Where is the issue** | step 1, [TD-TC-009890.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L5) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | (empty) |
| **Expected** | A value that meets: Required. |
| **What is the issue** | '' Card Label is required. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234)
- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

<details><summary>The other 6 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009892](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L160) | BRDE_TS6_TC31 | Totals Data Segment: Card Type Total Count contains a character outside its character type (N) |
| [TC-009894](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L162) | BRDE_TS6_TC69 | Totals Data Segment: Card Type Total Count one byte under its fixed length (5) |
| [TC-009895](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L163) | BRDE_TS6_TC77 | Totals Data Segment: Card Type Total Count one below its documented range (00001-99999) |
| [TC-009898](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L166) | BRDE_TS6_TC16 | Totals Data Segment: Card Type Total Amount one byte over its documented maximum length (8) |
| [TC-009900](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L168) | BRDE_TS6_TC30 | Totals Data Segment: Card Type Total Amount contains a character outside its character type (N) |
| [TC-009902](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L170) | BRDE_TS6_TC68 | Totals Data Segment: Card Type Total Amount one byte under its fixed length (8) |

</details>

<a id="p6"></a>

### 6. Table 005 value is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 6 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-010368** (BRDE_TS30_TC11) - Financial Transaction Request – Message structure: Required field Information Byte omitted (Authorization Only) ([test case line 635](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L635)) |
| **Test data** | **step 1: [TD-TC-010368.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010368.json)** |
| **Where is the issue** | step 1, [TD-TC-010368.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010368.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `021` |
| **Expected** | 021 |
| **What is the issue** | '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). |

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)

<details><summary>The other 5 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-010373](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L640) | BRDE_TS30_TC35 | Financial Transaction Request – Message structure: Required field Terminal Identifier omitted (Authorization Only) |
| [TC-010378](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L645) | BRDE_TS30_TC23 | Financial Transaction Request – Message structure: Required field Prompt Code omitted (Authorization Only) |
| [TC-010383](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L650) | BRDE_TS30_TC5 | Financial Transaction Request – Message structure: Required field Account Number omitted (Authorization Only) |
| [TC-010388](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L655) | BRDE_TS30_TC29 | Financial Transaction Request – Message structure: Required field Sequence Number omitted (Authorization Only) |
| [TC-010393](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L660) | BRDE_TS30_TC17 | Financial Transaction Request – Message structure: Required field Partial Approval Indicator omitted (Authorization Only) |

</details>

<a id="p7"></a>

### 7. Table 005 length is wrong (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-09 / VARINFO_LENGTH · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009981** (BRDE_TS10_TC3) - Variable Information Data Segment: Variable Information one byte over its documented maximum length ([test case line 249](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L249)) |
| **Test data** | **step 1: [TD-TC-009981.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009981.json)** |
| **Where is the issue** | step 1, [TD-TC-009981.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009981.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | (empty) |
| **Expected** | 983 |
| **What is the issue** | '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA' is 983 characters long. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.243** (printed 12-29), Section 12.10 Variable Information Data Segment: "Identifies the length of Variable Information (Element No. 113)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009982](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L250) | BRDE_TS10_TC6 | Variable Information Data Segment: Variable Information contains a character outside its character type (AN) |
| [TC-009983](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L251) | BRDE_TS10_TC15 | Variable Information Data Segment: Required field Variable Information sent empty |

</details>

<a id="p8"></a>

### 8. Table 030 (POS Condition Code) is missing (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009987** (BRDE_TS10_TC19) - Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C ([test case line 255](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L255)) |
| **Test data** | **step 1: [TD-TC-009987.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json)** |
| **Where is the issue** | step 1, [TD-TC-009987.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 032, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |

**The test data lines - actual, then expected** (`TD-TC-009987.json`):

```jsonc
// line 27 - actual
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-09: Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.; D-09: Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-t
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)
- **Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009988](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L256) | BRDE_TS10_TC20 | Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C |
| [TC-010364](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L631) | BRDE_TS30_TC44 | Financial Transaction Request – Message structure: EMV Request Data Segment (from EMV Financial Transaction Request) sent |

</details>

<a id="p9"></a>

### 9. Approval Number is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / FIELD_5 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009805** (BRDE_TS1_TC93) - Standard Message Data Segment: Segment Length one more than its rendered bytes ([test case line 73](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L73)) |
| **Test data** | **step 1: [TD-TC-009805.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json)** |
| **Where is the issue** | step 1, [TD-TC-009805.json line 23](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `0CI2N6` |
| **Expected** | A value that meets: Not sent on a purchase. |
| **What is the issue** | '0CI2N6' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization. |

**The test data lines - actual, then expected** (`TD-TC-009805.json`):

```jsonc
// line 23 - actual
"ApprovalNumber": "0CI2N6",
// expected
"ApprovalNumber": "0CI2N6",  // D-09: A value that meets: Not sent on a purchase.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=58)

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009806](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L74) | BRDE_TS1_TC92 | Standard Message Data Segment: Segment Length one less than its rendered bytes |

</details>

<a id="p10"></a>

### 10. The Credential on File indicators are missing (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-009987** (BRDE_TS10_TC19) - Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C ([test case line 255](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L255)) |
| **Test data** | **step 1: [TD-TC-009987.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json)** |
| **Where is the issue** | step 1, [TD-TC-009987.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 032, 031` |
| **Expected** | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-009987.json`):

```jsonc
// line 27 - actual
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-09: Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.; D-09: Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-t
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568)
- **ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583)
- **ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142)
- **ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009988](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L256) | BRDE_TS10_TC20 | Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C |

</details>

<a id="p11"></a>

### 11. The Totals Request carries the wrong segments (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TOTALS_SEGMENTS · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-010451** (BRDE_TS32_TC6) - Totals Request – Message structure: required Totals Data Segment omitted ([test case line 718](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L718)) |
| **Test data** | **step 1: [TD-TC-010451.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010451.json)** |
| **Where is the issue** | TD-TC-010451.json |
| **Actual** | `(none)` |
| **Expected** | Send only the Totals Data Segment. |
| **What is the issue** | A Totals Request contains Data Section 1 and the Totals Data Segment (105) only. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.175** (printed 11-15), Section 11.4.1.1 Totals Request: "Note: Totals Request messages do not contain Data Section No. 2 [Standard Message Data Segment (Data Segment No. 100)]." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=175)

Only this test case has this defect.

<a id="p12"></a>

### 12. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 31 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 2](Data_Element_Validation_Defect_Sheet.md#d2)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-009744** (BRDE_TS1_TC39) - Standard Message Data Segment: Prompt Code contains a character outside its character type (AN) ([test case line 12](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L12)) |
| **Test data** | **step 1: [TD-TC-009744.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009744.json)** |
| **Where is the issue** | step 1, [TD-TC-009744.json line 15](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009744.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `1029` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '1029' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-009744.json`):

```jsonc
// line 7 - actual
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// line 15 - actual
"CardDiscretionaryBlockData": "1029",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2910 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2910 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

**Note:** the AI review checked this same validator finding on TC-009743 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist DE C2: Opened the request, sidecar and Prompt Code overlength objective. The cited basis is for swiped track parsing and manually keyed expiry, not a direct EMV content rule; do not infer a mandatory EMV layout from those conditional rules. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 30 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009745](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L13) | BRDE_TS1_TC56 | Standard Message Data Segment: Required field Prompt Code sent empty |
| [TC-009746](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L14) | BRDE_TS1_TC15 | Standard Message Data Segment: Account Number one byte over its documented maximum length (24) |
| [TC-009748](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L16) | BRDE_TS1_TC44 | Standard Message Data Segment: Required field Account Number sent empty |
| [TC-009814](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L82) | BRDE_TS1_TC57 | Standard Message Data Segment: Required field Prompt Code sent empty (Authorization Only) |
| [TC-009815](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L83) | BRDE_TS1_TC59 | Standard Message Data Segment: Required field Prompt Code sent empty (Merchandise Return) |
| [TC-009816](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L84) | BRDE_TS1_TC58 | Standard Message Data Segment: Required field Prompt Code sent empty (Balance Inquiry) |
| [TC-009817](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L85) | BRDE_TS1_TC45 | Standard Message Data Segment: Required field Account Number sent empty (Authorization Only) |
| [TC-009818](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L86) | BRDE_TS1_TC47 | Standard Message Data Segment: Required field Account Number sent empty (Merchandise Return) |
| [TC-009819](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L87) | BRDE_TS1_TC46 | Standard Message Data Segment: Required field Account Number sent empty (Balance Inquiry) |
| [TC-009969](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L237) | BRDE_TS10_TC1 | Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3) |
| [TC-009970](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L238) | BRDE_TS10_TC4 | Variable Information Data Segment: Variable Information Indicator contains a character outside its character type (AN) |
| [TC-009971](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L239) | BRDE_TS10_TC7 | Variable Information Data Segment: Required field Variable Information Indicator sent empty |
| [TC-009972](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L240) | BRDE_TS10_TC21 | Variable Information Data Segment: Variable Information Indicator value not in its documented valid values |
| [TC-009983](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L251) | BRDE_TS10_TC15 | Variable Information Data Segment: Required field Variable Information sent empty |
| [TC-010356](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L623) | BRDE_TS30_TC22 | Financial Transaction Request – Message structure: Required field Prompt Code omitted |
| [TC-010357](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L624) | BRDE_TS30_TC4 | Financial Transaction Request – Message structure: Required field Account Number omitted |
| [TC-010378](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L645) | BRDE_TS30_TC23 | Financial Transaction Request – Message structure: Required field Prompt Code omitted (Authorization Only) |
| [TC-010379](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L646) | BRDE_TS30_TC27 | Financial Transaction Request – Message structure: Required field Prompt Code omitted (Merchandise Return) |
| [TC-010380](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L647) | BRDE_TS30_TC24 | Financial Transaction Request – Message structure: Required field Prompt Code omitted (Balance Inquiry) |
| [TC-010383](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L650) | BRDE_TS30_TC5 | Financial Transaction Request – Message structure: Required field Account Number omitted (Authorization Only) |
| [TC-010384](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L651) | BRDE_TS30_TC9 | Financial Transaction Request – Message structure: Required field Account Number omitted (Merchandise Return) |
| [TC-010385](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L652) | BRDE_TS30_TC6 | Financial Transaction Request – Message structure: Required field Account Number omitted (Balance Inquiry) |
| [TC-010400](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L667) | BRDE_TS31_TC36 | EMV Financial Transaction Request – Message structure: Required field Prompt Code omitted |
| [TC-010401](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L668) | BRDE_TS31_TC4 | EMV Financial Transaction Request – Message structure: Required field Account Number omitted |
| [TC-010422](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L689) | BRDE_TS31_TC37 | EMV Financial Transaction Request – Message structure: Required field Prompt Code omitted (Authorization Only) |
| [TC-010423](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L690) | BRDE_TS31_TC39 | EMV Financial Transaction Request – Message structure: Required field Prompt Code omitted (Merchandise Return) |
| [TC-010424](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L691) | BRDE_TS31_TC38 | EMV Financial Transaction Request – Message structure: Required field Prompt Code omitted (Balance Inquiry) |
| [TC-010425](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L692) | BRDE_TS31_TC5 | EMV Financial Transaction Request – Message structure: Required field Account Number omitted (Authorization Only) |
| [TC-010426](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L693) | BRDE_TS31_TC7 | EMV Financial Transaction Request – Message structure: Required field Account Number omitted (Merchandise Return) |
| [TC-010427](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L694) | BRDE_TS31_TC6 | EMV Financial Transaction Request – Message structure: Required field Account Number omitted (Balance Inquiry) |

</details>

<a id="p13"></a>

### 13. Marked 'ready' although the terminal is a placeholder (The Terminal Identifier is a generated placeholder, yet the test cases are marked ready)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** C-03 / READY_WITH_PLACEHOLDER · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 3](Data_Element_Validation_Defect_Sheet.md#d3)

**In simple words:** Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then.

| Example | |
|---|---|
| **Test case** | **TC-009741** (BRDE_TS1_TC43) - Standard Message Data Segment: Terminal Identifier contains a character outside its character type (AN) ([test case line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L9)) |
| **Test data** | step 1: [TD-TC-009741.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009741.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L9)) → `status` |
| **Actual** | `status` = `ready` |
| **Expected** | `status` = `requires_review` (not `ready`) until the real Terminal Identifier is supplied. |
| **What is the issue** | The test case status is 'ready', but its Terminal Identifier is still a placeholder. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410)

**Note:** the AI review checked this same validator finding on TC-009739 and rejected it (high confidence): Worklist DE C3: Opened the definition, request and sidecar: the target is Terminal Identifier one byte over 22. This is an intentional malformed value, not a generated valid terminal needing registration; the earlier C-03 filter also says not to raise placeholder-only readiness as a defect. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009832](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L100) | BRDE_TS6_TC27 | Totals Data Segment: Terminal Identifier one byte over its documented maximum length (22) |
| [TC-009834](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L102) | BRDE_TS6_TC41 | Totals Data Segment: Terminal Identifier contains a character outside its character type (AN) |

</details>

<a id="p14"></a>

### 14. Terminal Identifier is not at its documented maximum length (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 21 · **Priority:** High · **Defect id:** D-15 / X_BOUNDARY_NOT_AT_LIMIT · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-009740** (BRDE_TS1_TC14) - Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted ([test case line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L8)) |
| **Test data** | **step 1: [TD-TC-009740.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json)** |
| **Where is the issue** | step 1, [TD-TC-009740.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json#L9) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105 |
| **Actual** | `JX41894821001` |
| **Expected** | A valid Terminal Identifier of exactly 22 characters, or drop the test if no such value can be approved. |
| **What is the issue** | The test is meant to send Terminal Identifier at exactly 22 characters, but 'JX41894821001' has 13, so the boundary is not tested. |

**The test data lines - actual, then expected** (`TD-TC-009740.json`):

```jsonc
// line 9 - actual
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal; D-15: A valid Terminal Identifier of exactly 22 characters, or drop the test if no such value can be approved.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.410** (printed 13-77): definition of Element 102 Terminal Identifier (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410)
- **Compendium p.75**: Element 102 Terminal Identifier, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=75)

<details><summary>The other 20 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009747](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L15) | BRDE_TS1_TC1 | Standard Message Data Segment: Account Number exactly at its documented maximum length (24 bytes) is accepted |
| [TC-009750](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L18) | BRDE_TS1_TC3 | Standard Message Data Segment: Card Discretionary Block Data exactly at its documented maximum length (51 bytes) is accepted |
| [TC-009756](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L24) | BRDE_TS1_TC11 | Standard Message Data Segment: Pump/Lane Number exactly at its documented maximum length (2 bytes) is accepted |
| [TC-009762](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L30) | BRDE_TS1_TC6 | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented maximum length (8 bytes) is accepted |
| [TC-009768](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L36) | BRDE_TS1_TC9 | Standard Message Data Segment: Nonfuel Amount exactly at its documented maximum length (7 bytes) is accepted |
| [TC-009773](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L41) | BRDE_TS1_TC13 | Standard Message Data Segment: Tax Amount exactly at its documented maximum length (8 bytes) is accepted |
| [TC-009780](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L48) | BRDE_TS1_TC4 | Standard Message Data Segment: Cash Amount exactly at its documented maximum length (8 bytes) is accepted |
| [TC-009833](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L101) | BRDE_TS6_TC13 | Totals Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-009914](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L182) | BRDE_TS8_TC9 | Electronic Mail Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-009957](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L225) | BRDE_TS8_TC10 | Electronic Mail Data Segment: Text Data Length exactly at its documented maximum length (3 bytes) is accepted |
| [TC-010008](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L276) | BRDE_TS13_TC6 | TransArmor Load Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010047](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L315) | BRDE_TS14_TC10 | Proprietary Data Load Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010099](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L367) | BRDE_TS15_TC15 | Totals with Proprietary Data Load Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010167](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L435) | BRDE_TS15_TC3 | Totals with Proprietary Data Load Data Segment: Card Type Total Count exactly at its documented maximum length (5 bytes) is accepted |
| [TC-010248](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L516) | BRDE_TS18_TC7 | CA Public Key File Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010282](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L549) | BRDE_TS25_TC1 | Date and Time Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010288](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L555) | BRDE_TS26_TC4 | Moneris Key Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010310](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L577) | BRDE_TS27_TC1 | Phone Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010316](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L583) | BRDE_TS28_TC4 | Software Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010336](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L603) | BRDE_TS29_TC4 | Table Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |

</details>

<a id="p15"></a>

### 15. Fuel Purchase Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-15 / FIELD_41 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-009765** (BRDE_TS1_TC74) - Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted ([test case line 33](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L33)) |
| **Test data** | **step 1: [TD-TC-009765.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json)** |
| **Where is the issue** | step 1, [TD-TC-009765.json line 18](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L18) → Standard Message Data Segment (Segment 100) → `FuelPurchaseAmount` - this is Element 41 of ATL105 |
| **Actual** | `00000001` |
| **Expected** | A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01. |
| **What is the issue** | '00000001' is 8 characters long; the field allows at most 7. |

**The test data lines - actual, then expected** (`TD-TC-009765.json`):

```jsonc
// line 18 - actual
"FuelPurchaseAmount": "00000001",
// expected
"FuelPurchaseAmount": "",  // D-15: A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01.; D-02: empty - fuel field at a non-petroleum merchant
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.378** (printed 13-45), Element 41 Fuel Purchase Amount (Chapter 13): "Representation: Variable length of up to eight digits with two assumed decimal places" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=378)
- **ATL105 2026-3, PDF p.378** (printed 13-45), Element 41 Fuel Purchase Amount (Chapter 13): "Included on any transactions with fuel sales." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=378)
- **ATL105 2026-3, PDF p.378** (printed 13-45): definition of Element 41 Fuel Purchase Amount (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=378)
- **Compendium p.64**: Element 41 Fuel Purchase Amount, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=64)

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009766](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L34) | BRDE_TS1_TC73 | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range maximum (1-99999999) is accepted |

</details>

<a id="p16"></a>

### 16. Tax Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-15 / FIELD_99 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-009777** (BRDE_TS1_TC81) - Standard Message Data Segment: Tax Amount exactly at its documented range minimum (1-9999999) is accepted ([test case line 45](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L45)) |
| **Test data** | **step 1: [TD-TC-009777.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009777.json)** |
| **Where is the issue** | step 1, [TD-TC-009777.json line 20](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009777.json#L20) → Standard Message Data Segment (Segment 100) → `TaxAmount` - this is Element 99 of ATL105 |
| **Actual** | `00000001` |
| **Expected** | A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01. |
| **What is the issue** | '00000001' is 8 characters long; the field allows at most 7. |

**The test data lines - actual, then expected** (`TD-TC-009777.json`):

```jsonc
// line 20 - actual
"TaxAmount": "00000001",
// expected
"TaxAmount": "00000001",  // D-15: A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.408** (printed 13-75), Element 99 Tax Amount (Chapter 13): "Identifies the transaction tax amount in Data Segment No. 100, Standard Message Data Segment." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=408)
- **ATL105 2026-3, PDF p.408** (printed 13-75): definition of Element 99 Tax Amount (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=408)
- **Compendium p.75**: Element 99 Tax Amount, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=75)

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009778](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L46) | BRDE_TS1_TC80 | Standard Message Data Segment: Tax Amount exactly at its documented range maximum (1-9999999) is accepted |

</details>

<a id="p17"></a>

### 17. Table 005 value is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-15 / TABLE_005 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-009979** (BRDE_TS10_TC24) - Variable Information Data Segment: Variable Information Length exactly at its documented range minimum (001-999) is accepted ([test case line 247](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L247)) |
| **Test data** | **step 1: [TD-TC-009979.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009979.json)** |
| **Where is the issue** | step 1, [TD-TC-009979.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009979.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | `000` |
| **Expected** | 000 |
| **What is the issue** | '000' has entry mode '00', which does not fit the EMV_CONTACT scenario (expected 05). |

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009980](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L248) | BRDE_TS10_TC23 | Variable Information Data Segment: Variable Information Length exactly at its documented range maximum (001-999) is accepted |

</details>

<a id="p18"></a>

### 18. Nonfuel Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_58 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-009771** (BRDE_TS1_TC75) - Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted ([test case line 39](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L39)) |
| **Test data** | **step 1: [TD-TC-009771.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json)** |
| **Where is the issue** | step 1, [TD-TC-009771.json line 19](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json#L19) → Standard Message Data Segment (Segment 100) → `NonfuelAmount` - this is Element 58 of ATL105 |
| **Actual** | `00000001` |
| **Expected** | A value that meets: Digits only, at most 7 for MasterCard (8 only for Amex): '00000001' = $0.01. |
| **What is the issue** | '00000001' is 8 characters long; the field allows at most 7. |

**The test data lines - actual, then expected** (`TD-TC-009771.json`):

```jsonc
// line 19 - actual
"NonfuelAmount": "00000001",
// expected
"NonfuelAmount": "00000001",  // D-15: A value that meets: Digits only, at most 7 for MasterCard (8 only for Amex): '00000001' = $0.01.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.386** (printed 13-53), Element 58 Nonfuel Amount (Chapter 13): "A maximum length of 7 bytes is allowed for all other card types." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=386)
- **ATL105 2026-3, PDF p.386** (printed 13-53): definition of Element 58 Nonfuel Amount (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=386)
- **Compendium p.67**: Element 58 Nonfuel Amount, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=67)

Only this test case has this defect.

<a id="p19"></a>

### 19. Test data does not meet the test case's own rule check LEG-NONFUEL-AMOUNT-MAX-LENGTH (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / X_RULE_CHECK · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-009771** (BRDE_TS1_TC75) - Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted ([test case line 39](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L39)) |
| **Test data** | **step 1: [TD-TC-009771.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json)** |
| **Where is the issue** | the test case record ([test_cases.jsonl line 39](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L39)) → `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` |
| **Actual** | `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` = `null` |
| **Expected** | Correct the test data (or the rule check) so that the assertion holds. |
| **What is the issue** | The test case asserts 'Nonfuel Amount maximum length 7 for this network (p.393: A maximum length of 7 bytes is allowed for all other card types.)' (value_length_max, expect hold), but in the test data: Nonfuel Amount '00000001' has 8 characters, maximum 7. |

**The test data lines - actual, then expected** (`TD-TC-009771.json`):

```jsonc
// line 19 - actual
"NonfuelAmount": "00000001",
// expected
"NonfuelAmount": "00000001",  // D-15: A value that meets: Digits only, at most 7 for MasterCard (8 only for Amex): '00000001' = $0.01.
```

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

Only this test case has this defect.

<a id="p20"></a>

### 20. Information Byte (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_105_44 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-009828** (BRDE_TS6_TC9) - Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted ([test case line 96](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96)) |
| **Test data** | **step 1: [TD-TC-009828.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json)** |
| **Where is the issue** | step 1, [TD-TC-009828.json line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json#L8) → Totals Data Segment (Segment 105) → `InformationByte` - this is Element 44 of ATL105 |
| **Actual** | `A` |
| **Expected** | A value that meets: 'A' = not valid. |
| **What is the issue** | 'A' is not a valid Information Byte (?, 0 or 1). |

**The test data lines - actual, then expected** (`TD-TC-009828.json`):

```jsonc
// line 8 - actual
"InformationByte": "A",
// expected
"InformationByte": "A",  // D-15: A value that meets: 'A' = not valid.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.379** (printed 13-46), Element 44 Information Byte (Chapter 13): "0 Single-message transmission" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379)
- **ATL105 2026-3, PDF p.379** (printed 13-46): definition of Element 44 Information Byte (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379)
- **Compendium p.65**: Element 44 Information Byte, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=65)

Only this test case has this defect.

<a id="p21"></a>

### 21. Totals Date (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_105_105 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-009845** (BRDE_TS6_TC14) - Totals Data Segment: Totals Date exactly at its documented maximum length (6 bytes) is accepted ([test case line 113](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L113)) |
| **Test data** | **step 1: [TD-TC-009845.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009845.json)** |
| **Where is the issue** | step 1, [TD-TC-009845.json line 13](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009845.json#L13) → Totals Data Segment (Segment 105) → `TotalsDate` - this is Element 105 of ATL105 |
| **Actual** | `000000` |
| **Expected** | A value that meets: . |
| **What is the issue** | '000000' is neither a valid MMDDYY date nor a Totals Date code (111111-555555, 999999). |

**The test data lines - actual, then expected** (`TD-TC-009845.json`):

```jsonc
// line 13 - actual
"TotalsDate": "000000",
// expected
"TotalsDate": "000000",  // D-15: A value that meets: .
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.412** (printed 13-79), Element 105 Totals Date (Chapter 13): "Fixed length of six digits" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=412)
- **ATL105 2026-3, PDF p.412** (printed 13-79): definition of Element 105 Totals Date (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=412)
- **Compendium p.76**: Element 105 Totals Date, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=76)

Only this test case has this defect.

<a id="p22"></a>

### 22. EMV Additional Information Indicator (Element 191) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_191 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-010203** (BRDE_TS17_TC3) - EMV Request Data Segment: EMV Additional Information Indicator exactly at its documented maximum length (3 bytes) is accepted ([test case line 471](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L471)) |
| **Test data** | **step 1: [TD-TC-010203.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010203.json)** |
| **Where is the issue** | step 1, [TD-TC-010203.json line 55](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010203.json#L55) → EMV Request Data Segment (Segment 130) → `EMVAdditionalInformationIndicator` - this is Element 191 of ATL105 |
| **Actual** | `000` |
| **Expected** | 001 |
| **What is the issue** | '000' is not a listed code (001 = EMV table data). |

**The test data lines - actual, then expected** (`TD-TC-010203.json`):

```jsonc
// line 55 - actual
"EMVAdditionalInformationIndicator": "000",
// expected
"EMVAdditionalInformationIndicator": "000",  // D-15: 001
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.472** (printed 13-139), Element 191 EMV Additional Information Indicator (Chapter 13): "001 EMV table data" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=472)
- **ATL105 2026-3, PDF p.472** (printed 13-139): definition of Element 191 EMV Additional Information Indicator (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=472)
- **Compendium p.168**: Element 191 EMV Additional Information Indicator, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=168)

Only this test case has this defect.

<a id="p23"></a>

### 23. Conditional fields sent although their condition does not apply (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 6 · **Priority:** High · **Defect id:** D-02 / X_OPTIONAL_FIELD_CONDITION · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 5](Data_Element_Validation_Defect_Sheet.md#d5)

**In simple words:** Optional fields of the standard message block (Segment 100) are filled although their condition does not apply, or with a value that does not have the field's format - for example an Approval Number on a new authorization, or a value in the PIN block field that is not a PIN block.

| Example | |
|---|---|
| **Test case** | **TC-009759** (BRDE_TS1_TC77) - Standard Message Data Segment: Pump/Lane Number exactly at its documented range minimum (1-99) is accepted ([test case line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L27)) |
| **Test data** | **step 1: [TD-TC-009759.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009759.json)** |
| **Where is the issue** | step 1, [TD-TC-009759.json line 17](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009759.json#L17) → Standard Message Data Segment (Segment 100) → `PumpLaneNumber` |
| **Actual** | Pump/Lane Number '01' at a general (non-petroleum) merchant |
| **Expected** | Send conditional fields only when their condition holds. |
| **What is the issue** | Pump/Lane Number '01' at a general (non-petroleum) merchant. |

**The test data lines - actual, then expected** (`TD-TC-009759.json`):

```jsonc
// line 7 - actual
"SegmentLength": "085",
// expected
"SegmentLength": "085",  // I-01/D-02: recalculate: 070 + length of the real Terminal Identifier
// line 17 - actual
"PumpLaneNumber": "01",
// expected
"PumpLaneNumber": "",  // D-02: empty - fuel field at a non-petroleum merchant
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.222** (printed 12-8), Section 12.1 Standard Message Data Segment: "Identifies the local date and local time of the preauthorized transaction." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=222)
- **ATL105 2026-3, PDF p.220** (printed 12-6): definition of Segment 100 12.1 Standard Message Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=220)
- **ELEM-A-RULE-026** (compendium p.79): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **SEG-RULE-016** (compendium p.38): "Seg 100 Local Date and Local Time (F16, Elem 49) -> 10 bytes, local date/time of the preauthorized transaction. (p12-8)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=38)
- **SEG-RULE-013** (compendium p.38): "Seg 100 PIN transaction using DUKPT -> Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block. (p12-7)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=38)
- **ELEM-A-RULE-054** (compendium p.80): "Encrypted PIN Block Data (33) AN ≤36 = KSN (16–20) + PIN block (16); DUKPT; required for debit/EBT; not for completion; FS inserted if absent. p13-42" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)

**Note:** the AI review checked this same validator finding on TC-009765 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist DE C5: Opened the request and its sidecar. The worklist's basis rules address approval, date/time and PIN data, not prohibition of fuel data for this merchant; Element 41 describes fuel sales without establishing M01's merchant eligibility. Its independent overlength D-15 finding remains unchanged. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 5 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009760](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L28) | BRDE_TS1_TC76 | Standard Message Data Segment: Pump/Lane Number exactly at its documented range maximum (1-99) is accepted |
| [TC-009766](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L34) | BRDE_TS1_TC73 | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range maximum (1-99999999) is accepted |
| [TC-009798](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L66) | BRDE_TS1_TC8 | Standard Message Data Segment: Local Date and Local Time exactly at its documented maximum length (10 bytes) is accepted |
| [TC-010361](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L628) | BRDE_TS30_TC1 | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010410](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L677) | BRDE_TS31_TC1 | EMV Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted |

</details>

<a id="p24"></a>

### 24. Approval Number is not valid (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-02 / FIELD_5 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 5](Data_Element_Validation_Defect_Sheet.md#d5)

**In simple words:** Optional fields of the standard message block (Segment 100) are filled although their condition does not apply, or with a value that does not have the field's format - for example an Approval Number on a new authorization, or a value in the PIN block field that is not a PIN block.

| Example | |
|---|---|
| **Test case** | **TC-009794** (BRDE_TS1_TC2) - Standard Message Data Segment: Approval Number exactly at its documented maximum length (6 bytes) is accepted ([test case line 62](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L62)) |
| **Test data** | **step 1: [TD-TC-009794.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009794.json)** |
| **Where is the issue** | step 1, [TD-TC-009794.json line 23](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009794.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `AAAAAA` |
| **Expected** | A value that meets: Not sent on a purchase. |
| **What is the issue** | 'AAAAAA' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization. |

**The test data lines - actual, then expected** (`TD-TC-009794.json`):

```jsonc
// line 23 - actual
"ApprovalNumber": "AAAAAA",
// expected
"ApprovalNumber": "AAAAAA",  // D-02: A value that meets: Not sent on a purchase.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361)
- **ELEM-A-RULE-026** (compendium p.79): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **SEG-RULE-016** (compendium p.38): "Seg 100 Local Date and Local Time (F16, Elem 49) -> 10 bytes, local date/time of the preauthorized transaction. (p12-8)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=38)
- **SEG-RULE-013** (compendium p.38): "Seg 100 PIN transaction using DUKPT -> Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block. (p12-7)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=38)
- **ELEM-A-RULE-054** (compendium p.80): "Encrypted PIN Block Data (33) AN ≤36 = KSN (16–20) + PIN block (16); DUKPT; required for debit/EBT; not for completion; FS inserted if absent. p13-42" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=58)

Only this test case has this defect.

<a id="p25"></a>

### 25. Same request as another test case (difference only on the device / response side)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** Medium · **Defect id:** C-08 / X_SAME_REQUEST · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 12](Data_Element_Validation_Defect_Sheet.md#d12)

**In simple words:** Two test cases send exactly the same request (only the Sequence Number differs). Any difference between them can only come from the device or the response side.

| Example | |
|---|---|
| **Test case** | **TC-010462** (BRDE_TS34_TC7) - TransArmor Key Load Request – Message structure: Required field Terminal Identifier omitted ([test case line 729](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L729)) |
| **Test data** | **step 1: [TD-TC-010462.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010462.json)** |
| **Where is the issue** | TD-TC-010462.json vs TD-TC-010010.json |
| **Actual** | `expected 1 vs 1` |
| **Expected** | Check the difference on the device / in the response; optionally use another card. |
| **What is the issue** | Apart from the Sequence Number the message is identical to TC-010010 (all segments compared). TC-010010 expects 1; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS. |
| **AI review** | **CONFIRMED** (high): Worklist DE C9: Opened both test definitions, requests and sidecars. Omitted and empty Terminal Identifier objectives both deliver an empty string with the same remaining fields and response; the duplicate-request observation is correct, but is not a host-data defect. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

The validator reports the same finding for 86 more test cases; they were not reviewed one by one, so they are points to confirm with BUYPASS / SME in the technical sheet.

<a id="p26"></a>

### 26. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 120 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 10](Data_Element_Validation_Defect_Sheet.md#d10)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-009833** (BRDE_TS6_TC13) - Totals Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted ([test case line 101](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L101)) |
| **Test data** | step 1: [TD-TC-009833.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009833.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 101](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L101)) → `expected_response.response_code (step 1)` |
| **Actual** | `expected_response.response_code (step 1)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 5 = Approved - Totals; 6 = Approved - Totals with electronic mail retrieval pending; B = Approved - Totals with electronic mail retrieval pending and proprietary data pending; D = Approved - Totals with proprietary data pending; N = Approved - Totals with Proprietary Host Discount data pending; W = Approved - Totals with Proprietary Custom Receipt Text pending for the purchase step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "5 Approved—Totals" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "6 Approved—Totals with electronic mail retrieval pending" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "B Approved—Totals with electronic mail retrieval pending and proprietary data pending" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "D Approved—Totals with proprietary data pending" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "N Approved—Totals with Proprietary Host Discount data pending" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-009828 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist DE C7: Opened the test definition, request and sidecar. The oracle explicitly records host-state dependence; several codes alone do not establish an incorrect oracle without its host precondition. Keep this as an unresolved execution setup point. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 119 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009838](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L106) | BRDE_TS6_TC5 | Totals Data Segment: Employee Number exactly at its documented maximum length (4 bytes) is accepted |
| [TC-009842](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L110) | BRDE_TS6_TC10 | Totals Data Segment: Password exactly at its documented maximum length (6 bytes) is accepted |
| [TC-009845](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L113) | BRDE_TS6_TC14 | Totals Data Segment: Totals Date exactly at its documented maximum length (6 bytes) is accepted |
| [TC-009852](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L120) | BRDE_TS6_TC8 | Totals Data Segment: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-009856](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L124) | BRDE_TS6_TC12 | Totals Data Segment: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-009861](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L129) | BRDE_TS6_TC6 | Totals Data Segment: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-009866](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L134) | BRDE_TS6_TC11 | Totals Data Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-009871](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L139) | BRDE_TS6_TC66 | Totals Data Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-009872](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L140) | BRDE_TS6_TC65 | Totals Data Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-009874](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L142) | BRDE_TS6_TC4 | Totals Data Segment: Currency Code exactly at its documented maximum length (3 bytes) is accepted |
| [TC-009878](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L146) | BRDE_TS6_TC7 | Totals Data Segment: Grand Total exactly at its documented maximum length (8 bytes) is accepted |
| [TC-009882](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L150) | BRDE_TS6_TC64 | Totals Data Segment: Grand Total exactly at its documented range minimum (00000000-99999999) is accepted |
| [TC-009883](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L151) | BRDE_TS6_TC63 | Totals Data Segment: Grand Total exactly at its documented range maximum (00000000-99999999) is accepted |
| [TC-009885](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L153) | BRDE_TS6_TC1 | Totals Data Segment: Card Label exactly at its documented maximum length (4 bytes) is accepted |
| [TC-009891](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L159) | BRDE_TS6_TC3 | Totals Data Segment: Card Type Total Count exactly at its documented maximum length (5 bytes) is accepted |
| [TC-009896](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L164) | BRDE_TS6_TC62 | Totals Data Segment: Card Type Total Count exactly at its documented range minimum (00001-99999) is accepted |
| [TC-009897](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L165) | BRDE_TS6_TC61 | Totals Data Segment: Card Type Total Count exactly at its documented range maximum (00001-99999) is accepted |
| [TC-009899](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L167) | BRDE_TS6_TC2 | Totals Data Segment: Card Type Total Amount exactly at its documented maximum length (8 bytes) is accepted |
| [TC-009903](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L171) | BRDE_TS6_TC60 | Totals Data Segment: Card Type Total Amount exactly at its documented range minimum (00000000-99999999) is accepted |
| [TC-009904](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L172) | BRDE_TS6_TC59 | Totals Data Segment: Card Type Total Amount exactly at its documented range maximum (00000000-99999999) is accepted |
| [TC-009909](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L177) | BRDE_TS8_TC5 | Electronic Mail Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted |
| [TC-009914](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L182) | BRDE_TS8_TC9 | Electronic Mail Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-009921](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L189) | BRDE_TS8_TC1 | Electronic Mail Data Segment: Block Number exactly at its documented maximum length (3 bytes) is accepted |
| [TC-009927](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L195) | BRDE_TS8_TC2 | Electronic Mail Data Segment: Employee Number exactly at its documented maximum length (4 bytes) is accepted |
| [TC-009931](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L199) | BRDE_TS8_TC7 | Electronic Mail Data Segment: Password exactly at its documented maximum length (6 bytes) is accepted |
| [TC-009934](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L202) | BRDE_TS8_TC8 | Electronic Mail Data Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-009939](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L207) | BRDE_TS8_TC45 | Electronic Mail Data Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-009940](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L208) | BRDE_TS8_TC44 | Electronic Mail Data Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-009942](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L210) | BRDE_TS8_TC6 | Electronic Mail Data Segment: Local Time exactly at its documented maximum length (4 bytes) is accepted |
| [TC-009947](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L215) | BRDE_TS8_TC3 | Electronic Mail Data Segment: Extract Date exactly at its documented maximum length (6 bytes) is accepted |
| [TC-009952](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L220) | BRDE_TS8_TC4 | Electronic Mail Data Segment: Extract Time exactly at its documented maximum length (4 bytes) is accepted |
| [TC-009957](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L225) | BRDE_TS8_TC10 | Electronic Mail Data Segment: Text Data Length exactly at its documented maximum length (3 bytes) is accepted |
| [TC-009961](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L229) | BRDE_TS8_TC47 | Electronic Mail Data Segment: Text Data Length exactly at its documented range minimum (001-750) is accepted |
| [TC-009962](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L230) | BRDE_TS8_TC46 | Electronic Mail Data Segment: Text Data Length exactly at its documented range maximum (001-750) is accepted |
| [TC-009964](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L232) | BRDE_TS8_TC11 | Electronic Mail Data Segment: Text Data exactly at its documented maximum length (150 bytes) is accepted |
| [TC-010000](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L268) | BRDE_TS13_TC4 | TransArmor Load Data Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-010005](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L273) | BRDE_TS13_TC27 | TransArmor Load Data Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-010006](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L274) | BRDE_TS13_TC26 | TransArmor Load Data Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-010008](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L276) | BRDE_TS13_TC6 | TransArmor Load Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010013](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L281) | BRDE_TS13_TC2 | TransArmor Load Data Segment: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010017](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L285) | BRDE_TS13_TC5 | TransArmor Load Data Segment: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010022](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L290) | BRDE_TS13_TC1 | TransArmor Load Data Segment: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010027](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L295) | BRDE_TS13_TC3 | TransArmor Load Data Segment: Key ID exactly at its documented maximum length (11 bytes) is accepted |
| [TC-010034](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L302) | BRDE_TS14_TC9 | Proprietary Data Load Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-010039](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L307) | BRDE_TS14_TC49 | Proprietary Data Load Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-010040](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L308) | BRDE_TS14_TC48 | Proprietary Data Load Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-010042](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L310) | BRDE_TS14_TC6 | Proprietary Data Load Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted |
| [TC-010047](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L315) | BRDE_TS14_TC10 | Proprietary Data Load Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010054](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L322) | BRDE_TS14_TC8 | Proprietary Data Load Segment: Prompt Code, Pending exactly at its documented maximum length (4 bytes) is accepted |
| [TC-010060](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L328) | BRDE_TS14_TC4 | Proprietary Data Load Segment: Device Card Table Version exactly at its documented maximum length (35 bytes) is accepted |
| [TC-010065](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L333) | BRDE_TS14_TC2 | Proprietary Data Load Segment: Card Table Load Version exactly at its documented maximum length (35 bytes) is accepted |
| [TC-010070](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L338) | BRDE_TS14_TC3 | Proprietary Data Load Segment: Card Table Type exactly at its documented maximum length (4 bytes) is accepted |
| [TC-010076](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L344) | BRDE_TS14_TC7 | Proprietary Data Load Segment: Load Control Key exactly at its documented maximum length (60 bytes) is accepted |
| [TC-010081](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L349) | BRDE_TS14_TC5 | Proprietary Data Load Segment: Host Discount Timestamp exactly at its documented maximum length (12 bytes) is accepted |
| [TC-010086](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L354) | BRDE_TS14_TC1 | Proprietary Data Load Segment: Block Number exactly at its documented maximum length (3 bytes) is accepted |
| [TC-010094](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L362) | BRDE_TS15_TC11 | Totals with Proprietary Data Load Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted |
| [TC-010099](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L367) | BRDE_TS15_TC15 | Totals with Proprietary Data Load Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010104](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L372) | BRDE_TS15_TC6 | Totals with Proprietary Data Load Data Segment: Employee Number exactly at its documented maximum length (4 bytes) is accepted |
| [TC-010108](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L376) | BRDE_TS15_TC12 | Totals with Proprietary Data Load Data Segment: Password exactly at its documented maximum length (6 bytes) is accepted |
| [TC-010111](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L379) | BRDE_TS15_TC16 | Totals with Proprietary Data Load Data Segment: Totals Date exactly at its documented maximum length (6 bytes) is accepted |
| [TC-010118](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L386) | BRDE_TS15_TC9 | Totals with Proprietary Data Load Data Segment: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010122](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L390) | BRDE_TS15_TC14 | Totals with Proprietary Data Load Data Segment: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010127](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L395) | BRDE_TS15_TC7 | Totals with Proprietary Data Load Data Segment: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010132](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L400) | BRDE_TS15_TC13 | Totals with Proprietary Data Load Data Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-010137](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L405) | BRDE_TS15_TC74 | Totals with Proprietary Data Load Data Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-010138](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L406) | BRDE_TS15_TC73 | Totals with Proprietary Data Load Data Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-010140](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L408) | BRDE_TS15_TC5 | Totals with Proprietary Data Load Data Segment: Device Card Table Version exactly at its documented maximum length (35 bytes) is accepted |
| [TC-010145](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L413) | BRDE_TS15_TC10 | Totals with Proprietary Data Load Data Segment: Host Discount Timestamp exactly at its documented maximum length (12 bytes) is accepted |
| [TC-010150](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L418) | BRDE_TS15_TC4 | Totals with Proprietary Data Load Data Segment: Currency Code exactly at its documented maximum length (3 bytes) is accepted |
| [TC-010154](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L422) | BRDE_TS15_TC8 | Totals with Proprietary Data Load Data Segment: Grand Total exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010158](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L426) | BRDE_TS15_TC72 | Totals with Proprietary Data Load Data Segment: Grand Total exactly at its documented range minimum (00000000-99999999) is accepted |
| [TC-010159](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L427) | BRDE_TS15_TC71 | Totals with Proprietary Data Load Data Segment: Grand Total exactly at its documented range maximum (00000000-99999999) is accepted |
| [TC-010161](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L429) | BRDE_TS15_TC1 | Totals with Proprietary Data Load Data Segment: Card Label exactly at its documented maximum length (4 bytes) is accepted |
| [TC-010167](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L435) | BRDE_TS15_TC3 | Totals with Proprietary Data Load Data Segment: Card Type Total Count exactly at its documented maximum length (5 bytes) is accepted |
| [TC-010172](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L440) | BRDE_TS15_TC70 | Totals with Proprietary Data Load Data Segment: Card Type Total Count exactly at its documented range minimum (00001-99999) is accepted |
| [TC-010173](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L441) | BRDE_TS15_TC69 | Totals with Proprietary Data Load Data Segment: Card Type Total Count exactly at its documented range maximum (00001-99999) is accepted |
| [TC-010175](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L443) | BRDE_TS15_TC2 | Totals with Proprietary Data Load Data Segment: Card Type Total Amount exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010179](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L447) | BRDE_TS15_TC68 | Totals with Proprietary Data Load Data Segment: Card Type Total Amount exactly at its documented range minimum (00000000-99999999) is accepted |
| [TC-010180](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L448) | BRDE_TS15_TC67 | Totals with Proprietary Data Load Data Segment: Card Type Total Amount exactly at its documented range maximum (00000000-99999999) is accepted |
| [TC-010240](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L508) | BRDE_TS18_TC5 | CA Public Key File Data Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-010245](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L513) | BRDE_TS18_TC33 | CA Public Key File Data Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-010246](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L514) | BRDE_TS18_TC32 | CA Public Key File Data Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-010248](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L516) | BRDE_TS18_TC7 | CA Public Key File Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010253](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L521) | BRDE_TS18_TC4 | CA Public Key File Data Segment: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010257](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L525) | BRDE_TS18_TC6 | CA Public Key File Data Segment: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010262](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L530) | BRDE_TS18_TC3 | CA Public Key File Data Segment: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010267](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L535) | BRDE_TS18_TC2 | CA Public Key File Data Segment: CA Public Key File Checksum exactly at its documented maximum length (25 bytes) is accepted |
| [TC-010272](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L540) | BRDE_TS18_TC1 | CA Public Key File Data Segment: Block Number exactly at its documented maximum length (3 bytes) is accepted |
| [TC-010282](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L549) | BRDE_TS25_TC1 | Date and Time Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010288](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L555) | BRDE_TS26_TC4 | Moneris Key Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010294](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L561) | BRDE_TS26_TC3 | Moneris Key Load Request – Message fields: SPDH Header exactly at its documented maximum length (48 bytes) is accepted |
| [TC-010299](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L566) | BRDE_TS26_TC2 | Moneris Key Load Request – Message fields: Moneris Terminal Identifier exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010304](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L571) | BRDE_TS26_TC1 | Moneris Key Load Request – Message fields: Moneris Merchant ID exactly at its documented maximum length (13 bytes) is accepted |
| [TC-010310](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L577) | BRDE_TS27_TC1 | Phone Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010316](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L583) | BRDE_TS28_TC4 | Software Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010321](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L588) | BRDE_TS28_TC2 | Software Load Request – Message fields: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010325](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L592) | BRDE_TS28_TC3 | Software Load Request – Message fields: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010330](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L597) | BRDE_TS28_TC1 | Software Load Request – Message fields: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010336](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L603) | BRDE_TS29_TC4 | Table Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-010341](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L608) | BRDE_TS29_TC2 | Table Load Request – Message fields: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010345](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L612) | BRDE_TS29_TC3 | Table Load Request – Message fields: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010350](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L617) | BRDE_TS29_TC1 | Table Load Request – Message fields: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-010449](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L716) | BRDE_TS32_TC2 | Totals Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010450](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L717) | BRDE_TS32_TC1 | Totals Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010455](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L722) | BRDE_TS33_TC2 | Electronic Mail Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010456](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L723) | BRDE_TS33_TC1 | Electronic Mail Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010466](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L733) | BRDE_TS34_TC2 | TransArmor Key Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010467](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L734) | BRDE_TS34_TC1 | TransArmor Key Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010482](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L749) | BRDE_TS35_TC2 | Proprietary Data Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010483](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L750) | BRDE_TS35_TC1 | Proprietary Data Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010501](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L768) | BRDE_TS36_TC2 | Totals with Proprietary Data Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010502](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L769) | BRDE_TS36_TC1 | Totals with Proprietary Data Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010514](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L781) | BRDE_TS37_TC1 | CA Public Key File Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010520](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L786) | BRDE_TS38_TC1 | Communications Test Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010526](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L791) | BRDE_TS39_TC1 | Table Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010529](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L793) | BRDE_TS40_TC1 | Phone Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010532](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L795) | BRDE_TS41_TC1 | Date and Time Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010538](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L800) | BRDE_TS42_TC1 | Software Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010544](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L805) | BRDE_TS43_TC1 | Moneris Key Load Request – Message structure: Minimal field-inclusion profile request is accepted |

</details>

<a id="p27"></a>

### 27. The quote cited for p.408 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 559 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 15](Data_Element_Validation_Defect_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-009733** (BRDE_TS1_TC70) - Standard Message Data Segment: Segment Type differs from its fixed value '100' ([test case line 1](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L1)) |
| **Test data** | step 1: [TD-TC-009733.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009733.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 1](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L1)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = `p.408: "Segment Type: N max 3, fixed 100"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "Segment Type: N max 3, fixed 100" for p.408. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 558 test cases with the same defect (ids only - click to open)</summary>

TC-009734 (BRDE_TS1_TC21), TC-009735 (BRDE_TS1_TC7), TC-009736 (BRDE_TS1_TC35), TC-009737 (BRDE_TS1_TC48), TC-009738 (BRDE_TS1_TC68), TC-009739 (BRDE_TS1_TC29), TC-009740 (BRDE_TS1_TC14), TC-009741 (BRDE_TS1_TC43), TC-009742 (BRDE_TS1_TC64), TC-009743 (BRDE_TS1_TC25), TC-009744 (BRDE_TS1_TC39), TC-009745 (BRDE_TS1_TC56), TC-009746 (BRDE_TS1_TC15), TC-009747 (BRDE_TS1_TC1), TC-009748 (BRDE_TS1_TC44), TC-009749 (BRDE_TS1_TC17), TC-009750 (BRDE_TS1_TC3), TC-009751 (BRDE_TS1_TC31), TC-009752 (BRDE_TS1_TC19), TC-009753 (BRDE_TS1_TC5), TC-009754 (BRDE_TS1_TC33), TC-009755 (BRDE_TS1_TC26), TC-009756 (BRDE_TS1_TC11), TC-009757 (BRDE_TS1_TC40), TC-009761 (BRDE_TS1_TC20), TC-009762 (BRDE_TS1_TC6), TC-009763 (BRDE_TS1_TC34), TC-009767 (BRDE_TS1_TC23), TC-009768 (BRDE_TS1_TC9), TC-009769 (BRDE_TS1_TC37), TC-009772 (BRDE_TS1_TC28), TC-009773 (BRDE_TS1_TC13), TC-009774 (BRDE_TS1_TC42), TC-009779 (BRDE_TS1_TC18), TC-009780 (BRDE_TS1_TC4), TC-009781 (BRDE_TS1_TC32), TC-009785 (BRDE_TS1_TC27), TC-009786 (BRDE_TS1_TC12), TC-009787 (BRDE_TS1_TC41), TC-009788 (BRDE_TS1_TC60), TC-009793 (BRDE_TS1_TC16), TC-009794 (BRDE_TS1_TC2), TC-009795 (BRDE_TS1_TC30), TC-009797 (BRDE_TS1_TC22), TC-009798 (BRDE_TS1_TC8), TC-009799 (BRDE_TS1_TC36), TC-009800 (BRDE_TS1_TC24), TC-009801 (BRDE_TS1_TC10), TC-009802 (BRDE_TS1_TC38), TC-009803 (BRDE_TS1_TC52), TC-009804 (BRDE_TS1_TC69), TC-009808 (BRDE_TS1_TC49), TC-009809 (BRDE_TS1_TC51), TC-009810 (BRDE_TS1_TC50), TC-009811 (BRDE_TS1_TC65), TC-009812 (BRDE_TS1_TC67), TC-009813 (BRDE_TS1_TC66), TC-009814 (BRDE_TS1_TC57), TC-009815 (BRDE_TS1_TC59), TC-009816 (BRDE_TS1_TC58), TC-009817 (BRDE_TS1_TC45), TC-009818 (BRDE_TS1_TC47), TC-009819 (BRDE_TS1_TC46), TC-009820 (BRDE_TS1_TC61), TC-009821 (BRDE_TS1_TC63), TC-009822 (BRDE_TS1_TC62), TC-009823 (BRDE_TS1_TC53), TC-009824 (BRDE_TS1_TC55), TC-009825 (BRDE_TS1_TC54), TC-009826 (BRDE_TS6_TC58), TC-009827 (BRDE_TS6_TC23), TC-009828 (BRDE_TS6_TC9), TC-009829 (BRDE_TS6_TC37), TC-009830 (BRDE_TS6_TC49), TC-009831 (BRDE_TS6_TC55), TC-009832 (BRDE_TS6_TC27), TC-009833 (BRDE_TS6_TC13), TC-009834 (BRDE_TS6_TC41), TC-009835 (BRDE_TS6_TC52), TC-009837 (BRDE_TS6_TC19), TC-009838 (BRDE_TS6_TC5), TC-009839 (BRDE_TS6_TC33), TC-009841 (BRDE_TS6_TC24), TC-009842 (BRDE_TS6_TC10), TC-009843 (BRDE_TS6_TC38), TC-009844 (BRDE_TS6_TC28), TC-009845 (BRDE_TS6_TC14), TC-009846 (BRDE_TS6_TC42), TC-009847 (BRDE_TS6_TC53), TC-009848 (BRDE_TS6_TC56), TC-009851 (BRDE_TS6_TC22), TC-009852 (BRDE_TS6_TC8), TC-009853 (BRDE_TS6_TC36), TC-009854 (BRDE_TS6_TC48), TC-009855 (BRDE_TS6_TC26), TC-009856 (BRDE_TS6_TC12), TC-009857 (BRDE_TS6_TC40), TC-009858 (BRDE_TS6_TC51), TC-009860 (BRDE_TS6_TC20), TC-009861 (BRDE_TS6_TC6), TC-009862 (BRDE_TS6_TC34), TC-009863 (BRDE_TS6_TC46), TC-009865 (BRDE_TS6_TC25), TC-009866 (BRDE_TS6_TC11), TC-009867 (BRDE_TS6_TC39), TC-009868 (BRDE_TS6_TC50), TC-009873 (BRDE_TS6_TC18), TC-009874 (BRDE_TS6_TC4), TC-009875 (BRDE_TS6_TC32), TC-009877 (BRDE_TS6_TC21), TC-009878 (BRDE_TS6_TC7), TC-009879 (BRDE_TS6_TC35), TC-009880 (BRDE_TS6_TC47), TC-009884 (BRDE_TS6_TC15), TC-009885 (BRDE_TS6_TC1), TC-009886 (BRDE_TS6_TC29), TC-009887 (BRDE_TS6_TC43), TC-009888 (BRDE_TS6_TC54), TC-009890 (BRDE_TS6_TC17), TC-009891 (BRDE_TS6_TC3), TC-009892 (BRDE_TS6_TC31), TC-009893 (BRDE_TS6_TC45), TC-009898 (BRDE_TS6_TC16), TC-009899 (BRDE_TS6_TC2), TC-009900 (BRDE_TS6_TC30), TC-009901 (BRDE_TS6_TC44), TC-009907 (BRDE_TS8_TC43), TC-009908 (BRDE_TS8_TC16), TC-009909 (BRDE_TS8_TC5), TC-009910 (BRDE_TS8_TC28), TC-009911 (BRDE_TS8_TC37), TC-009912 (BRDE_TS8_TC42), TC-009913 (BRDE_TS8_TC21), TC-009914 (BRDE_TS8_TC9), TC-009915 (BRDE_TS8_TC33), TC-009916 (BRDE_TS8_TC40), TC-009917 (BRDE_TS8_TC19), TC-009918 (BRDE_TS8_TC31), TC-009919 (BRDE_TS8_TC38), TC-009920 (BRDE_TS8_TC12), TC-009921 (BRDE_TS8_TC1), TC-009922 (BRDE_TS8_TC24), TC-009923 (BRDE_TS8_TC36), TC-009924 (BRDE_TS8_TC41), TC-009926 (BRDE_TS8_TC13), TC-009927 (BRDE_TS8_TC2), TC-009928 (BRDE_TS8_TC25), TC-009930 (BRDE_TS8_TC18), TC-009931 (BRDE_TS8_TC7), TC-009932 (BRDE_TS8_TC30), TC-009933 (BRDE_TS8_TC20), TC-009934 (BRDE_TS8_TC8), TC-009935 (BRDE_TS8_TC32), TC-009936 (BRDE_TS8_TC39), TC-009941 (BRDE_TS8_TC17), TC-009942 (BRDE_TS8_TC6), TC-009943 (BRDE_TS8_TC29), TC-009946 (BRDE_TS8_TC14), TC-009947 (BRDE_TS8_TC3), TC-009948 (BRDE_TS8_TC26), TC-009951 (BRDE_TS8_TC15), TC-009952 (BRDE_TS8_TC4), TC-009953 (BRDE_TS8_TC27), TC-009956 (BRDE_TS8_TC22), TC-009957 (BRDE_TS8_TC10), TC-009958 (BRDE_TS8_TC34), TC-009963 (BRDE_TS8_TC23), TC-009964 (BRDE_TS8_TC11), TC-009965 (BRDE_TS8_TC35), TC-009968 (BRDE_TS10_TC22), TC-009969 (BRDE_TS10_TC1), TC-009970 (BRDE_TS10_TC4), TC-009971 (BRDE_TS10_TC7), TC-009972 (BRDE_TS10_TC21), TC-009974 (BRDE_TS10_TC2), TC-009975 (BRDE_TS10_TC5), TC-009976 (BRDE_TS10_TC11), TC-009981 (BRDE_TS10_TC3), TC-009982 (BRDE_TS10_TC6), TC-009983 (BRDE_TS10_TC15), TC-009989 (BRDE_TS10_TC8), TC-009990 (BRDE_TS10_TC10), TC-009991 (BRDE_TS10_TC9), TC-009992 (BRDE_TS10_TC12), TC-009993 (BRDE_TS10_TC14), TC-009994 (BRDE_TS10_TC13), TC-009995 (BRDE_TS10_TC16), TC-009996 (BRDE_TS10_TC18), TC-009997 (BRDE_TS10_TC17), TC-009998 (BRDE_TS13_TC25), TC-009999 (BRDE_TS13_TC10), TC-010000 (BRDE_TS13_TC4), TC-010001 (BRDE_TS13_TC16), TC-010002 (BRDE_TS13_TC21), TC-010007 (BRDE_TS13_TC12), TC-010008 (BRDE_TS13_TC6), TC-010009 (BRDE_TS13_TC18), TC-010010 (BRDE_TS13_TC23), TC-010011 (BRDE_TS13_TC24), TC-010012 (BRDE_TS13_TC8), TC-010013 (BRDE_TS13_TC2), TC-010014 (BRDE_TS13_TC14), TC-010015 (BRDE_TS13_TC20), TC-010016 (BRDE_TS13_TC11), TC-010017 (BRDE_TS13_TC5), TC-010018 (BRDE_TS13_TC17), TC-010019 (BRDE_TS13_TC22), TC-010021 (BRDE_TS13_TC7), TC-010022 (BRDE_TS13_TC1), TC-010023 (BRDE_TS13_TC13), TC-010024 (BRDE_TS13_TC19), TC-010026 (BRDE_TS13_TC9), TC-010027 (BRDE_TS13_TC3), TC-010028 (BRDE_TS13_TC15), TC-010032 (BRDE_TS14_TC47), TC-010033 (BRDE_TS14_TC20), TC-010034 (BRDE_TS14_TC9), TC-010035 (BRDE_TS14_TC31), TC-010036 (BRDE_TS14_TC41), TC-010041 (BRDE_TS14_TC16), TC-010042 (BRDE_TS14_TC6), TC-010043 (BRDE_TS14_TC27), TC-010044 (BRDE_TS14_TC37), TC-010045 (BRDE_TS14_TC45), TC-010046 (BRDE_TS14_TC21), TC-010047 (BRDE_TS14_TC10), TC-010048 (BRDE_TS14_TC32), TC-010049 (BRDE_TS14_TC42), TC-010050 (BRDE_TS14_TC18), TC-010051 (BRDE_TS14_TC29), TC-010052 (BRDE_TS14_TC39), TC-010053 (BRDE_TS14_TC19), TC-010054 (BRDE_TS14_TC8), TC-010055 (BRDE_TS14_TC30), TC-010056 (BRDE_TS14_TC40), TC-010057 (BRDE_TS14_TC46), TC-010085 (BRDE_TS14_TC11), TC-010086 (BRDE_TS14_TC1), TC-010087 (BRDE_TS14_TC22), TC-010088 (BRDE_TS14_TC43), TC-010092 (BRDE_TS15_TC66), TC-010093 (BRDE_TS15_TC27), TC-010094 (BRDE_TS15_TC11), TC-010095 (BRDE_TS15_TC43), TC-010096 (BRDE_TS15_TC57), TC-010097 (BRDE_TS15_TC63), TC-010098 (BRDE_TS15_TC31), TC-010099 (BRDE_TS15_TC15), TC-010100 (BRDE_TS15_TC47), TC-010101 (BRDE_TS15_TC60), TC-010103 (BRDE_TS15_TC22), TC-010104 (BRDE_TS15_TC6), TC-010105 (BRDE_TS15_TC38), TC-010107 (BRDE_TS15_TC28), TC-010108 (BRDE_TS15_TC12), TC-010109 (BRDE_TS15_TC44), TC-010110 (BRDE_TS15_TC32), TC-010111 (BRDE_TS15_TC16), TC-010112 (BRDE_TS15_TC48), TC-010113 (BRDE_TS15_TC61), TC-010114 (BRDE_TS15_TC64), TC-010117 (BRDE_TS15_TC25), TC-010118 (BRDE_TS15_TC9), TC-010119 (BRDE_TS15_TC41), TC-010120 (BRDE_TS15_TC55), TC-010121 (BRDE_TS15_TC30), TC-010122 (BRDE_TS15_TC14), TC-010123 (BRDE_TS15_TC46), TC-010124 (BRDE_TS15_TC59), TC-010126 (BRDE_TS15_TC23), TC-010127 (BRDE_TS15_TC7), TC-010128 (BRDE_TS15_TC39), TC-010129 (BRDE_TS15_TC53), TC-010131 (BRDE_TS15_TC29), TC-010132 (BRDE_TS15_TC13), TC-010133 (BRDE_TS15_TC45), TC-010134 (BRDE_TS15_TC58), TC-010149 (BRDE_TS15_TC20), TC-010150 (BRDE_TS15_TC4), TC-010151 (BRDE_TS15_TC36), TC-010153 (BRDE_TS15_TC24), TC-010154 (BRDE_TS15_TC8), TC-010155 (BRDE_TS15_TC40), TC-010156 (BRDE_TS15_TC54), TC-010160 (BRDE_TS15_TC17), TC-010161 (BRDE_TS15_TC1), TC-010162 (BRDE_TS15_TC33), TC-010163 (BRDE_TS15_TC49), TC-010164 (BRDE_TS15_TC62), TC-010166 (BRDE_TS15_TC19), TC-010167 (BRDE_TS15_TC3), TC-010168 (BRDE_TS15_TC35), TC-010169 (BRDE_TS15_TC51), TC-010174 (BRDE_TS15_TC18), TC-010175 (BRDE_TS15_TC2), TC-010176 (BRDE_TS15_TC34), TC-010177 (BRDE_TS15_TC50), TC-010183 (BRDE_TS17_TC41), TC-010184 (BRDE_TS17_TC8), TC-010185 (BRDE_TS17_TC2), TC-010186 (BRDE_TS17_TC15), TC-010188 (BRDE_TS17_TC11), TC-010189 (BRDE_TS17_TC5), TC-010190 (BRDE_TS17_TC18), TC-010191 (BRDE_TS17_TC40), TC-010193 (BRDE_TS17_TC12), TC-010194 (BRDE_TS17_TC6), TC-010195 (BRDE_TS17_TC19), TC-010196 (BRDE_TS17_TC32), TC-010200 (BRDE_TS17_TC13), TC-010201 (BRDE_TS17_TC36), TC-010202 (BRDE_TS17_TC9), TC-010203 (BRDE_TS17_TC3), TC-010204 (BRDE_TS17_TC16), TC-010205 (BRDE_TS17_TC24), TC-010207 (BRDE_TS17_TC10), TC-010208 (BRDE_TS17_TC4), TC-010209 (BRDE_TS17_TC17), TC-010210 (BRDE_TS17_TC28), TC-010216 (BRDE_TS17_TC7), TC-010217 (BRDE_TS17_TC1), TC-010218 (BRDE_TS17_TC14), TC-010219 (BRDE_TS17_TC20), TC-010223 (BRDE_TS17_TC33), TC-010224 (BRDE_TS17_TC35), TC-010225 (BRDE_TS17_TC34), TC-010226 (BRDE_TS17_TC37), TC-010227 (BRDE_TS17_TC39), TC-010228 (BRDE_TS17_TC38), TC-010229 (BRDE_TS17_TC25), TC-010230 (BRDE_TS17_TC27), TC-010231 (BRDE_TS17_TC26), TC-010232 (BRDE_TS17_TC29), TC-010233 (BRDE_TS17_TC31), TC-010234 (BRDE_TS17_TC30), TC-010235 (BRDE_TS17_TC21), TC-010236 (BRDE_TS17_TC23), TC-010237 (BRDE_TS17_TC22), TC-010238 (BRDE_TS18_TC31), TC-010239 (BRDE_TS18_TC12), TC-010240 (BRDE_TS18_TC5), TC-010241 (BRDE_TS18_TC19), TC-010242 (BRDE_TS18_TC26), TC-010247 (BRDE_TS18_TC14), TC-010248 (BRDE_TS18_TC7), TC-010249 (BRDE_TS18_TC21), TC-010250 (BRDE_TS18_TC28), TC-010251 (BRDE_TS18_TC30), TC-010252 (BRDE_TS18_TC11), TC-010253 (BRDE_TS18_TC4), TC-010254 (BRDE_TS18_TC18), TC-010255 (BRDE_TS18_TC25), TC-010256 (BRDE_TS18_TC13), TC-010257 (BRDE_TS18_TC6), TC-010258 (BRDE_TS18_TC20), TC-010259 (BRDE_TS18_TC27), TC-010261 (BRDE_TS18_TC10), TC-010262 (BRDE_TS18_TC3), TC-010263 (BRDE_TS18_TC17), TC-010264 (BRDE_TS18_TC24), TC-010266 (BRDE_TS18_TC9), TC-010267 (BRDE_TS18_TC2), TC-010268 (BRDE_TS18_TC16), TC-010269 (BRDE_TS18_TC23), TC-010271 (BRDE_TS18_TC8), TC-010272 (BRDE_TS18_TC1), TC-010273 (BRDE_TS18_TC15), TC-010274 (BRDE_TS18_TC22), TC-010275 (BRDE_TS18_TC29), TC-010280 (BRDE_TS25_TC5), TC-010281 (BRDE_TS25_TC2), TC-010282 (BRDE_TS25_TC1), TC-010283 (BRDE_TS25_TC3), TC-010284 (BRDE_TS25_TC4), TC-010285 (BRDE_TS25_TC6), TC-010286 (BRDE_TS26_TC17), TC-010287 (BRDE_TS26_TC8), TC-010288 (BRDE_TS26_TC4), TC-010289 (BRDE_TS26_TC12), TC-010290 (BRDE_TS26_TC16), TC-010291 (BRDE_TS26_TC19), TC-010292 (BRDE_TS26_TC18), TC-010293 (BRDE_TS26_TC7), TC-010294 (BRDE_TS26_TC3), TC-010295 (BRDE_TS26_TC11), TC-010296 (BRDE_TS26_TC15), TC-010298 (BRDE_TS26_TC6), TC-010299 (BRDE_TS26_TC2), TC-010300 (BRDE_TS26_TC10), TC-010301 (BRDE_TS26_TC14), TC-010303 (BRDE_TS26_TC5), TC-010304 (BRDE_TS26_TC1), TC-010305 (BRDE_TS26_TC9), TC-010306 (BRDE_TS26_TC13), TC-010308 (BRDE_TS27_TC5), TC-010309 (BRDE_TS27_TC2), TC-010310 (BRDE_TS27_TC1), TC-010311 (BRDE_TS27_TC3), TC-010312 (BRDE_TS27_TC4), TC-010313 (BRDE_TS27_TC6), TC-010314 (BRDE_TS28_TC17), TC-010315 (BRDE_TS28_TC8), TC-010316 (BRDE_TS28_TC4), TC-010317 (BRDE_TS28_TC12), TC-010318 (BRDE_TS28_TC16), TC-010319 (BRDE_TS28_TC18), TC-010320 (BRDE_TS28_TC6), TC-010321 (BRDE_TS28_TC2), TC-010322 (BRDE_TS28_TC10), TC-010323 (BRDE_TS28_TC14), TC-010324 (BRDE_TS28_TC7), TC-010325 (BRDE_TS28_TC3), TC-010326 (BRDE_TS28_TC11), TC-010327 (BRDE_TS28_TC15), TC-010329 (BRDE_TS28_TC5), TC-010330 (BRDE_TS28_TC1), TC-010331 (BRDE_TS28_TC9), TC-010332 (BRDE_TS28_TC13), TC-010334 (BRDE_TS29_TC17), TC-010335 (BRDE_TS29_TC8), TC-010336 (BRDE_TS29_TC4), TC-010337 (BRDE_TS29_TC12), TC-010338 (BRDE_TS29_TC16), TC-010339 (BRDE_TS29_TC18), TC-010340 (BRDE_TS29_TC6), TC-010341 (BRDE_TS29_TC2), TC-010342 (BRDE_TS29_TC10), TC-010343 (BRDE_TS29_TC14), TC-010344 (BRDE_TS29_TC7), TC-010345 (BRDE_TS29_TC3), TC-010346 (BRDE_TS29_TC11), TC-010347 (BRDE_TS29_TC15), TC-010349 (BRDE_TS29_TC5), TC-010350 (BRDE_TS29_TC1), TC-010351 (BRDE_TS29_TC9), TC-010352 (BRDE_TS29_TC13), TC-010354 (BRDE_TS30_TC10), TC-010355 (BRDE_TS30_TC34), TC-010356 (BRDE_TS30_TC22), TC-010357 (BRDE_TS30_TC4), TC-010358 (BRDE_TS30_TC28), TC-010359 (BRDE_TS30_TC16), TC-010368 (BRDE_TS30_TC11), TC-010369 (BRDE_TS30_TC15), TC-010370 (BRDE_TS30_TC12), TC-010371 (BRDE_TS30_TC14), TC-010372 (BRDE_TS30_TC13), TC-010373 (BRDE_TS30_TC35), TC-010374 (BRDE_TS30_TC39), TC-010375 (BRDE_TS30_TC36), TC-010376 (BRDE_TS30_TC38), TC-010377 (BRDE_TS30_TC37), TC-010378 (BRDE_TS30_TC23), TC-010379 (BRDE_TS30_TC27), TC-010380 (BRDE_TS30_TC24), TC-010381 (BRDE_TS30_TC26), TC-010382 (BRDE_TS30_TC25), TC-010383 (BRDE_TS30_TC5), TC-010384 (BRDE_TS30_TC9), TC-010385 (BRDE_TS30_TC6), TC-010386 (BRDE_TS30_TC8), TC-010387 (BRDE_TS30_TC7), TC-010388 (BRDE_TS30_TC29), TC-010389 (BRDE_TS30_TC33), TC-010390 (BRDE_TS30_TC30), TC-010391 (BRDE_TS30_TC32), TC-010392 (BRDE_TS30_TC31), TC-010393 (BRDE_TS30_TC17), TC-010394 (BRDE_TS30_TC21), TC-010395 (BRDE_TS30_TC18), TC-010396 (BRDE_TS30_TC20), TC-010397 (BRDE_TS30_TC19), TC-010398 (BRDE_TS31_TC28), TC-010399 (BRDE_TS31_TC44), TC-010400 (BRDE_TS31_TC36), TC-010401 (BRDE_TS31_TC4), TC-010402 (BRDE_TS31_TC40), TC-010403 (BRDE_TS31_TC32), TC-010404 (BRDE_TS31_TC20), TC-010405 (BRDE_TS31_TC24), TC-010406 (BRDE_TS31_TC12), TC-010407 (BRDE_TS31_TC16), TC-010408 (BRDE_TS31_TC8), TC-010416 (BRDE_TS31_TC29), TC-010417 (BRDE_TS31_TC31), TC-010418 (BRDE_TS31_TC30), TC-010419 (BRDE_TS31_TC45), TC-010420 (BRDE_TS31_TC47), TC-010421 (BRDE_TS31_TC46), TC-010422 (BRDE_TS31_TC37), TC-010423 (BRDE_TS31_TC39), TC-010424 (BRDE_TS31_TC38), TC-010425 (BRDE_TS31_TC5), TC-010426 (BRDE_TS31_TC7), TC-010427 (BRDE_TS31_TC6), TC-010428 (BRDE_TS31_TC41), TC-010429 (BRDE_TS31_TC43), TC-010430 (BRDE_TS31_TC42), TC-010431 (BRDE_TS31_TC33), TC-010432 (BRDE_TS31_TC35), TC-010433 (BRDE_TS31_TC34), TC-010434 (BRDE_TS31_TC21), TC-010435 (BRDE_TS31_TC23), TC-010436 (BRDE_TS31_TC22), TC-010437 (BRDE_TS31_TC25), TC-010438 (BRDE_TS31_TC27), TC-010439 (BRDE_TS31_TC26), TC-010440 (BRDE_TS31_TC13), TC-010441 (BRDE_TS31_TC15), TC-010442 (BRDE_TS31_TC14), TC-010443 (BRDE_TS31_TC17), TC-010444 (BRDE_TS31_TC19), TC-010445 (BRDE_TS31_TC18), TC-010446 (BRDE_TS31_TC9), TC-010447 (BRDE_TS31_TC11), TC-010448 (BRDE_TS31_TC10), TC-010461 (BRDE_TS34_TC5), TC-010462 (BRDE_TS34_TC7), TC-010463 (BRDE_TS34_TC4), TC-010464 (BRDE_TS34_TC6), TC-010465 (BRDE_TS34_TC3), TC-010472 (BRDE_TS35_TC11), TC-010473 (BRDE_TS35_TC7), TC-010474 (BRDE_TS35_TC12), TC-010475 (BRDE_TS35_TC9), TC-010476 (BRDE_TS35_TC10), TC-010488 (BRDE_TS36_TC11), TC-010489 (BRDE_TS36_TC14), TC-010490 (BRDE_TS36_TC15), TC-010491 (BRDE_TS36_TC9), TC-010492 (BRDE_TS36_TC13), TC-010493 (BRDE_TS36_TC7), TC-010494 (BRDE_TS36_TC12), TC-010497 (BRDE_TS36_TC8), TC-010498 (BRDE_TS36_TC3), TC-010499 (BRDE_TS36_TC5), TC-010500 (BRDE_TS36_TC4), TC-010507 (BRDE_TS37_TC6), TC-010508 (BRDE_TS37_TC8), TC-010509 (BRDE_TS37_TC5), TC-010510 (BRDE_TS37_TC7), TC-010511 (BRDE_TS37_TC4), TC-010512 (BRDE_TS37_TC3), TC-010513 (BRDE_TS37_TC2), TC-010522 (BRDE_TS39_TC5), TC-010523 (BRDE_TS39_TC3), TC-010524 (BRDE_TS39_TC4), TC-010525 (BRDE_TS39_TC2), TC-010528 (BRDE_TS40_TC2), TC-010531 (BRDE_TS41_TC2), TC-010534 (BRDE_TS42_TC5), TC-010535 (BRDE_TS42_TC3), TC-010536 (BRDE_TS42_TC4), TC-010537 (BRDE_TS42_TC2), TC-010540 (BRDE_TS43_TC5), TC-010541 (BRDE_TS43_TC4), TC-010542 (BRDE_TS43_TC3), TC-010543 (BRDE_TS43_TC2)

</details>

<a id="p28"></a>

### 28. The quote cited for p.400 is not in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 38 · **Priority:** Low · **Defect id:** Q-01 / QUOTE_NOT_IN_SPEC · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 15](Data_Element_Validation_Defect_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-009836** (BRDE_TS6_TC57) - Totals Data Segment: Prompt Code differs from its fixed value '990' ([test case line 104](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L104)) |
| **Test data** | step 1: [TD-TC-009836.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009836.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 104](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L104)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = `p.400: "Prompt Code: AN max 4, fixed 990"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "Prompt Code: AN max 4, fixed 990" for p.400. Not found in ATL105. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 37 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-010059](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L327) | BRDE_TS14_TC14 | Proprietary Data Load Segment: Device Card Table Version one byte over its documented maximum length (35) |
| [TC-010060](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L328) | BRDE_TS14_TC4 | Proprietary Data Load Segment: Device Card Table Version exactly at its documented maximum length (35 bytes) is accepted |
| [TC-010061](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L329) | BRDE_TS14_TC25 | Proprietary Data Load Segment: Device Card Table Version contains a character outside its character type (N) |
| [TC-010062](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L330) | BRDE_TS14_TC35 | Proprietary Data Load Segment: Required field Device Card Table Version sent empty |
| [TC-010064](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L332) | BRDE_TS14_TC12 | Proprietary Data Load Segment: Card Table Load Version one byte over its documented maximum length (35) |
| [TC-010065](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L333) | BRDE_TS14_TC2 | Proprietary Data Load Segment: Card Table Load Version exactly at its documented maximum length (35 bytes) is accepted |
| [TC-010066](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L334) | BRDE_TS14_TC23 | Proprietary Data Load Segment: Card Table Load Version contains a character outside its character type (N) |
| [TC-010067](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L335) | BRDE_TS14_TC33 | Proprietary Data Load Segment: Required field Card Table Load Version sent empty |
| [TC-010069](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L337) | BRDE_TS14_TC13 | Proprietary Data Load Segment: Card Table Type one byte over its documented maximum length (4) |
| [TC-010070](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L338) | BRDE_TS14_TC3 | Proprietary Data Load Segment: Card Table Type exactly at its documented maximum length (4 bytes) is accepted |
| [TC-010071](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L339) | BRDE_TS14_TC24 | Proprietary Data Load Segment: Card Table Type contains a character outside its character type (N) |
| [TC-010072](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L340) | BRDE_TS14_TC34 | Proprietary Data Load Segment: Required field Card Table Type sent empty |
| [TC-010073](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L341) | BRDE_TS14_TC44 | Proprietary Data Load Segment: Card Table Type value not in its documented valid values |
| [TC-010075](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L343) | BRDE_TS14_TC17 | Proprietary Data Load Segment: Load Control Key one byte over its documented maximum length (60) |
| [TC-010076](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L344) | BRDE_TS14_TC7 | Proprietary Data Load Segment: Load Control Key exactly at its documented maximum length (60 bytes) is accepted |
| [TC-010077](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L345) | BRDE_TS14_TC28 | Proprietary Data Load Segment: Load Control Key contains a character outside its character type (AN) |
| [TC-010078](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L346) | BRDE_TS14_TC38 | Proprietary Data Load Segment: Required field Load Control Key sent empty |
| [TC-010080](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L348) | BRDE_TS14_TC15 | Proprietary Data Load Segment: Host Discount Timestamp one byte over its documented maximum length (12) |
| [TC-010081](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L349) | BRDE_TS14_TC5 | Proprietary Data Load Segment: Host Discount Timestamp exactly at its documented maximum length (12 bytes) is accepted |
| [TC-010082](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L350) | BRDE_TS14_TC26 | Proprietary Data Load Segment: Host Discount Timestamp contains a character outside its character type (N) |
| [TC-010083](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L351) | BRDE_TS14_TC36 | Proprietary Data Load Segment: Required field Host Discount Timestamp sent empty |
| [TC-010102](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L370) | BRDE_TS15_TC65 | Totals with Proprietary Data Load Data Segment: Prompt Code differs from its fixed value '990' |
| [TC-010139](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L407) | BRDE_TS15_TC21 | Totals with Proprietary Data Load Data Segment: Device Card Table Version one byte over its documented maximum length (35) |
| [TC-010140](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L408) | BRDE_TS15_TC5 | Totals with Proprietary Data Load Data Segment: Device Card Table Version exactly at its documented maximum length (35 bytes) is accepted |
| [TC-010141](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L409) | BRDE_TS15_TC37 | Totals with Proprietary Data Load Data Segment: Device Card Table Version contains a character outside its character type (N) |
| [TC-010142](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L410) | BRDE_TS15_TC52 | Totals with Proprietary Data Load Data Segment: Required field Device Card Table Version sent empty |
| [TC-010144](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L412) | BRDE_TS15_TC26 | Totals with Proprietary Data Load Data Segment: Host Discount Timestamp one byte over its documented maximum length (12) |
| [TC-010145](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L413) | BRDE_TS15_TC10 | Totals with Proprietary Data Load Data Segment: Host Discount Timestamp exactly at its documented maximum length (12 bytes) is accepted |
| [TC-010146](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L414) | BRDE_TS15_TC42 | Totals with Proprietary Data Load Data Segment: Host Discount Timestamp contains a character outside its character type (N) |
| [TC-010147](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L415) | BRDE_TS15_TC56 | Totals with Proprietary Data Load Data Segment: Required field Host Discount Timestamp sent empty |
| [TC-010477](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L744) | BRDE_TS35_TC5 | Proprietary Data Load Request – Message structure: Required field Device Card Table Version omitted |
| [TC-010478](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L745) | BRDE_TS35_TC3 | Proprietary Data Load Request – Message structure: Required field Card Table Load Version omitted |
| [TC-010479](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L746) | BRDE_TS35_TC4 | Proprietary Data Load Request – Message structure: Required field Card Table Type omitted |
| [TC-010480](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L747) | BRDE_TS35_TC8 | Proprietary Data Load Request – Message structure: Required field Load Control Key omitted |
| [TC-010481](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L748) | BRDE_TS35_TC6 | Proprietary Data Load Request – Message structure: Required field Host Discount Timestamp omitted |
| [TC-010495](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L762) | BRDE_TS36_TC6 | Totals with Proprietary Data Load Request – Message structure: Required field Device Card Table Version omitted |
| [TC-010496](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L763) | BRDE_TS36_TC10 | Totals with Proprietary Data Load Request – Message structure: Required field Host Discount Timestamp omitted |

</details>

<a id="p29"></a>

### 29. The citation of the rule gives no ATL105 page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 29 · **Priority:** Low · **Defect id:** Q-01 / QUOTE_NO_PAGE · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 15](Data_Element_Validation_Defect_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-010360** (BRDE_TS30_TC2) - Financial Transaction Request – Message structure: Minimal field-inclusion profile request is accepted ([test case line 627](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L627)) |
| **Test data** | step 1: [TD-TC-010360.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010360.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 627](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L627)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = `p.None: "minimal"` |
| **Expected** | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| **What is the issue** | The spec_basis entry quotes "minimal" with page = null, so it cannot be traced to ATL105. The text is a summary of the element's attributes, not an ATL105 sentence. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 28 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-010361](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L628) | BRDE_TS30_TC1 | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010366](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L633) | BRDE_TS30_TC40 | Financial Transaction Request – Message structure: Number of Segments one more than the segments sent |
| [TC-010409](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L676) | BRDE_TS31_TC2 | EMV Financial Transaction Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010410](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L677) | BRDE_TS31_TC1 | EMV Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010414](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L681) | BRDE_TS31_TC48 | EMV Financial Transaction Request – Message structure: Number of Segments one more than the segments sent |
| [TC-010449](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L716) | BRDE_TS32_TC2 | Totals Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010450](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L717) | BRDE_TS32_TC1 | Totals Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010453](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L720) | BRDE_TS32_TC3 | Totals Request – Message structure: Number of Segments one more than the segments sent |
| [TC-010455](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L722) | BRDE_TS33_TC2 | Electronic Mail Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010456](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L723) | BRDE_TS33_TC1 | Electronic Mail Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010459](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L726) | BRDE_TS33_TC3 | Electronic Mail Request – Message structure: Number of Segments one more than the segments sent |
| [TC-010466](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L733) | BRDE_TS34_TC2 | TransArmor Key Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010467](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L734) | BRDE_TS34_TC1 | TransArmor Key Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010470](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L737) | BRDE_TS34_TC8 | TransArmor Key Load Request – Message structure: Number of Segments one more than the segments sent |
| [TC-010482](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L749) | BRDE_TS35_TC2 | Proprietary Data Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010483](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L750) | BRDE_TS35_TC1 | Proprietary Data Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010486](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L753) | BRDE_TS35_TC13 | Proprietary Data Load Request – Message structure: Number of Segments one more than the segments sent |
| [TC-010501](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L768) | BRDE_TS36_TC2 | Totals with Proprietary Data Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010502](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L769) | BRDE_TS36_TC1 | Totals with Proprietary Data Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-010505](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L772) | BRDE_TS36_TC16 | Totals with Proprietary Data Load Request – Message structure: Number of Segments one more than the segments sent |
| [TC-010514](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L781) | BRDE_TS37_TC1 | CA Public Key File Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010518](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L784) | BRDE_TS37_TC9 | CA Public Key File Load Request – Message structure: Number of Segments one more than the segments sent |
| [TC-010520](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L786) | BRDE_TS38_TC1 | Communications Test Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010526](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L791) | BRDE_TS39_TC1 | Table Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010529](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L793) | BRDE_TS40_TC1 | Phone Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010532](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L795) | BRDE_TS41_TC1 | Date and Time Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010538](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L800) | BRDE_TS42_TC1 | Software Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-010544](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L805) | BRDE_TS43_TC1 | Moneris Key Load Request – Message structure: Minimal field-inclusion profile request is accepted |

</details>

<a id="p30"></a>

### 30. The citation of p.575 has no quoted text (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 22 · **Priority:** Low · **Defect id:** Q-01 / QUOTE_MISSING · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 15](Data_Element_Validation_Defect_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-010362** (BRDE_TS30_TC3) - Financial Transaction Request – Message structure: 111 Variable Information Data Segment present ([test case line 629](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L629)) |
| **Test data** | step 1: [TD-TC-010362.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010362.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 629](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L629)) → `spec_basis` |
| **Actual** | `spec_basis` = [{"rule_id": "BR-575-1", "page": 575, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}, {"rule_id": "BR-575-4", "page": 575, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}, {"rule_id": "BR-575-5", "page": 575, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}, {"rule_id": "BR-610-3", "page": 610, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}] |
| **Expected** | Add the ATL105 sentence the rule is based on. |
| **What is the issue** | The spec_basis entry gives a rule id and a page but no ATL105 text, so the basis cannot be checked word for word. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 21 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-010363](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L630) | BRDE_TS30_TC43 | Financial Transaction Request – Message structure: required Standard Message Data Segment omitted |
| [TC-010364](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L631) | BRDE_TS30_TC44 | Financial Transaction Request – Message structure: EMV Request Data Segment (from EMV Financial Transaction Request) sent |
| [TC-010365](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L632) | BRDE_TS30_TC42 | Financial Transaction Request – Message structure: Segment Type of 100 set to 130 |
| [TC-010367](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L634) | BRDE_TS30_TC41 | Financial Transaction Request – Message structure: Segment Length of 100 one more than its rendered bytes |
| [TC-010411](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L678) | BRDE_TS31_TC3 | EMV Financial Transaction Request – Message structure: 111 Variable Information Data Segment present |
| [TC-010412](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L679) | BRDE_TS31_TC51 | EMV Financial Transaction Request – Message structure: required Standard Message Data Segment omitted |
| [TC-010413](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L680) | BRDE_TS31_TC50 | EMV Financial Transaction Request – Message structure: Segment Type of 100 set to 110 |
| [TC-010415](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L682) | BRDE_TS31_TC49 | EMV Financial Transaction Request – Message structure: Segment Length of 100 one more than its rendered bytes |
| [TC-010452](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L719) | BRDE_TS32_TC5 | Totals Request – Message structure: Segment Type of 105 set to 110 |
| [TC-010454](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L721) | BRDE_TS32_TC4 | Totals Request – Message structure: Segment Length of 105 one more than its rendered bytes |
| [TC-010458](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L725) | BRDE_TS33_TC5 | Electronic Mail Request – Message structure: Segment Type of 109 set to 110 |
| [TC-010460](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L727) | BRDE_TS33_TC4 | Electronic Mail Request – Message structure: Segment Length of 109 one more than its rendered bytes |
| [TC-010484](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L751) | BRDE_TS35_TC16 | Proprietary Data Load Request – Message structure: required Proprietary Data Load Segment omitted |
| [TC-010485](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L752) | BRDE_TS35_TC15 | Proprietary Data Load Request – Message structure: Segment Type of 118 set to 110 |
| [TC-010487](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L754) | BRDE_TS35_TC14 | Proprietary Data Load Request – Message structure: Segment Length of 118 one more than its rendered bytes |
| [TC-010503](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L770) | BRDE_TS36_TC19 | Totals with Proprietary Data Load Request – Message structure: required Totals with Proprietary Data Load Data Segment omitted |
| [TC-010504](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L771) | BRDE_TS36_TC18 | Totals with Proprietary Data Load Request – Message structure: Segment Type of 119 set to 110 |
| [TC-010506](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L773) | BRDE_TS36_TC17 | Totals with Proprietary Data Load Request – Message structure: Segment Length of 119 one more than its rendered bytes |
| [TC-010516](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L782) | BRDE_TS37_TC12 | CA Public Key File Load Request – Message structure: required CA Public Key File Data Segment omitted |
| [TC-010517](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L783) | BRDE_TS37_TC11 | CA Public Key File Load Request – Message structure: Segment Type of 132 set to 110 |
| [TC-010519](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L785) | BRDE_TS37_TC10 | CA Public Key File Load Request – Message structure: Segment Length of 132 one more than its rendered bytes |

</details>

<a id="p31"></a>

### 31. Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 10 · **Priority:** Low · **Defect id:** Q-02 / CITATION_OUTDATED_PAGE · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 15](Data_Element_Validation_Defect_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-009974** (BRDE_TS10_TC2) - Variable Information Data Segment: Variable Information Length one byte over its documented maximum length (3) ([test case line 242](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L242)) |
| **Test data** | step 1: [TD-TC-009974.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009974.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 242](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L242)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step` |
| **Actual** | `request -> Variable Information Data Segment -> Variable Information (source_page), every step` = `null` |
| **Expected** | Change the cited page from 246 to 555. The data values are not affected. |
| **What is the issue** | The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-5, 2026-5 PDF p.246 (printed 12-29) does not contain it; it is on 2026-5 PDF p.555 (printed Appendix I-6). |

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.419** (printed 13-86): definition of Element 113 Variable Information (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=419)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.92**: Element 113 Variable Information, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=92)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)

<details><summary>The other 9 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009975](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L243) | BRDE_TS10_TC5 | Variable Information Data Segment: Variable Information Length contains a character outside its character type (N) |
| [TC-009976](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L244) | BRDE_TS10_TC11 | Variable Information Data Segment: Required field Variable Information Length sent empty |
| [TC-009977](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L245) | BRDE_TS10_TC26 | Variable Information Data Segment: Variable Information Length one byte under its fixed length (3) |
| [TC-009978](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L246) | BRDE_TS10_TC27 | Variable Information Data Segment: Variable Information Length one below its documented range (001-999) |
| [TC-009979](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L247) | BRDE_TS10_TC24 | Variable Information Data Segment: Variable Information Length exactly at its documented range minimum (001-999) is accepted |
| [TC-009980](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L248) | BRDE_TS10_TC23 | Variable Information Data Segment: Variable Information Length exactly at its documented range maximum (001-999) is accepted |
| [TC-009981](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L249) | BRDE_TS10_TC3 | Variable Information Data Segment: Variable Information one byte over its documented maximum length |
| [TC-009982](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L250) | BRDE_TS10_TC6 | Variable Information Data Segment: Variable Information contains a character outside its character type (AN) |
| [TC-009983](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L251) | BRDE_TS10_TC15 | Variable Information Data Segment: Required field Variable Information sent empty |

</details>

<a id="p32"></a>

### 32. The quote cited for p.419 is on a different page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** Low · **Defect id:** Q-02 / QUOTE_WRONG_PAGE · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 15](Data_Element_Validation_Defect_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-009850** (BRDE_TS6_TC79) - Totals Data Segment: Totals Date is not a valid MMDDYY value (impossible month / hour) ([test case line 118](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L118)) |
| **Test data** | step 1: [TD-TC-009850.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009850.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 118](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L118)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = `p.419: "Format: MMDDYY"` |
| **Expected** | `spec_basis[0].page` = `78` instead of `419` - the quoted text itself is right. |
| **What is the issue** | The test case quotes "Format: MMDDYY" for p.419. Found on a different page, not the cited one (p.78, p.698). |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009945](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L213) | BRDE_TS8_TC59 | Electronic Mail Data Segment: Local Time is not a valid HHMM value (impossible month / hour) |
| [TC-009950](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L218) | BRDE_TS8_TC57 | Electronic Mail Data Segment: Extract Date is not a valid MMDDYY value (impossible month / hour) |
| [TC-009955](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L223) | BRDE_TS8_TC58 | Electronic Mail Data Segment: Extract Time is not a valid HHMM value (impossible month / hour) |
| [TC-010116](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L384) | BRDE_TS15_TC89 | Totals with Proprietary Data Load Data Segment: Totals Date is not a valid MMDDYY value (impossible month / hour) |

</details>

<a id="p33"></a>

### 33. The quote cited for p.401 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** Low · **Defect id:** Q-02 / QUOTE_PAGE_DRIFT · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 15](Data_Element_Validation_Defect_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-009758** (BRDE_TS1_TC87) - Standard Message Data Segment: Pump/Lane Number one below its documented range (1-99) ([test case line 26](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L26)) |
| **Test data** | step 1: [TD-TC-009758.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009758.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 26](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L26)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = `p.401: "Valid Codes/Values: 1-99"` |
| **Expected** | Cite p.402 instead of p.401. |
| **What is the issue** | The test case quotes "Valid Codes/Values: 1-99" for p.401. Found on a neighbouring page, not the cited one (p.402). |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-009759](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L27) | BRDE_TS1_TC77 | Standard Message Data Segment: Pump/Lane Number exactly at its documented range minimum (1-99) is accepted |
| [TC-009760](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L28) | BRDE_TS1_TC76 | Standard Message Data Segment: Pump/Lane Number exactly at its documented range maximum (1-99) is accepted |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `mastercard_Credit_27_11_24:data_element_validation:20261127-171107-62a3bc` (validated 2026-11-27T17:11, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (108 test cases), 6 kinds of value awaited from the client or at run time (351 test cases), 3 findings the AI review checked and rejected (2 test cases), 797 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Data_Element_Validation_Defect_Sheet.md](Data_Element_Validation_Defect_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key mastercard_Credit_27_11_24:data_element_validation:20261127-171107-62a3bc`
