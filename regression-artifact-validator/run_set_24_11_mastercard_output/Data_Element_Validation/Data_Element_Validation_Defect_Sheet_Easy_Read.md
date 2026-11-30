# Run 24-11, data element validation part - defects explained simply

This is the easy-read version of [Data_Element_Validation_Defect_Sheet.md](Data_Element_Validation_Defect_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `run_set_24_11_mastercard`, data element validation part, 813 test cases · run key `run_set_24_11_mastercard:data_element_validation:20261125-183353-e77f1d` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**33 defects** in 809 test cases of the 813 test cases of this part · priority High 28 · Medium 2 · Low 3

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Account Number is not valid (Negative tests that break a second rule besides the one under test)](#p1) | High | TC-000990 | 3 | confirmed |
| 2 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p2) | High | TC-000984 | 33 | confirmed |
| 3 | [Information Byte is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p3) | High | TC-000976 | 1 | confirmed |
| 4 | [Conditional fields sent although their condition does not apply (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)](#p4) | High | TC-001006 | 7 | confirmed |
| 5 | [Segment 130 length is wrong (Negative tests that break a second rule besides the one under test)](#p5) | High | TC-001434 | 11 | not reviewed |
| 6 | [Card Type Total Amount (Totals) is not valid (Negative tests that break a second rule besides the one under test)](#p6) | High | TC-001125 | 8 | not reviewed |
| 7 | [Card Type Total Count (Totals) is not valid (Negative tests that break a second rule besides the one under test)](#p7) | High | TC-001125 | 7 | not reviewed |
| 8 | [Card Label (Totals) is not valid (Negative tests that break a second rule besides the one under test)](#p8) | High | TC-001131 | 7 | not reviewed |
| 9 | [Table 005 value is not valid (Negative tests that break a second rule besides the one under test)](#p9) | High | TC-001609 | 6 | not reviewed |
| 10 | [Table 005 length is wrong (Negative tests that break a second rule besides the one under test)](#p10) | High | TC-001222 | 3 | not reviewed |
| 11 | [Table 030 (POS Condition Code) is missing (Negative tests that break a second rule besides the one under test)](#p11) | High | TC-001228 | 3 | not reviewed |
| 12 | [Approval Number is not valid (Negative tests that break a second rule besides the one under test)](#p12) | High | TC-001046 | 2 | not reviewed |
| 13 | [The Credential on File indicators are missing (Negative tests that break a second rule besides the one under test)](#p13) | High | TC-001228 | 2 | not reviewed |
| 14 | [Number of Segments does not match the segments sent (Negative tests that break a second rule besides the one under test)](#p14) | High | TC-001604 | 2 | not reviewed |
| 15 | [Encrypted PIN Block Data is not a DUKPT KSN + PIN block (Negative tests that break a second rule besides the one under test)](#p15) | High | TC-001047 | 1 | not reviewed - the same finding was rejected on TC-001046 |
| 16 | [The Totals Request carries the wrong segments (Negative tests that break a second rule besides the one under test)](#p16) | High | TC-001692 | 1 | not reviewed |
| 17 | [Marked 'ready' although the terminal is a placeholder (The Terminal Identifier is a generated placeholder, yet the test cases are marked ready)](#p17) | High | TC-000982 | 3 | not reviewed - the same finding was rejected on TC-000980 |
| 18 | [Terminal Identifier is not at its documented maximum length (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p18) | High | TC-000981 | 21 | not reviewed |
| 19 | [Fuel Purchase Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p19) | High | TC-001006 | 2 | not reviewed |
| 20 | [Tax Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p20) | High | TC-001018 | 2 | not reviewed |
| 21 | [Table 005 value is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p21) | High | TC-001220 | 2 | not reviewed |
| 22 | [Nonfuel Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p22) | High | TC-001012 | 1 | not reviewed |
| 23 | [Test data does not meet the test case's own rule check LEG-NONFUEL-AMOUNT-MAX-LENGTH (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p23) | High | TC-001012 | 1 | not reviewed |
| 24 | [Information Byte (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p24) | High | TC-001069 | 1 | not reviewed |
| 25 | [Totals Date (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p25) | High | TC-001086 | 1 | not reviewed |
| 26 | [EMV Additional Information Indicator (Element 191) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)](#p26) | High | TC-001444 | 1 | not reviewed |
| 27 | [Encrypted PIN Block Data is not a DUKPT KSN + PIN block (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)](#p27) | High | TC-001602 | 2 | not reviewed - the same finding was rejected on TC-000994 |
| 28 | [Approval Number is not valid (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)](#p28) | High | TC-001035 | 1 | not reviewed |
| 29 | [Same request as another test case (difference only on the device / response side)](#p29) | Medium | TC-001703 | 1 | confirmed |
| 30 | [Expected Response Code not stated for a step, or several codes accepted](#p30) | Medium | TC-001074 | 127 | not reviewed - the same finding was sent to BUYPASS / SME on TC-001069 |
| 31 | [The citation of the rule gives no ATL105 page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p31) | Low | TC-000974 | 783 | not reviewed |
| 32 | [The citation of p.575 has no quoted text (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p32) | Low | TC-001603 | 22 | not reviewed |
| 33 | [Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p33) | Low | TC-001215 | 10 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Account Number is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-09 / FIELD_2 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-000990** (BRDE_TS1_TC17) - Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51) ([test case line 17](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17)) |
| **Test data** | **step 1: [TD-TC-000990.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json)** |
| **Where is the issue** | step 1, [TD-TC-000990.json line 14](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105 |
| **Actual** | `TOTALS REQUEST` |
| **Expected** | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| **What is the issue** | 'TOTALS REQUEST' fails the card-number check digit (Luhn). |
| **AI review** | **CONFIRMED** (high): The negative test targets Card Discretionary Block Data one byte over 51, but the request also sends the text 'TOTALS REQUEST' as Account Number, which is not a card number (the test case's own conformance note says so), so a decline cannot be attributed to the intended violation. |

**The test data lines - actual, then expected** (`TD-TC-000990.json`):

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
| [TC-000992](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L19) | BRDE_TS1_TC31 | Standard Message Data Segment: Card Discretionary Block Data contains a character outside its character type (AN) |
| [TC-001048](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L75) | BRDE_TS1_TC91 | Standard Message Data Segment: Card Discretionary Block Data of a manually entered card is not a valid MMYY expiration date (impossible month) |

</details>

<a id="p2"></a>

### 2. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 33 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 2](Data_Element_Validation_Defect_Sheet.md#d2)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-000984** (BRDE_TS1_TC25) - Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) ([test case line 11](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L11)) |
| **Test data** | **step 1: [TD-TC-000984.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json)** |
| **Where is the issue** | step 1, [TD-TC-000984.json line 12](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L12) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `1029` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '1029' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |
| **AI review** | **CONFIRMED** (high): This is an original chip-read request, not a follow-on, so Card Discretionary Block Data must carry the track data after the '='; '1029' is only an expiry, and as YYMM month 29 is invalid. The test's intended violation is the Prompt Code length. |

**The test data lines - actual, then expected** (`TD-TC-000984.json`):

```jsonc
// line 7 - actual
"SegmentLength": "073",
// expected
"SegmentLength": "073",  // D-13/I-01: recalculate: 056 + length of the track data + length of the real Terminal Identifier
// line 12 - actual
"CardDiscretionaryBlockData": "1029",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2910 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2910 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79) [AI review]: "data between sentinels split at =" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

<details><summary>The other 32 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000985](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L12) | BRDE_TS1_TC39 | Standard Message Data Segment: Prompt Code contains a character outside its character type (AN) |
| [TC-000986](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L13) | BRDE_TS1_TC56 | Standard Message Data Segment: Required field Prompt Code sent empty |
| [TC-000987](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L14) | BRDE_TS1_TC15 | Standard Message Data Segment: Account Number one byte over its documented maximum length (24) |
| [TC-000989](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L16) | BRDE_TS1_TC44 | Standard Message Data Segment: Required field Account Number sent empty |
| [TC-001055](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L82) | BRDE_TS1_TC57 | Standard Message Data Segment: Required field Prompt Code sent empty (Authorization Only) |
| [TC-001056](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L83) | BRDE_TS1_TC59 | Standard Message Data Segment: Required field Prompt Code sent empty (Merchandise Return) |
| [TC-001057](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L84) | BRDE_TS1_TC58 | Standard Message Data Segment: Required field Prompt Code sent empty (Balance Inquiry) |
| [TC-001058](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L85) | BRDE_TS1_TC45 | Standard Message Data Segment: Required field Account Number sent empty (Authorization Only) |
| [TC-001059](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L86) | BRDE_TS1_TC47 | Standard Message Data Segment: Required field Account Number sent empty (Merchandise Return) |
| [TC-001060](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L87) | BRDE_TS1_TC46 | Standard Message Data Segment: Required field Account Number sent empty (Balance Inquiry) |
| [TC-001210](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L237) | BRDE_TS10_TC1 | Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3) |
| [TC-001211](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L238) | BRDE_TS10_TC4 | Variable Information Data Segment: Variable Information Indicator contains a character outside its character type (AN) |
| [TC-001212](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L239) | BRDE_TS10_TC7 | Variable Information Data Segment: Required field Variable Information Indicator sent empty |
| [TC-001213](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L240) | BRDE_TS10_TC21 | Variable Information Data Segment: Variable Information Indicator value not in its documented valid values |
| [TC-001214](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L241) | BRDE_TS10_TC25 | Variable Information Data Segment: Variable Information Indicator one byte under its fixed length (3) |
| [TC-001224](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L251) | BRDE_TS10_TC15 | Variable Information Data Segment: Required field Variable Information sent empty |
| [TC-001597](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L624) | BRDE_TS30_TC22 | Financial Transaction Request – Message structure: Required field Prompt Code omitted |
| [TC-001598](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L625) | BRDE_TS30_TC4 | Financial Transaction Request – Message structure: Required field Account Number omitted |
| [TC-001619](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L646) | BRDE_TS30_TC23 | Financial Transaction Request – Message structure: Required field Prompt Code omitted (Authorization Only) |
| [TC-001620](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L647) | BRDE_TS30_TC27 | Financial Transaction Request – Message structure: Required field Prompt Code omitted (Merchandise Return) |
| [TC-001621](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L648) | BRDE_TS30_TC24 | Financial Transaction Request – Message structure: Required field Prompt Code omitted (Balance Inquiry) |
| [TC-001624](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L651) | BRDE_TS30_TC5 | Financial Transaction Request – Message structure: Required field Account Number omitted (Authorization Only) |
| [TC-001625](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L652) | BRDE_TS30_TC9 | Financial Transaction Request – Message structure: Required field Account Number omitted (Merchandise Return) |
| [TC-001626](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L653) | BRDE_TS30_TC6 | Financial Transaction Request – Message structure: Required field Account Number omitted (Balance Inquiry) |
| [TC-001641](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L668) | BRDE_TS31_TC36 | EMV Financial Transaction Request – Message structure: Required field Prompt Code omitted |
| [TC-001642](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L669) | BRDE_TS31_TC4 | EMV Financial Transaction Request – Message structure: Required field Account Number omitted |
| [TC-001663](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L690) | BRDE_TS31_TC37 | EMV Financial Transaction Request – Message structure: Required field Prompt Code omitted (Authorization Only) |
| [TC-001664](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L691) | BRDE_TS31_TC39 | EMV Financial Transaction Request – Message structure: Required field Prompt Code omitted (Merchandise Return) |
| [TC-001665](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L692) | BRDE_TS31_TC38 | EMV Financial Transaction Request – Message structure: Required field Prompt Code omitted (Balance Inquiry) |
| [TC-001666](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L693) | BRDE_TS31_TC5 | EMV Financial Transaction Request – Message structure: Required field Account Number omitted (Authorization Only) |
| [TC-001667](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L694) | BRDE_TS31_TC7 | EMV Financial Transaction Request – Message structure: Required field Account Number omitted (Merchandise Return) |
| [TC-001668](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L695) | BRDE_TS31_TC6 | EMV Financial Transaction Request – Message structure: Required field Account Number omitted (Balance Inquiry) |

</details>

<a id="p3"></a>

### 3. Information Byte is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_44 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-000976** (BRDE_TS1_TC7) - Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted ([test case line 3](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L3)) |
| **Test data** | **step 1: [TD-TC-000976.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json)** |
| **Where is the issue** | step 1, [TD-TC-000976.json line 8](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json#L8) → Standard Message Data Segment (Segment 100) → `InformationByte` - this is Element 44 of ATL105 |
| **Actual** | `A` |
| **Expected** | A value that meets: 1 character: 'A' = not a valid code. |
| **What is the issue** | 'A' is not a valid Information Byte (?, 0 or 1). |
| **AI review** | **CONFIRMED** (high): The positive boundary test expects approval but sends 'A', which is not a valid Information Byte. |

**The test data lines - actual, then expected** (`TD-TC-000976.json`):

```jsonc
// line 8 - actual
"InformationByte": "A",
// expected
"InformationByte": "A",  // D-15: A value that meets: 1 character: 'A' = not a valid code.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.379** (printed 13-46), Element 44 Information Byte (Chapter 13): "0 Single-message transmission" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379)
- **ATL105 2026-3, PDF p.379** (printed 13-46): definition of Element 44 Information Byte (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379)
- **ELEM-A-RULE-063** (compendium p.80) [AI review]: "? download, 0 single-message, 1 multimessage" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **ELEM-A-RULE-063** (compendium p.80): "Information Byte (44) ∈ {? download, 0 single-message, 1 multimessage (line remains open)}. p13-46" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.65**: Element 44 Information Byte, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=65)

Only this test case has this defect.

<a id="p4"></a>

### 4. Conditional fields sent although their condition does not apply (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-02 / X_OPTIONAL_FIELD_CONDITION · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 5](Data_Element_Validation_Defect_Sheet.md#d5)

**In simple words:** Optional fields of the standard message block (Segment 100) are filled although their condition does not apply, or with a value that does not have the field's format - for example an Approval Number on a new authorization, or a value in the PIN block field that is not a PIN block.

| Example | |
|---|---|
| **Test case** | **TC-001006** (BRDE_TS1_TC74) - Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted ([test case line 33](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33)) |
| **Test data** | **step 1: [TD-TC-001006.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json)** |
| **Where is the issue** | step 1, [TD-TC-001006.json line 18](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L18) → Standard Message Data Segment (Segment 100) → `FuelPurchaseAmount` |
| **Actual** | Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant |
| **Expected** | Send conditional fields only when their condition holds. |
| **What is the issue** | Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant. |
| **AI review** | **CONFIRMED** (medium): Element 41 is the total of fuel sold and is included on transactions with fuel sales; the general-retail test merchant sells no fuel, so the boundary test belongs at a petroleum merchant. The same value is also 8 bytes on a MasterCard, over the 7-byte maximum for non-Amex cards, which the validator reports separately as D-15. |

**The test data lines - actual, then expected** (`TD-TC-001006.json`):

```jsonc
// line 7 - actual
"SegmentLength": "091",
// expected
"SegmentLength": "091",  // I-01/D-02: recalculate: 070 + length of the real Terminal Identifier
// line 18 - actual
"FuelPurchaseAmount": "00000001",
// expected
"FuelPurchaseAmount": "",  // D-15: A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01.; D-02: empty - fuel field at a non-petroleum merchant
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.222** (printed 12-8), Section 12.1 Standard Message Data Segment: "Identifies the local date and local time of the preauthorized transaction." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=222)
- **ATL105 2026-3, PDF p.220** (printed 12-6): definition of Segment 100 12.1 Standard Message Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=220)
- **ELEM-A-RULE-061** (compendium p.80) [AI review]: "Fuel Purchase Amount required on any transaction with fuel sales" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **ELEM-A-RULE-061** (compendium p.80): "Fuel Purchase Amount required on any transaction with fuel sales; valid 1–99999999. p13-45" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **ELEM-A-RULE-026** (compendium p.79): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **SEG-RULE-016** (compendium p.38): "Seg 100 Local Date and Local Time (F16, Elem 49) -> 10 bytes, local date/time of the preauthorized transaction. (p12-8)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=38)
- **SEG-RULE-013** (compendium p.38): "Seg 100 PIN transaction using DUKPT -> Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block. (p12-7)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=38)

<details><summary>The other 6 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001000](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L27) | BRDE_TS1_TC77 | Standard Message Data Segment: Pump/Lane Number exactly at its documented range minimum (1-99) is accepted |
| [TC-001001](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L28) | BRDE_TS1_TC76 | Standard Message Data Segment: Pump/Lane Number exactly at its documented range maximum (1-99) is accepted |
| [TC-001007](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L34) | BRDE_TS1_TC73 | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range maximum (1-99999999) is accepted |
| [TC-001039](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L66) | BRDE_TS1_TC8 | Standard Message Data Segment: Local Date and Local Time exactly at its documented maximum length (10 bytes) is accepted |
| [TC-001602](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L629) | BRDE_TS30_TC1 | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001651](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L678) | BRDE_TS31_TC1 | EMV Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted |

</details>

<a id="p5"></a>

### 5. Segment 130 length is wrong (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 11 · **Priority:** High · **Defect id:** D-09 / SEG130_LENGTH · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001434** (BRDE_TS17_TC12) - EMV Request Data Segment: EMV Chip Data Length one byte over its documented maximum length (3) ([test case line 461](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L461)) |
| **Test data** | **step 1: [TD-TC-001434.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001434.json)** |
| **Where is the issue** | step 1, [TD-TC-001434.json line 7](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001434.json#L7) → EMV Request Data Segment (Segment 130) → `SegmentLength` - this is Element 84 of ATL105 |
| **Actual** | `0058` |
| **Expected** | 0205 |
| **What is the issue** | '0058' is declared, but the segment adds up to 0205. |

**The test data lines - actual, then expected** (`TD-TC-001434.json`):

```jsonc
// line 7 - actual
"SegmentLength": "083",
// expected
"SegmentLength": "083",  // D-09: 0205; I-01: recalculate: 070 + length of the real Terminal Identifier
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.267** (printed 12-53), Section 12.20 EMV Request Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=267)
- **ATL105 2026-3, PDF p.267** (printed 12-53), Section 12.20 EMV Request Data Segment: "A Field Separator follows the final EMV Additional Information Section." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=267)
- **ATL105 2026-3, PDF p.399** (printed 13-66): definition of Element 84 Segment Length (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=399)
- **Compendium p.71**: Element 84 Segment Length, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=71)

<details><summary>The other 10 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001436](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L463) | BRDE_TS17_TC19 | EMV Request Data Segment: EMV Chip Data Length contains a character outside its character type (N) |
| [TC-001437](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L464) | BRDE_TS17_TC32 | EMV Request Data Segment: Required field EMV Chip Data Length sent empty |
| [TC-001438](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L465) | BRDE_TS17_TC50 | EMV Request Data Segment: EMV Chip Data Length one byte under its fixed length (3) |
| [TC-001464](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L491) | BRDE_TS17_TC33 | EMV Request Data Segment: Required field EMV Chip Data Length sent empty (Authorization Only) |
| [TC-001465](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L492) | BRDE_TS17_TC35 | EMV Request Data Segment: Required field EMV Chip Data Length sent empty (Merchandise Return) |
| [TC-001466](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L493) | BRDE_TS17_TC34 | EMV Request Data Segment: Required field EMV Chip Data Length sent empty (Balance Inquiry) |
| [TC-001645](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L672) | BRDE_TS31_TC20 | EMV Financial Transaction Request – Message structure: Required field EMV Chip Data Length omitted |
| [TC-001675](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L702) | BRDE_TS31_TC21 | EMV Financial Transaction Request – Message structure: Required field EMV Chip Data Length omitted (Authorization Only) |
| [TC-001676](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L703) | BRDE_TS31_TC23 | EMV Financial Transaction Request – Message structure: Required field EMV Chip Data Length omitted (Merchandise Return) |
| [TC-001677](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L704) | BRDE_TS31_TC22 | EMV Financial Transaction Request – Message structure: Required field EMV Chip Data Length omitted (Balance Inquiry) |

</details>

<a id="p6"></a>

### 6. Card Type Total Amount (Totals) is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 8 · **Priority:** High · **Defect id:** D-09 / FIELD_105_15 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001125** (BRDE_TS6_TC15) - Totals Data Segment: Card Label one byte over its documented maximum length (4) ([test case line 152](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L152)) |
| **Test data** | **step 1: [TD-TC-001125.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json)** |
| **Where is the issue** | step 1, [TD-TC-001125.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L5) → Totals Data Segment (Segment 105) → `CardTypeTotalAmount` - this is Element 15 of ATL105 |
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
| [TC-001127](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L154) | BRDE_TS6_TC29 | Totals Data Segment: Card Label contains a character outside its character type (AN) |
| [TC-001129](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L156) | BRDE_TS6_TC54 | Totals Data Segment: Card Label value not in its documented valid values |
| [TC-001130](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L157) | BRDE_TS6_TC67 | Totals Data Segment: Card Label one byte under its fixed length (4) |
| [TC-001131](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L158) | BRDE_TS6_TC17 | Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5) |
| [TC-001133](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L160) | BRDE_TS6_TC31 | Totals Data Segment: Card Type Total Count contains a character outside its character type (N) |
| [TC-001135](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L162) | BRDE_TS6_TC69 | Totals Data Segment: Card Type Total Count one byte under its fixed length (5) |
| [TC-001136](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L163) | BRDE_TS6_TC77 | Totals Data Segment: Card Type Total Count one below its documented range (00001-99999) |

</details>

<a id="p7"></a>

### 7. Card Type Total Count (Totals) is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-09 / FIELD_105_16 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001125** (BRDE_TS6_TC15) - Totals Data Segment: Card Label one byte over its documented maximum length (4) ([test case line 152](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L152)) |
| **Test data** | **step 1: [TD-TC-001125.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json)** |
| **Where is the issue** | step 1, [TD-TC-001125.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L5) → Totals Data Segment (Segment 105) → `CardTypeTotalCount` - this is Element 16 of ATL105 |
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
| [TC-001127](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L154) | BRDE_TS6_TC29 | Totals Data Segment: Card Label contains a character outside its character type (AN) |
| [TC-001129](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L156) | BRDE_TS6_TC54 | Totals Data Segment: Card Label value not in its documented valid values |
| [TC-001130](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L157) | BRDE_TS6_TC67 | Totals Data Segment: Card Label one byte under its fixed length (4) |
| [TC-001139](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L166) | BRDE_TS6_TC16 | Totals Data Segment: Card Type Total Amount one byte over its documented maximum length (8) |
| [TC-001141](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L168) | BRDE_TS6_TC30 | Totals Data Segment: Card Type Total Amount contains a character outside its character type (N) |
| [TC-001143](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L170) | BRDE_TS6_TC68 | Totals Data Segment: Card Type Total Amount one byte under its fixed length (8) |

</details>

<a id="p8"></a>

### 8. Card Label (Totals) is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-09 / FIELD_105_13 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001131** (BRDE_TS6_TC17) - Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5) ([test case line 158](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L158)) |
| **Test data** | **step 1: [TD-TC-001131.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001131.json)** |
| **Where is the issue** | step 1, [TD-TC-001131.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001131.json#L5) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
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
| [TC-001133](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L160) | BRDE_TS6_TC31 | Totals Data Segment: Card Type Total Count contains a character outside its character type (N) |
| [TC-001135](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L162) | BRDE_TS6_TC69 | Totals Data Segment: Card Type Total Count one byte under its fixed length (5) |
| [TC-001136](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L163) | BRDE_TS6_TC77 | Totals Data Segment: Card Type Total Count one below its documented range (00001-99999) |
| [TC-001139](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L166) | BRDE_TS6_TC16 | Totals Data Segment: Card Type Total Amount one byte over its documented maximum length (8) |
| [TC-001141](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L168) | BRDE_TS6_TC30 | Totals Data Segment: Card Type Total Amount contains a character outside its character type (N) |
| [TC-001143](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L170) | BRDE_TS6_TC68 | Totals Data Segment: Card Type Total Amount one byte under its fixed length (8) |

</details>

<a id="p9"></a>

### 9. Table 005 value is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 6 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001609** (BRDE_TS30_TC11) - Financial Transaction Request – Message structure: Required field Information Byte omitted (Authorization Only) ([test case line 636](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L636)) |
| **Test data** | **step 1: [TD-TC-001609.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001609.json)** |
| **Where is the issue** | step 1, [TD-TC-001609.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001609.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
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
| [TC-001614](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L641) | BRDE_TS30_TC35 | Financial Transaction Request – Message structure: Required field Terminal Identifier omitted (Authorization Only) |
| [TC-001619](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L646) | BRDE_TS30_TC23 | Financial Transaction Request – Message structure: Required field Prompt Code omitted (Authorization Only) |
| [TC-001624](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L651) | BRDE_TS30_TC5 | Financial Transaction Request – Message structure: Required field Account Number omitted (Authorization Only) |
| [TC-001629](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L656) | BRDE_TS30_TC29 | Financial Transaction Request – Message structure: Required field Sequence Number omitted (Authorization Only) |
| [TC-001634](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L661) | BRDE_TS30_TC17 | Financial Transaction Request – Message structure: Required field Partial Approval Indicator omitted (Authorization Only) |

</details>

<a id="p10"></a>

### 10. Table 005 length is wrong (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-09 / VARINFO_LENGTH · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001222** (BRDE_TS10_TC3) - Variable Information Data Segment: Variable Information one byte over its documented maximum length ([test case line 249](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L249)) |
| **Test data** | **step 1: [TD-TC-001222.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001222.json)** |
| **Where is the issue** | step 1, [TD-TC-001222.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001222.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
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
| [TC-001223](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L250) | BRDE_TS10_TC6 | Variable Information Data Segment: Variable Information contains a character outside its character type (AN) |
| [TC-001224](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L251) | BRDE_TS10_TC15 | Variable Information Data Segment: Required field Variable Information sent empty |

</details>

<a id="p11"></a>

### 11. Table 030 (POS Condition Code) is missing (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001228** (BRDE_TS10_TC19) - Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C ([test case line 255](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L255)) |
| **Test data** | **step 1: [TD-TC-001228.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json)** |
| **Where is the issue** | step 1, [TD-TC-001228.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 032, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |

**The test data lines - actual, then expected** (`TD-TC-001228.json`):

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
| [TC-001229](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L256) | BRDE_TS10_TC20 | Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C |
| [TC-001605](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L632) | BRDE_TS30_TC44 | Financial Transaction Request – Message structure: EMV Request Data Segment (from EMV Financial Transaction Request) sent |

</details>

<a id="p12"></a>

### 12. Approval Number is not valid (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / FIELD_5 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001046** (BRDE_TS1_TC93) - Standard Message Data Segment: Segment Length one more than its rendered bytes ([test case line 73](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L73)) |
| **Test data** | **step 1: [TD-TC-001046.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json)** |
| **Where is the issue** | step 1, [TD-TC-001046.json line 23](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `0CI2N6` |
| **Expected** | A value that meets: Not sent on a purchase. |
| **What is the issue** | '0CI2N6' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization. |

**The test data lines - actual, then expected** (`TD-TC-001046.json`):

```jsonc
// line 7 - actual
"SegmentLength": "140",
// expected
"SegmentLength": "140",  // N-01: different from step None ('139') on purpose - the rule this negative test breaks; keep; I-01/D-09: recalculate: 090 + length of the real Terminal Identifier
// line 16 - actual
"EncryptedPINBlockData": "OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ",
// expected
"EncryptedPINBlockData": "",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-09: empty - 'OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ' is not a DUKPT KSN + PIN block; no online PIN on this credit request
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
| [TC-001047](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L74) | BRDE_TS1_TC92 | Standard Message Data Segment: Segment Length one less than its rendered bytes |

</details>

<a id="p13"></a>

### 13. The Credential on File indicators are missing (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001228** (BRDE_TS10_TC19) - Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C ([test case line 255](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L255)) |
| **Test data** | **step 1: [TD-TC-001228.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json)** |
| **Where is the issue** | step 1, [TD-TC-001228.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 032, 031` |
| **Expected** | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-001228.json`):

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
| [TC-001229](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L256) | BRDE_TS10_TC20 | Variable Information Data Segment: Merchant Supplementary Data - Transaction Initiation Indicator (Sub Table 02): code 'X' outside its documented valid codes M/C |

</details>

<a id="p14"></a>

### 14. Number of Segments does not match the segments sent (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-09 / NUMBER_OF_SEGMENTS · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001604** (BRDE_TS30_TC43) - Financial Transaction Request – Message structure: required Standard Message Data Segment omitted ([test case line 631](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L631)) |
| **Test data** | **step 1: [TD-TC-001604.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001604.json)** |
| **Where is the issue** | step 1, [TD-TC-001604.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001604.json) → NumberofSegments - this is Element 63 of ATL105 |
| **Actual** | (empty) |
| **Expected** | 01 |
| **What is the issue** | '' is declared, but 1 segment(s) are present. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.388** (printed 13-55), Element 63 Number of Segments (Chapter 13): "Variable length of up to two digits" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=388)
- **ATL105 2026-3, PDF p.388** (printed 13-55): definition of Element 63 Number of Segments (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=388)
- **Compendium p.67**: Element 63 Number of Segments, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=67)

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001653](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L680) | BRDE_TS31_TC51 | EMV Financial Transaction Request – Message structure: required Standard Message Data Segment omitted |

</details>

<a id="p15"></a>

### 15. Encrypted PIN Block Data is not a DUKPT KSN + PIN block (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / X_PIN_BLOCK_FORMAT · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001047** (BRDE_TS1_TC92) - Standard Message Data Segment: Segment Length one less than its rendered bytes ([test case line 74](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L74)) |
| **Test data** | **step 1: [TD-TC-001047.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001047.json)** |
| **Where is the issue** | step 1, [TD-TC-001047.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001047.json#L16) → Standard Message Data Segment (Segment 100) → `EncryptedPINBlockData` - this is Element 33 of ATL105 |
| **Actual** | `OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ` |
| **Expected** | A real DUKPT KSN + PIN block, or leave it empty for credit. |
| **What is the issue** | Note: test_data_meta/TD-TC-001047.meta.json declares EncryptedPINBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Element 33 carries a 16- to 20-byte Key Serial Number plus a 16-byte PIN block (32-36 characters); 'OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ' has 36 characters. |

**The test data lines - actual, then expected** (`TD-TC-001047.json`):

```jsonc
// line 7 - actual
"SegmentLength": "138",
// expected
"SegmentLength": "138",  // N-01: different from step None ('139') on purpose - the rule this negative test breaks; keep; I-01/D-09: recalculate: 090 + length of the real Terminal Identifier
// line 16 - actual
"EncryptedPINBlockData": "OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ",
// expected
"EncryptedPINBlockData": "",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-09: empty - 'OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ' is not a DUKPT KSN + PIN block; no online PIN on this credit request
// line 23 - actual
"ApprovalNumber": "0CI2N6",
// expected
"ApprovalNumber": "0CI2N6",  // D-09: A value that meets: Not sent on a purchase.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.375** (printed 13-42), Element 33 Encrypted PIN Block Data (Chapter 13): "For DUKPT PIN encryption, this is a 16- to 20-byte Key Serial Number (KSN) plus a 16-byte PIN block." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=375)
- **ATL105 2026-3, PDF p.375** (printed 13-42): definition of Element 33 Encrypted PIN Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=375)
- **Compendium p.63**: Element 33 Encrypted PIN Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=63)

Only this test case has this defect.

<a id="p16"></a>

### 16. The Totals Request carries the wrong segments (Negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TOTALS_SEGMENTS · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 1](Data_Element_Validation_Defect_Sheet.md#d1)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-001692** (BRDE_TS32_TC6) - Totals Request – Message structure: required Totals Data Segment omitted ([test case line 719](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L719)) |
| **Test data** | **step 1: [TD-TC-001692.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001692.json)** |
| **Where is the issue** | TD-TC-001692.json |
| **Actual** | `(none)` |
| **Expected** | Send only the Totals Data Segment. |
| **What is the issue** | A Totals Request contains Data Section 1 and the Totals Data Segment (105) only. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.175** (printed 11-15), Section 11.4.1.1 Totals Request: "Note: Totals Request messages do not contain Data Section No. 2 [Standard Message Data Segment (Data Segment No. 100)]." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=175)

Only this test case has this defect.

<a id="p17"></a>

### 17. Marked 'ready' although the terminal is a placeholder (The Terminal Identifier is a generated placeholder, yet the test cases are marked ready)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** C-03 / READY_WITH_PLACEHOLDER · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 3](Data_Element_Validation_Defect_Sheet.md#d3)

**In simple words:** Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then.

| Example | |
|---|---|
| **Test case** | **TC-000982** (BRDE_TS1_TC43) - Standard Message Data Segment: Terminal Identifier contains a character outside its character type (AN) ([test case line 9](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L9)) |
| **Test data** | step 1: [TD-TC-000982.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000982.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 9](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L9)) → `status` |
| **Actual** | `status` = `ready` |
| **Expected** | `status` = `requires_review` (not `ready`) until the real Terminal Identifier is supplied. |
| **What is the issue** | The test case status is 'ready', but its Terminal Identifier is still a placeholder. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410)

**Note:** the AI review checked this same validator finding on TC-000980 and rejected it (medium confidence): The Terminal Identifier is the intended violation (one byte over 22), not a placeholder waiting for a real terminal, and the test case lists no awaiting input, so 'ready' is justified (G-08). The recorded BA/dev decision already keeps C-03 out of the BA discussion. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001073](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L100) | BRDE_TS6_TC27 | Totals Data Segment: Terminal Identifier one byte over its documented maximum length (22) |
| [TC-001075](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L102) | BRDE_TS6_TC41 | Totals Data Segment: Terminal Identifier contains a character outside its character type (AN) |

</details>

<a id="p18"></a>

### 18. Terminal Identifier is not at its documented maximum length (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 21 · **Priority:** High · **Defect id:** D-15 / X_BOUNDARY_NOT_AT_LIMIT · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-000981** (BRDE_TS1_TC14) - Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted ([test case line 8](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L8)) |
| **Test data** | **step 1: [TD-TC-000981.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json)** |
| **Where is the issue** | step 1, [TD-TC-000981.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json#L9) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105 |
| **Actual** | `JX41894821001` |
| **Expected** | A valid Terminal Identifier of exactly 22 characters, or drop the test if no such value can be approved. |
| **What is the issue** | The test is meant to send Terminal Identifier at exactly 22 characters, but 'JX41894821001' has 13, so the boundary is not tested. |

**The test data lines - actual, then expected** (`TD-TC-000981.json`):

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
| [TC-000988](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L15) | BRDE_TS1_TC1 | Standard Message Data Segment: Account Number exactly at its documented maximum length (24 bytes) is accepted |
| [TC-000991](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L18) | BRDE_TS1_TC3 | Standard Message Data Segment: Card Discretionary Block Data exactly at its documented maximum length (51 bytes) is accepted |
| [TC-000997](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L24) | BRDE_TS1_TC11 | Standard Message Data Segment: Pump/Lane Number exactly at its documented maximum length (2 bytes) is accepted |
| [TC-001003](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L30) | BRDE_TS1_TC6 | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001009](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L36) | BRDE_TS1_TC9 | Standard Message Data Segment: Nonfuel Amount exactly at its documented maximum length (7 bytes) is accepted |
| [TC-001014](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L41) | BRDE_TS1_TC13 | Standard Message Data Segment: Tax Amount exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001021](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L48) | BRDE_TS1_TC4 | Standard Message Data Segment: Cash Amount exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001074](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L101) | BRDE_TS6_TC13 | Totals Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001155](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L182) | BRDE_TS8_TC9 | Electronic Mail Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001198](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L225) | BRDE_TS8_TC10 | Electronic Mail Data Segment: Text Data Length exactly at its documented maximum length (3 bytes) is accepted |
| [TC-001249](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L276) | BRDE_TS13_TC6 | TransArmor Load Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001288](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L315) | BRDE_TS14_TC10 | Proprietary Data Load Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001340](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L367) | BRDE_TS15_TC15 | Totals with Proprietary Data Load Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001408](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L435) | BRDE_TS15_TC3 | Totals with Proprietary Data Load Data Segment: Card Type Total Count exactly at its documented maximum length (5 bytes) is accepted |
| [TC-001489](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L516) | BRDE_TS18_TC7 | CA Public Key File Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001523](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L550) | BRDE_TS25_TC1 | Date and Time Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001529](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L556) | BRDE_TS26_TC4 | Moneris Key Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001551](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L578) | BRDE_TS27_TC1 | Phone Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001557](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L584) | BRDE_TS28_TC4 | Software Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001577](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L604) | BRDE_TS29_TC4 | Table Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |

</details>

<a id="p19"></a>

### 19. Fuel Purchase Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-15 / FIELD_41 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-001006** (BRDE_TS1_TC74) - Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted ([test case line 33](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33)) |
| **Test data** | **step 1: [TD-TC-001006.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json)** |
| **Where is the issue** | step 1, [TD-TC-001006.json line 18](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L18) → Standard Message Data Segment (Segment 100) → `FuelPurchaseAmount` - this is Element 41 of ATL105 |
| **Actual** | `00000001` |
| **Expected** | A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01. |
| **What is the issue** | '00000001' is 8 characters long; the field allows at most 7. |

**The test data lines - actual, then expected** (`TD-TC-001006.json`):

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
| [TC-001007](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L34) | BRDE_TS1_TC73 | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range maximum (1-99999999) is accepted |

</details>

<a id="p20"></a>

### 20. Tax Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-15 / FIELD_99 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-001018** (BRDE_TS1_TC81) - Standard Message Data Segment: Tax Amount exactly at its documented range minimum (1-9999999) is accepted ([test case line 45](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L45)) |
| **Test data** | **step 1: [TD-TC-001018.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001018.json)** |
| **Where is the issue** | step 1, [TD-TC-001018.json line 20](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001018.json#L20) → Standard Message Data Segment (Segment 100) → `TaxAmount` - this is Element 99 of ATL105 |
| **Actual** | `00000001` |
| **Expected** | A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01. |
| **What is the issue** | '00000001' is 8 characters long; the field allows at most 7. |

**The test data lines - actual, then expected** (`TD-TC-001018.json`):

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
| [TC-001019](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L46) | BRDE_TS1_TC80 | Standard Message Data Segment: Tax Amount exactly at its documented range maximum (1-9999999) is accepted |

</details>

<a id="p21"></a>

### 21. Table 005 value is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-15 / TABLE_005 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-001220** (BRDE_TS10_TC24) - Variable Information Data Segment: Variable Information Length exactly at its documented range minimum (001-999) is accepted ([test case line 247](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L247)) |
| **Test data** | **step 1: [TD-TC-001220.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001220.json)** |
| **Where is the issue** | step 1, [TD-TC-001220.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001220.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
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
| [TC-001221](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L248) | BRDE_TS10_TC23 | Variable Information Data Segment: Variable Information Length exactly at its documented range maximum (001-999) is accepted |

</details>

<a id="p22"></a>

### 22. Nonfuel Amount is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_58 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-001012** (BRDE_TS1_TC75) - Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted ([test case line 39](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39)) |
| **Test data** | **step 1: [TD-TC-001012.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json)** |
| **Where is the issue** | step 1, [TD-TC-001012.json line 19](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json#L19) → Standard Message Data Segment (Segment 100) → `NonfuelAmount` - this is Element 58 of ATL105 |
| **Actual** | `00000001` |
| **Expected** | A value that meets: Digits only, at most 7 for MasterCard (8 only for Amex): '00000001' = $0.01. |
| **What is the issue** | '00000001' is 8 characters long; the field allows at most 7. |

**The test data lines - actual, then expected** (`TD-TC-001012.json`):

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

<a id="p23"></a>

### 23. Test data does not meet the test case's own rule check LEG-NONFUEL-AMOUNT-MAX-LENGTH (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / X_RULE_CHECK · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-001012** (BRDE_TS1_TC75) - Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted ([test case line 39](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39)) |
| **Test data** | **step 1: [TD-TC-001012.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json)** |
| **Where is the issue** | the test case record ([test_cases.jsonl line 39](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39)) → `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` |
| **Actual** | `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` = `null` |
| **Expected** | Correct the test data (or the rule check) so that the assertion holds. |
| **What is the issue** | The test case asserts 'Nonfuel Amount maximum length 7 for this network (p.393: A maximum length of 7 bytes is allowed for all other card types.)' (value_length_max, expect hold), but in the test data: Nonfuel Amount '00000001' has 8 characters, maximum 7. |

**The test data lines - actual, then expected** (`TD-TC-001012.json`):

```jsonc
// line 19 - actual
"NonfuelAmount": "00000001",
// expected
"NonfuelAmount": "00000001",  // D-15: A value that meets: Digits only, at most 7 for MasterCard (8 only for Amex): '00000001' = $0.01.
```

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

Only this test case has this defect.

<a id="p24"></a>

### 24. Information Byte (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_105_44 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-001069** (BRDE_TS6_TC9) - Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted ([test case line 96](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96)) |
| **Test data** | **step 1: [TD-TC-001069.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json)** |
| **Where is the issue** | step 1, [TD-TC-001069.json line 8](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json#L8) → Totals Data Segment (Segment 105) → `InformationByte` - this is Element 44 of ATL105 |
| **Actual** | `A` |
| **Expected** | A value that meets: 'A' = not valid. |
| **What is the issue** | 'A' is not a valid Information Byte (?, 0 or 1). |

**The test data lines - actual, then expected** (`TD-TC-001069.json`):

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

<a id="p25"></a>

### 25. Totals Date (Totals) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_105_105 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-001086** (BRDE_TS6_TC14) - Totals Data Segment: Totals Date exactly at its documented maximum length (6 bytes) is accepted ([test case line 113](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L113)) |
| **Test data** | **step 1: [TD-TC-001086.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001086.json)** |
| **Where is the issue** | step 1, [TD-TC-001086.json line 13](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001086.json#L13) → Totals Data Segment (Segment 105) → `TotalsDate` - this is Element 105 of ATL105 |
| **Actual** | `000000` |
| **Expected** | A value that meets: . |
| **What is the issue** | '000000' is neither a valid MMDDYY date nor a Totals Date code (111111-555555, 999999). |

**The test data lines - actual, then expected** (`TD-TC-001086.json`):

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

<a id="p26"></a>

### 26. EMV Additional Information Indicator (Element 191) is not valid (Positive boundary test: the value is not at the documented limit or is not a valid value)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_191 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 4](Data_Element_Validation_Defect_Sheet.md#d4)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-001444** (BRDE_TS17_TC3) - EMV Request Data Segment: EMV Additional Information Indicator exactly at its documented maximum length (3 bytes) is accepted ([test case line 471](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L471)) |
| **Test data** | **step 1: [TD-TC-001444.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001444.json)** |
| **Where is the issue** | step 1, [TD-TC-001444.json line 55](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001444.json#L55) → EMV Request Data Segment (Segment 130) → `EMVAdditionalInformationIndicator` - this is Element 191 of ATL105 |
| **Actual** | `000` |
| **Expected** | 001 |
| **What is the issue** | '000' is not a listed code (001 = EMV table data). |

**The test data lines - actual, then expected** (`TD-TC-001444.json`):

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

<a id="p27"></a>

### 27. Encrypted PIN Block Data is not a DUKPT KSN + PIN block (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** D-02 / X_PIN_BLOCK_FORMAT · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 5](Data_Element_Validation_Defect_Sheet.md#d5)

**In simple words:** Optional fields of the standard message block (Segment 100) are filled although their condition does not apply, or with a value that does not have the field's format - for example an Approval Number on a new authorization, or a value in the PIN block field that is not a PIN block.

| Example | |
|---|---|
| **Test case** | **TC-001602** (BRDE_TS30_TC1) - Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted ([test case line 629](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L629)) |
| **Test data** | **step 1: [TD-TC-001602.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json)** |
| **Where is the issue** | step 1, [TD-TC-001602.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L16) → Standard Message Data Segment (Segment 100) → `EncryptedPINBlockData` - this is Element 33 of ATL105 |
| **Actual** | `HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV` |
| **Expected** | A real DUKPT KSN + PIN block, or leave it empty for credit. |
| **What is the issue** | Note: test_data_meta/TD-TC-001602.meta.json declares EncryptedPINBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Element 33 carries a 16- to 20-byte Key Serial Number plus a 16-byte PIN block (32-36 characters); 'HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV' has 36 characters. |

**The test data lines - actual, then expected** (`TD-TC-001602.json`):

```jsonc
// line 7 - actual
"SegmentLength": "133",
// expected
"SegmentLength": "133",  // I-01/D-02: recalculate: 072 + length of the real Terminal Identifier
// line 16 - actual
"EncryptedPINBlockData": "HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV",
// expected
"EncryptedPINBlockData": "",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-02: empty - 'HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV' is not a DUKPT KSN + PIN block; no online PIN on this credit request
// line 17 - actual
"PumpLaneNumber": "1",
// expected
"PumpLaneNumber": "",  // D-02: empty - fuel field at a non-petroleum merchant
// line 18 - actual
"FuelPurchaseAmount": "1",
// expected
"FuelPurchaseAmount": "",  // D-02: empty - fuel field at a non-petroleum merchant
// line 24 - actual
"LocalDateandLocalTime": "0615251430",
// expected
"LocalDateandLocalTime": "",  // D-02: empty - Element 49 is for a preauthorized transaction; this request is not one
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.375** (printed 13-42), Element 33 Encrypted PIN Block Data (Chapter 13): "For DUKPT PIN encryption, this is a 16- to 20-byte Key Serial Number (KSN) plus a 16-byte PIN block." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=375)
- **ATL105 2026-3, PDF p.375** (printed 13-42): definition of Element 33 Encrypted PIN Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=375)
- **ELEM-A-RULE-026** (compendium p.79): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **SEG-RULE-016** (compendium p.38): "Seg 100 Local Date and Local Time (F16, Elem 49) -> 10 bytes, local date/time of the preauthorized transaction. (p12-8)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=38)
- **SEG-RULE-013** (compendium p.38): "Seg 100 PIN transaction using DUKPT -> Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block. (p12-7)" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=38)
- **ELEM-A-RULE-054** (compendium p.80): "Encrypted PIN Block Data (33) AN ≤36 = KSN (16–20) + PIN block (16); DUKPT; required for debit/EBT; not for completion; FS inserted if absent. p13-42" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.63**: Element 33 Encrypted PIN Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=63)

**Note:** the AI review checked this same validator finding on TC-000994 and rejected it (medium confidence): The test checks that a 36-byte PIN block is accepted, and the stand-in is exactly 36 characters in the element's AN layout; the real DUKPT content comes from the client's PIN device, so the format finding does not apply to the composed value. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001651](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L678) | BRDE_TS31_TC1 | EMV Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted |

</details>

<a id="p28"></a>

### 28. Approval Number is not valid (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-02 / FIELD_5 · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 5](Data_Element_Validation_Defect_Sheet.md#d5)

**In simple words:** Optional fields of the standard message block (Segment 100) are filled although their condition does not apply, or with a value that does not have the field's format - for example an Approval Number on a new authorization, or a value in the PIN block field that is not a PIN block.

| Example | |
|---|---|
| **Test case** | **TC-001035** (BRDE_TS1_TC2) - Standard Message Data Segment: Approval Number exactly at its documented maximum length (6 bytes) is accepted ([test case line 62](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L62)) |
| **Test data** | **step 1: [TD-TC-001035.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001035.json)** |
| **Where is the issue** | step 1, [TD-TC-001035.json line 23](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001035.json#L23) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105 |
| **Actual** | `AAAAAA` |
| **Expected** | A value that meets: Not sent on a purchase. |
| **What is the issue** | 'AAAAAA' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization. |

**The test data lines - actual, then expected** (`TD-TC-001035.json`):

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

<a id="p29"></a>

### 29. Same request as another test case (difference only on the device / response side)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** Medium · **Defect id:** C-08 / X_SAME_REQUEST · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 12](Data_Element_Validation_Defect_Sheet.md#d12)

**In simple words:** Two test cases send exactly the same request (only the Sequence Number differs). Any difference between them can only come from the device or the response side.

| Example | |
|---|---|
| **Test case** | **TC-001703** (BRDE_TS34_TC7) - TransArmor Key Load Request – Message structure: Required field Terminal Identifier omitted ([test case line 730](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L730)) |
| **Test data** | **step 1: [TD-TC-001703.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001703.json)** |
| **Where is the issue** | TD-TC-001703.json vs TD-TC-001251.json |
| **Actual** | `expected 1 vs 1` |
| **Expected** | Check the difference on the device / in the response; optionally use another card. |
| **What is the issue** | Apart from the Sequence Number the message is identical to TC-001251 (all segments compared). TC-001251 expects 1; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS. |
| **AI review** | **CONFIRMED** (high): 'Terminal Identifier omitted' and 'Terminal Identifier sent empty' produce the same message, so the two tests do not test different things. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

The validator reports the same finding for 93 more test cases; they were not reviewed one by one, so they are points to confirm with BUYPASS / SME in the technical sheet.

<a id="p30"></a>

### 30. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 127 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 10](Data_Element_Validation_Defect_Sheet.md#d10)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-001074** (BRDE_TS6_TC13) - Totals Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted ([test case line 101](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L101)) |
| **Test data** | step 1: [TD-TC-001074.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001074.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 101](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L101)) → `expected_response.response_code (step 1)` |
| **Actual** | `expected_response.response_code (step 1)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 5 = Approved - Totals; 6 = Approved - Totals with electronic mail retrieval pending; B = Approved - Totals with electronic mail retrieval pending and proprietary data pending; D = Approved - Totals with proprietary data pending; N = Approved - Totals with Proprietary Host Discount data pending; W = Approved - Totals with Proprietary Custom Receipt Text pending for the purchase step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "5 Approved—Totals" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "6 Approved—Totals with electronic mail retrieval pending" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "B Approved—Totals with electronic mail retrieval pending and proprietary data pending" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "D Approved—Totals with proprietary data pending" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "N Approved—Totals with Proprietary Host Discount data pending" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-001069 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Element 83 defines several approval codes for a Totals Request (5, and variants with e-mail, proprietary data, host discount or custom receipt text pending); which one the host returns depends on host-side pending data that the request does not carry, so the spec cannot fix one code. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 126 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001079](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L106) | BRDE_TS6_TC5 | Totals Data Segment: Employee Number exactly at its documented maximum length (4 bytes) is accepted |
| [TC-001083](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L110) | BRDE_TS6_TC10 | Totals Data Segment: Password exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001086](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L113) | BRDE_TS6_TC14 | Totals Data Segment: Totals Date exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001093](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L120) | BRDE_TS6_TC8 | Totals Data Segment: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001097](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L124) | BRDE_TS6_TC12 | Totals Data Segment: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001102](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L129) | BRDE_TS6_TC6 | Totals Data Segment: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001107](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L134) | BRDE_TS6_TC11 | Totals Data Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001112](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L139) | BRDE_TS6_TC66 | Totals Data Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-001113](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L140) | BRDE_TS6_TC65 | Totals Data Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-001115](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L142) | BRDE_TS6_TC4 | Totals Data Segment: Currency Code exactly at its documented maximum length (3 bytes) is accepted |
| [TC-001119](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L146) | BRDE_TS6_TC7 | Totals Data Segment: Grand Total exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001123](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L150) | BRDE_TS6_TC64 | Totals Data Segment: Grand Total exactly at its documented range minimum (00000000-99999999) is accepted |
| [TC-001124](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L151) | BRDE_TS6_TC63 | Totals Data Segment: Grand Total exactly at its documented range maximum (00000000-99999999) is accepted |
| [TC-001126](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L153) | BRDE_TS6_TC1 | Totals Data Segment: Card Label exactly at its documented maximum length (4 bytes) is accepted |
| [TC-001132](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L159) | BRDE_TS6_TC3 | Totals Data Segment: Card Type Total Count exactly at its documented maximum length (5 bytes) is accepted |
| [TC-001137](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L164) | BRDE_TS6_TC62 | Totals Data Segment: Card Type Total Count exactly at its documented range minimum (00001-99999) is accepted |
| [TC-001138](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L165) | BRDE_TS6_TC61 | Totals Data Segment: Card Type Total Count exactly at its documented range maximum (00001-99999) is accepted |
| [TC-001140](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L167) | BRDE_TS6_TC2 | Totals Data Segment: Card Type Total Amount exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001144](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L171) | BRDE_TS6_TC60 | Totals Data Segment: Card Type Total Amount exactly at its documented range minimum (00000000-99999999) is accepted |
| [TC-001145](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L172) | BRDE_TS6_TC59 | Totals Data Segment: Card Type Total Amount exactly at its documented range maximum (00000000-99999999) is accepted |
| [TC-001150](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L177) | BRDE_TS8_TC5 | Electronic Mail Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted |
| [TC-001155](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L182) | BRDE_TS8_TC9 | Electronic Mail Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001162](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L189) | BRDE_TS8_TC1 | Electronic Mail Data Segment: Block Number exactly at its documented maximum length (3 bytes) is accepted |
| [TC-001168](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L195) | BRDE_TS8_TC2 | Electronic Mail Data Segment: Employee Number exactly at its documented maximum length (4 bytes) is accepted |
| [TC-001172](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L199) | BRDE_TS8_TC7 | Electronic Mail Data Segment: Password exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001175](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L202) | BRDE_TS8_TC8 | Electronic Mail Data Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001180](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L207) | BRDE_TS8_TC45 | Electronic Mail Data Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-001181](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L208) | BRDE_TS8_TC44 | Electronic Mail Data Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-001183](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L210) | BRDE_TS8_TC6 | Electronic Mail Data Segment: Local Time exactly at its documented maximum length (4 bytes) is accepted |
| [TC-001188](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L215) | BRDE_TS8_TC3 | Electronic Mail Data Segment: Extract Date exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001193](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L220) | BRDE_TS8_TC4 | Electronic Mail Data Segment: Extract Time exactly at its documented maximum length (4 bytes) is accepted |
| [TC-001198](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L225) | BRDE_TS8_TC10 | Electronic Mail Data Segment: Text Data Length exactly at its documented maximum length (3 bytes) is accepted |
| [TC-001202](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L229) | BRDE_TS8_TC47 | Electronic Mail Data Segment: Text Data Length exactly at its documented range minimum (001-750) is accepted |
| [TC-001203](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L230) | BRDE_TS8_TC46 | Electronic Mail Data Segment: Text Data Length exactly at its documented range maximum (001-750) is accepted |
| [TC-001205](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L232) | BRDE_TS8_TC11 | Electronic Mail Data Segment: Text Data exactly at its documented maximum length (150 bytes) is accepted |
| [TC-001241](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L268) | BRDE_TS13_TC4 | TransArmor Load Data Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001246](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L273) | BRDE_TS13_TC27 | TransArmor Load Data Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-001247](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L274) | BRDE_TS13_TC26 | TransArmor Load Data Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-001249](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L276) | BRDE_TS13_TC6 | TransArmor Load Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001254](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L281) | BRDE_TS13_TC2 | TransArmor Load Data Segment: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001258](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L285) | BRDE_TS13_TC5 | TransArmor Load Data Segment: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001263](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L290) | BRDE_TS13_TC1 | TransArmor Load Data Segment: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001268](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L295) | BRDE_TS13_TC3 | TransArmor Load Data Segment: Key ID exactly at its documented maximum length (11 bytes) is accepted |
| [TC-001275](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L302) | BRDE_TS14_TC9 | Proprietary Data Load Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001280](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L307) | BRDE_TS14_TC49 | Proprietary Data Load Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-001281](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L308) | BRDE_TS14_TC48 | Proprietary Data Load Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-001283](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L310) | BRDE_TS14_TC6 | Proprietary Data Load Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted |
| [TC-001288](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L315) | BRDE_TS14_TC10 | Proprietary Data Load Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001295](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L322) | BRDE_TS14_TC8 | Proprietary Data Load Segment: Prompt Code, Pending exactly at its documented maximum length (4 bytes) is accepted |
| [TC-001301](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L328) | BRDE_TS14_TC4 | Proprietary Data Load Segment: Device Card Table Version exactly at its documented maximum length (35 bytes) is accepted |
| [TC-001306](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L333) | BRDE_TS14_TC2 | Proprietary Data Load Segment: Card Table Load Version exactly at its documented maximum length (35 bytes) is accepted |
| [TC-001311](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L338) | BRDE_TS14_TC3 | Proprietary Data Load Segment: Card Table Type exactly at its documented maximum length (4 bytes) is accepted |
| [TC-001317](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L344) | BRDE_TS14_TC7 | Proprietary Data Load Segment: Load Control Key exactly at its documented maximum length (60 bytes) is accepted |
| [TC-001322](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L349) | BRDE_TS14_TC5 | Proprietary Data Load Segment: Host Discount Timestamp exactly at its documented maximum length (12 bytes) is accepted |
| [TC-001327](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L354) | BRDE_TS14_TC1 | Proprietary Data Load Segment: Block Number exactly at its documented maximum length (3 bytes) is accepted |
| [TC-001335](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L362) | BRDE_TS15_TC11 | Totals with Proprietary Data Load Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted |
| [TC-001340](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L367) | BRDE_TS15_TC15 | Totals with Proprietary Data Load Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001345](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L372) | BRDE_TS15_TC6 | Totals with Proprietary Data Load Data Segment: Employee Number exactly at its documented maximum length (4 bytes) is accepted |
| [TC-001349](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L376) | BRDE_TS15_TC12 | Totals with Proprietary Data Load Data Segment: Password exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001352](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L379) | BRDE_TS15_TC16 | Totals with Proprietary Data Load Data Segment: Totals Date exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001359](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L386) | BRDE_TS15_TC9 | Totals with Proprietary Data Load Data Segment: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001363](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L390) | BRDE_TS15_TC14 | Totals with Proprietary Data Load Data Segment: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001368](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L395) | BRDE_TS15_TC7 | Totals with Proprietary Data Load Data Segment: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001373](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L400) | BRDE_TS15_TC13 | Totals with Proprietary Data Load Data Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001378](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L405) | BRDE_TS15_TC74 | Totals with Proprietary Data Load Data Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-001379](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L406) | BRDE_TS15_TC73 | Totals with Proprietary Data Load Data Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-001381](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L408) | BRDE_TS15_TC5 | Totals with Proprietary Data Load Data Segment: Device Card Table Version exactly at its documented maximum length (35 bytes) is accepted |
| [TC-001386](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L413) | BRDE_TS15_TC10 | Totals with Proprietary Data Load Data Segment: Host Discount Timestamp exactly at its documented maximum length (12 bytes) is accepted |
| [TC-001391](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L418) | BRDE_TS15_TC4 | Totals with Proprietary Data Load Data Segment: Currency Code exactly at its documented maximum length (3 bytes) is accepted |
| [TC-001395](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L422) | BRDE_TS15_TC8 | Totals with Proprietary Data Load Data Segment: Grand Total exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001399](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L426) | BRDE_TS15_TC72 | Totals with Proprietary Data Load Data Segment: Grand Total exactly at its documented range minimum (00000000-99999999) is accepted |
| [TC-001400](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L427) | BRDE_TS15_TC71 | Totals with Proprietary Data Load Data Segment: Grand Total exactly at its documented range maximum (00000000-99999999) is accepted |
| [TC-001402](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L429) | BRDE_TS15_TC1 | Totals with Proprietary Data Load Data Segment: Card Label exactly at its documented maximum length (4 bytes) is accepted |
| [TC-001408](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L435) | BRDE_TS15_TC3 | Totals with Proprietary Data Load Data Segment: Card Type Total Count exactly at its documented maximum length (5 bytes) is accepted |
| [TC-001413](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L440) | BRDE_TS15_TC70 | Totals with Proprietary Data Load Data Segment: Card Type Total Count exactly at its documented range minimum (00001-99999) is accepted |
| [TC-001414](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L441) | BRDE_TS15_TC69 | Totals with Proprietary Data Load Data Segment: Card Type Total Count exactly at its documented range maximum (00001-99999) is accepted |
| [TC-001416](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L443) | BRDE_TS15_TC2 | Totals with Proprietary Data Load Data Segment: Card Type Total Amount exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001420](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L447) | BRDE_TS15_TC68 | Totals with Proprietary Data Load Data Segment: Card Type Total Amount exactly at its documented range minimum (00000000-99999999) is accepted |
| [TC-001421](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L448) | BRDE_TS15_TC67 | Totals with Proprietary Data Load Data Segment: Card Type Total Amount exactly at its documented range maximum (00000000-99999999) is accepted |
| [TC-001481](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L508) | BRDE_TS18_TC5 | CA Public Key File Data Segment: Sequence Number exactly at its documented maximum length (6 bytes) is accepted |
| [TC-001486](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L513) | BRDE_TS18_TC33 | CA Public Key File Data Segment: Sequence Number exactly at its documented range minimum (000001-999999) is accepted |
| [TC-001487](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L514) | BRDE_TS18_TC32 | CA Public Key File Data Segment: Sequence Number exactly at its documented range maximum (000001-999999) is accepted |
| [TC-001489](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L516) | BRDE_TS18_TC7 | CA Public Key File Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001494](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L521) | BRDE_TS18_TC4 | CA Public Key File Data Segment: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001498](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L525) | BRDE_TS18_TC6 | CA Public Key File Data Segment: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001503](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L530) | BRDE_TS18_TC3 | CA Public Key File Data Segment: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001508](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L535) | BRDE_TS18_TC2 | CA Public Key File Data Segment: CA Public Key File Checksum exactly at its documented maximum length (25 bytes) is accepted |
| [TC-001513](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L540) | BRDE_TS18_TC1 | CA Public Key File Data Segment: Block Number exactly at its documented maximum length (3 bytes) is accepted |
| [TC-001523](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L550) | BRDE_TS25_TC1 | Date and Time Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001529](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L556) | BRDE_TS26_TC4 | Moneris Key Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001535](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L562) | BRDE_TS26_TC3 | Moneris Key Load Request – Message fields: SPDH Header exactly at its documented maximum length (48 bytes) is accepted |
| [TC-001540](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L567) | BRDE_TS26_TC2 | Moneris Key Load Request – Message fields: Moneris Terminal Identifier exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001545](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L572) | BRDE_TS26_TC1 | Moneris Key Load Request – Message fields: Moneris Merchant ID exactly at its documented maximum length (13 bytes) is accepted |
| [TC-001551](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L578) | BRDE_TS27_TC1 | Phone Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001557](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L584) | BRDE_TS28_TC4 | Software Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001562](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L589) | BRDE_TS28_TC2 | Software Load Request – Message fields: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001566](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L593) | BRDE_TS28_TC3 | Software Load Request – Message fields: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001571](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L598) | BRDE_TS28_TC1 | Software Load Request – Message fields: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001577](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L604) | BRDE_TS29_TC4 | Table Load Request – Message fields: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted |
| [TC-001582](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L609) | BRDE_TS29_TC2 | Table Load Request – Message fields: Hardware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001586](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L613) | BRDE_TS29_TC3 | Table Load Request – Message fields: Software Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001591](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L618) | BRDE_TS29_TC1 | Table Load Request – Message fields: Firmware Version exactly at its documented maximum length (8 bytes) is accepted |
| [TC-001690](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L717) | BRDE_TS32_TC2 | Totals Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001691](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L718) | BRDE_TS32_TC1 | Totals Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001696](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L723) | BRDE_TS33_TC2 | Electronic Mail Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001697](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L724) | BRDE_TS33_TC1 | Electronic Mail Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001707](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L734) | BRDE_TS34_TC2 | TransArmor Key Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001708](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L735) | BRDE_TS34_TC1 | TransArmor Key Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001723](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L750) | BRDE_TS35_TC2 | Proprietary Data Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001724](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L751) | BRDE_TS35_TC1 | Proprietary Data Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001742](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L769) | BRDE_TS36_TC2 | Totals with Proprietary Data Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001743](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L770) | BRDE_TS36_TC1 | Totals with Proprietary Data Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001755](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L782) | BRDE_TS37_TC2 | CA Public Key File Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001756](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L783) | BRDE_TS37_TC1 | CA Public Key File Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001761](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L788) | BRDE_TS38_TC2 | Communications Test Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001762](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L789) | BRDE_TS38_TC1 | Communications Test Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001767](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L794) | BRDE_TS39_TC2 | Table Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001768](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L795) | BRDE_TS39_TC1 | Table Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001770](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L797) | BRDE_TS40_TC2 | Phone Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001771](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L798) | BRDE_TS40_TC1 | Phone Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001773](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L800) | BRDE_TS41_TC2 | Date and Time Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001774](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L801) | BRDE_TS41_TC1 | Date and Time Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001779](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L806) | BRDE_TS42_TC2 | Software Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001780](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L807) | BRDE_TS42_TC1 | Software Load Request – Message structure: Maximal field-inclusion profile request is accepted |
| [TC-001785](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L812) | BRDE_TS43_TC2 | Moneris Key Load Request – Message structure: Minimal field-inclusion profile request is accepted |
| [TC-001786](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L813) | BRDE_TS43_TC1 | Moneris Key Load Request – Message structure: Maximal field-inclusion profile request is accepted |

</details>

<a id="p31"></a>

### 31. The citation of the rule gives no ATL105 page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 783 · **Priority:** Low · **Defect id:** Q-01 / QUOTE_NO_PAGE · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 15](Data_Element_Validation_Defect_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-000974** (BRDE_TS1_TC70) - Standard Message Data Segment: Segment Type differs from its fixed value '100' ([test case line 1](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L1)) |
| **Test data** | step 1: [TD-TC-000974.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000974.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 1](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L1)) → `spec_basis[0]` |
| **Actual** | `spec_basis[0]` = `p.None: "Segment Type: N max 3, fixed 100"` |
| **Expected** | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| **What is the issue** | The spec_basis entry quotes "Segment Type: N max 3, fixed 100" with page = null, so it cannot be traced to ATL105. The text is a summary of the element's attributes, not an ATL105 sentence. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

The other 782 test cases with the same defect: almost every test case of this part (783 of 813) - see `Defects_in_the_run.csv` for the full list.

<a id="p32"></a>

### 32. The citation of p.575 has no quoted text (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 22 · **Priority:** Low · **Defect id:** Q-01 / QUOTE_MISSING · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 15](Data_Element_Validation_Defect_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-001603** (BRDE_TS30_TC3) - Financial Transaction Request – Message structure: 111 Variable Information Data Segment present ([test case line 630](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L630)) |
| **Test data** | step 1: [TD-TC-001603.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001603.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 630](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L630)) → `spec_basis` |
| **Actual** | `spec_basis` = [{"rule_id": "BR-575-1", "page": 575, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}, {"rule_id": "BR-575-4", "page": 575, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}, {"rule_id": "BR-575-5", "page": 575, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}, {"rule_id": "BR-610-3", "page": 610, "source_id": "SRC-ATL105-PDF-001", "verbatim": false}] |
| **Expected** | Add the ATL105 sentence the rule is based on. |
| **What is the issue** | The spec_basis entry gives a rule id and a page but no ATL105 text, so the basis cannot be checked word for word. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 21 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001604](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L631) | BRDE_TS30_TC43 | Financial Transaction Request – Message structure: required Standard Message Data Segment omitted |
| [TC-001605](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L632) | BRDE_TS30_TC44 | Financial Transaction Request – Message structure: EMV Request Data Segment (from EMV Financial Transaction Request) sent |
| [TC-001606](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L633) | BRDE_TS30_TC42 | Financial Transaction Request – Message structure: Segment Type of 100 set to 130 |
| [TC-001608](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L635) | BRDE_TS30_TC41 | Financial Transaction Request – Message structure: Segment Length of 100 one more than its rendered bytes |
| [TC-001652](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L679) | BRDE_TS31_TC3 | EMV Financial Transaction Request – Message structure: 111 Variable Information Data Segment present |
| [TC-001653](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L680) | BRDE_TS31_TC51 | EMV Financial Transaction Request – Message structure: required Standard Message Data Segment omitted |
| [TC-001654](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L681) | BRDE_TS31_TC50 | EMV Financial Transaction Request – Message structure: Segment Type of 100 set to 110 |
| [TC-001656](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L683) | BRDE_TS31_TC49 | EMV Financial Transaction Request – Message structure: Segment Length of 100 one more than its rendered bytes |
| [TC-001693](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L720) | BRDE_TS32_TC5 | Totals Request – Message structure: Segment Type of 105 set to 110 |
| [TC-001695](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L722) | BRDE_TS32_TC4 | Totals Request – Message structure: Segment Length of 105 one more than its rendered bytes |
| [TC-001699](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L726) | BRDE_TS33_TC5 | Electronic Mail Request – Message structure: Segment Type of 109 set to 110 |
| [TC-001701](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L728) | BRDE_TS33_TC4 | Electronic Mail Request – Message structure: Segment Length of 109 one more than its rendered bytes |
| [TC-001725](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L752) | BRDE_TS35_TC16 | Proprietary Data Load Request – Message structure: required Proprietary Data Load Segment omitted |
| [TC-001726](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L753) | BRDE_TS35_TC15 | Proprietary Data Load Request – Message structure: Segment Type of 118 set to 110 |
| [TC-001728](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L755) | BRDE_TS35_TC14 | Proprietary Data Load Request – Message structure: Segment Length of 118 one more than its rendered bytes |
| [TC-001744](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L771) | BRDE_TS36_TC19 | Totals with Proprietary Data Load Request – Message structure: required Totals with Proprietary Data Load Data Segment omitted |
| [TC-001745](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L772) | BRDE_TS36_TC18 | Totals with Proprietary Data Load Request – Message structure: Segment Type of 119 set to 110 |
| [TC-001747](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L774) | BRDE_TS36_TC17 | Totals with Proprietary Data Load Request – Message structure: Segment Length of 119 one more than its rendered bytes |
| [TC-001757](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L784) | BRDE_TS37_TC13 | CA Public Key File Load Request – Message structure: required CA Public Key File Data Segment omitted |
| [TC-001758](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L785) | BRDE_TS37_TC12 | CA Public Key File Load Request – Message structure: Segment Type of 132 set to 110 |
| [TC-001760](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L787) | BRDE_TS37_TC11 | CA Public Key File Load Request – Message structure: Segment Length of 132 one more than its rendered bytes |

</details>

<a id="p33"></a>

### 33. Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 10 · **Priority:** Low · **Defect id:** Q-02 / CITATION_OUTDATED_PAGE · technical details: [Data_Element_Validation_Defect_Sheet.md - Defect 15](Data_Element_Validation_Defect_Sheet.md#d15)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-001215** (BRDE_TS10_TC2) - Variable Information Data Segment: Variable Information Length one byte over its documented maximum length (3) ([test case line 242](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L242)) |
| **Test data** | step 1: [TD-TC-001215.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001215.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 242](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L242)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step` |
| **Actual** | `request -> Variable Information Data Segment -> Variable Information (source_page), every step` = `null` |
| **Expected** | Change the cited page from 246 to 555. The data values are not affected. |
| **What is the issue** | The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, 2026-4 PDF p.246 (printed 12-29) does not contain it; it is on 2026-4 PDF p.555 (printed Appendix I-6). |

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.419** (printed 13-86): definition of Element 113 Variable Information (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=419)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.92**: Element 113 Variable Information, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=92)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=228)

<details><summary>The other 9 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-001216](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L243) | BRDE_TS10_TC5 | Variable Information Data Segment: Variable Information Length contains a character outside its character type (N) |
| [TC-001217](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L244) | BRDE_TS10_TC11 | Variable Information Data Segment: Required field Variable Information Length sent empty |
| [TC-001218](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L245) | BRDE_TS10_TC26 | Variable Information Data Segment: Variable Information Length one byte under its fixed length (3) |
| [TC-001219](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L246) | BRDE_TS10_TC27 | Variable Information Data Segment: Variable Information Length one below its documented range (001-999) |
| [TC-001220](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L247) | BRDE_TS10_TC24 | Variable Information Data Segment: Variable Information Length exactly at its documented range minimum (001-999) is accepted |
| [TC-001221](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L248) | BRDE_TS10_TC23 | Variable Information Data Segment: Variable Information Length exactly at its documented range maximum (001-999) is accepted |
| [TC-001222](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L249) | BRDE_TS10_TC3 | Variable Information Data Segment: Variable Information one byte over its documented maximum length |
| [TC-001223](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L250) | BRDE_TS10_TC6 | Variable Information Data Segment: Variable Information contains a character outside its character type (AN) |
| [TC-001224](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L251) | BRDE_TS10_TC15 | Variable Information Data Segment: Required field Variable Information sent empty |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `run_set_24_11_mastercard:data_element_validation:20261125-183353-e77f1d` (validated 2026-11-25T18:34, status `finalized`).
- Only defects are listed. Not listed here: 4 points to confirm with BUYPASS / SME (113 test cases), 6 kinds of value awaited from the client or at run time (351 test cases), 5 findings the AI review checked and rejected (4 test cases), 805 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Data_Element_Validation_Defect_Sheet.md](Data_Element_Validation_Defect_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key run_set_24_11_mastercard:data_element_validation:20261125-183353-e77f1d`
