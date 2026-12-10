# Moneris (Canada) Credit run 65BR-27-11 - defects explained simply

This is the easy-read version of [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `moneris_canada_credit`, main part, 476 test cases · run key `moneris_canada_credit:main:20261130-171101-775568` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**10 defects** in 366 test cases of the 476 test cases of this part · priority High 6 · Medium 2 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p1) | High | TC-016817 | 196 | confirmed |
| 2 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p2) | High | TC-016817 | 262 | confirmed |
| 3 | [Totals Request does not match the transactions of the flow](#p3) | High | TC-017050 | 17 | confirmed |
| 4 | [Test data does not meet a rule check written in its own test case](#p4) | High | TC-016844 | 13 | confirmed |
| 5 | [Other negative tests that break a second rule besides the one under test](#p5) | High | TC-017338 | 4 | not reviewed - the same finding was sent to BUYPASS / SME on TC-017336 |
| 6 | [Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#p6) | High | TC-017072 | 5 | not reviewed - the same finding was rejected on TC-017051 |
| 7 | [Other points to confirm](#p7) | Medium | TC-016844 | 1 | confirmed |
| 8 | [Expected Response Code not stated for a step, or several codes accepted](#p8) | Medium | TC-016841 | 174 | not reviewed - the same finding was sent to BUYPASS / SME on TC-016817 |
| 9 | [The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p9) | Low | TC-016843 | 31 | not reviewed |
| 10 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p10) | Low | TC-016818 | 24 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 196 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md - Defect 1](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-016817** (BR14_TS1_TC1) - BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved ([test case line 1](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1)) |
| **Test data** | step 1: [TD-TC-016817.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json) · **step 2: [TD-TC-016817.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-016817.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0629` |
| **Expected** | `CardDiscretionaryBlockData` = `2906` - the expiry as YYMM (the original's MMYY `0629` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0629' (June 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2906'; the file repeats '0629', which read as YYMM is month '29' - not a valid month. |
| **AI review** | **CONFIRMED** (high): Worklist main C1: Opened TD-TC-016817.step1.purchase.json and TD-TC-016817.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0629) and repeats 0629, which read in the storage format YYMM is month 29 - not a valid month. The credit card track support requirements give follow-on card data as the Account Number and the expiry in YYMM; the sidecar itself asks for the expiry as YYMM, and a declared stand-in must still be format-valid. |

**The test data lines - actual, then expected** (`TD-TC-016817.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0629",
// expected
"CardDiscretionaryBlockData": "2906",  // INFO: the wire message sends AccountNumber '=' this value: 5568560259207989=0629; D-16: expiry as YYMM - the original's MMYY 0629 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.92** [AI review]: "followed by the 4 digit Expiration Date (Storage format – YYMM)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

<details><summary>The other 195 test cases with the same defect (ids only - click to open)</summary>

TC-016832 (BR14_TS1_TC12), TC-016833 (BR14_TS1_TC13), TC-016834 (BR14_TS1_TC14), TC-016835 (BR14_TS1_TC15), TC-016841 (BR14_TS1_TC19), TC-016842 (BR14_TS1_TC20), TC-016843 (BR14_TS1_TC21), TC-016845 (BR14_TS1_TC23), TC-016846 (BR14_TS1_TC24), TC-016847 (BR14_TS1_TC25), TC-016848 (BR14_TS1_TC26), TC-016849 (BR14_TS1_TC27), TC-016850 (BR14_TS1_TC28), TC-016851 (BR14_TS1_TC29), TC-016873 (BR14_TS2_TC11), TC-016874 (BR14_TS2_TC12), TC-016875 (BR14_TS2_TC13), TC-016876 (BR14_TS2_TC14), TC-016881 (BR14_TS2_TC18), TC-016882 (BR14_TS2_TC19), TC-016883 (BR14_TS2_TC20), TC-016885 (BR14_TS2_TC22), TC-016886 (BR14_TS2_TC23), TC-016887 (BR14_TS2_TC24), TC-016888 (BR14_TS2_TC25), TC-016889 (BR14_TS2_TC26), TC-016890 (BR14_TS2_TC27), TC-016891 (BR14_TS2_TC28), TC-016912 (BR14_TS3_TC11), TC-016913 (BR14_TS3_TC12), TC-016914 (BR14_TS3_TC13), TC-016915 (BR14_TS3_TC14), TC-016921 (BR14_TS3_TC18), TC-016922 (BR14_TS3_TC19), TC-016923 (BR14_TS3_TC20), TC-016925 (BR14_TS3_TC22), TC-016926 (BR14_TS3_TC23), TC-016927 (BR14_TS3_TC24), TC-016928 (BR14_TS3_TC25), TC-016929 (BR14_TS3_TC26), TC-016930 (BR14_TS3_TC27), TC-016931 (BR14_TS3_TC28), TC-016952 (BR14_TS4_TC11), TC-016953 (BR14_TS4_TC12), TC-016954 (BR14_TS4_TC13), TC-016955 (BR14_TS4_TC14), TC-016960 (BR14_TS4_TC18), TC-016961 (BR14_TS4_TC19), TC-016962 (BR14_TS4_TC20), TC-016964 (BR14_TS4_TC22), TC-016965 (BR14_TS4_TC23), TC-016966 (BR14_TS4_TC24), TC-016967 (BR14_TS4_TC25), TC-016968 (BR14_TS4_TC26), TC-016969 (BR14_TS4_TC27), TC-016970 (BR14_TS4_TC28), TC-016991 (BR14_TS5_TC11), TC-016992 (BR14_TS5_TC12), TC-016993 (BR14_TS5_TC13), TC-016994 (BR14_TS5_TC14), TC-016999 (BR14_TS5_TC18), TC-017000 (BR14_TS5_TC19), TC-017001 (BR14_TS5_TC20), TC-017003 (BR14_TS5_TC22), TC-017004 (BR14_TS5_TC23), TC-017005 (BR14_TS5_TC24), TC-017006 (BR14_TS5_TC25), TC-017007 (BR14_TS5_TC26), TC-017008 (BR14_TS5_TC27), TC-017009 (BR14_TS5_TC28), TC-017016 (BR14_TS6_TC1), TC-017018 (BR14_TS6_TC3), TC-017019 (BR14_TS6_TC4), TC-017020 (BR14_TS6_TC5), TC-017021 (BR14_TS6_TC6), TC-017023 (BR14_TS6_TC8), TC-017024 (BR14_TS6_TC9), TC-017025 (BR14_TS6_TC10), TC-017026 (BR14_TS6_TC11), TC-017027 (BR14_TS6_TC12), TC-017028 (BR14_TS6_TC13), TC-017032 (BR14_TS7_TC3), TC-017035 (BR14_TS7_TC6), TC-017036 (BR14_TS7_TC7), TC-017039 (BR14_TS7_TC10), TC-017041 (BR14_TS7_TC12), TC-017042 (BR14_TS7_TC13), TC-017045 (BR14_TS7_TC16), TC-017047 (BR14_TS7_TC18), TC-017048 (BR14_TS7_TC19), TC-017049 (BR14_TS7_TC20), TC-017056 (BR14_TS8_TC2), TC-017057 (BR14_TS8_TC3), TC-017060 (BR14_TS8_TC6), TC-017062 (BR14_TS8_TC8), TC-017063 (BR14_TS8_TC9), TC-017066 (BR14_TS8_TC12), TC-017068 (BR14_TS8_TC14), TC-017069 (BR14_TS8_TC15), TC-017070 (BR14_TS8_TC16), TC-017077 (BR14_TS9_TC2), TC-017078 (BR14_TS9_TC3), TC-017081 (BR14_TS9_TC6), TC-017083 (BR14_TS9_TC8), TC-017084 (BR14_TS9_TC9), TC-017087 (BR14_TS9_TC12), TC-017089 (BR14_TS9_TC14), TC-017090 (BR14_TS9_TC15), TC-017091 (BR14_TS9_TC16), TC-017098 (BR14_TS10_TC2), TC-017099 (BR14_TS10_TC3), TC-017102 (BR14_TS10_TC6), TC-017104 (BR14_TS10_TC8), TC-017105 (BR14_TS10_TC9), TC-017108 (BR14_TS10_TC12), TC-017110 (BR14_TS10_TC14), TC-017111 (BR14_TS10_TC15), TC-017112 (BR14_TS10_TC16), TC-017119 (BR14_TS11_TC2), TC-017120 (BR14_TS11_TC3), TC-017123 (BR14_TS11_TC6), TC-017125 (BR14_TS11_TC8), TC-017126 (BR14_TS11_TC9), TC-017129 (BR14_TS11_TC12), TC-017131 (BR14_TS11_TC14), TC-017132 (BR14_TS11_TC15), TC-017133 (BR14_TS11_TC16), TC-017140 (BR14_TS12_TC3), TC-017141 (BR14_TS12_TC4), TC-017144 (BR14_TS12_TC7), TC-017146 (BR14_TS12_TC9), TC-017147 (BR14_TS12_TC10), TC-017148 (BR14_TS12_TC11), TC-017159 (BR14_TS13_TC2), TC-017160 (BR14_TS13_TC3), TC-017161 (BR14_TS13_TC4), TC-017162 (BR14_TS13_TC5), TC-017163 (BR14_TS13_TC6), TC-017167 (BR14_TS14_TC1), TC-017169 (BR14_TS14_TC3), TC-017170 (BR14_TS14_TC4), TC-017171 (BR14_TS14_TC5), TC-017172 (BR14_TS14_TC6), TC-017173 (BR14_TS14_TC7), TC-017178 (BR14_TS15_TC2), TC-017179 (BR14_TS15_TC3), TC-017180 (BR14_TS15_TC4), TC-017181 (BR14_TS15_TC5), TC-017182 (BR14_TS15_TC6), TC-017187 (BR14_TS16_TC2), TC-017188 (BR14_TS16_TC3), TC-017189 (BR14_TS16_TC4), TC-017190 (BR14_TS16_TC5), TC-017191 (BR14_TS16_TC6), TC-017196 (BR14_TS17_TC2), TC-017197 (BR14_TS17_TC3), TC-017198 (BR14_TS17_TC4), TC-017199 (BR14_TS17_TC5), TC-017200 (BR14_TS17_TC6), TC-017245 (BR14_TS97_TC2), TC-017248 (BR14_TS98_TC2), TC-017251 (BR14_TS99_TC2), TC-017254 (BR14_TS100_TC3), TC-017257 (BR14_TS101_TC2), TC-017275 (BR14_TS112_TC4), TC-017276 (BR14_TS112_TC5), TC-017277 (BR14_TS112_TC6), TC-017280 (BR14_TS113_TC2), TC-017281 (BR14_TS113_TC3), TC-017282 (BR14_TS113_TC4), TC-017285 (BR14_TS114_TC2), TC-017286 (BR14_TS114_TC3), TC-017287 (BR14_TS114_TC4), TC-017289 (BR14_TS115_TC1), TC-017292 (BR14_TS115_TC4), TC-017294 (BR14_TS115_TC6), TC-017297 (BR14_TS115_TC9), TC-017299 (BR14_TS115_TC11), TC-017302 (BR14_TS116_TC2), TC-017304 (BR14_TS116_TC4), TC-017307 (BR14_TS116_TC7), TC-017309 (BR14_TS116_TC9), TC-017312 (BR14_TS117_TC2), TC-017314 (BR14_TS117_TC4), TC-017317 (BR14_TS117_TC7), TC-017319 (BR14_TS117_TC9), TC-017322 (BR14_TS118_TC2), TC-017323 (BR14_TS118_TC3), TC-017324 (BR14_TS118_TC4), TC-017327 (BR14_TS119_TC2), TC-017328 (BR14_TS119_TC3), TC-017329 (BR14_TS119_TC4), TC-017332 (BR14_TS120_TC2), TC-017333 (BR14_TS120_TC3), TC-017334 (BR14_TS120_TC4)

</details>

<a id="p2"></a>

### 2. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 262 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md - Defect 3](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md#d3)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-016817** (BR14_TS1_TC1) - BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved ([test case line 1](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1)) |
| **Test data** | **step 1: [TD-TC-016817.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json)** · step 2: [TD-TC-016817.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json) |
| **Where is the issue** | step 1, [TD-TC-016817.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0629` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '0629' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened TD-TC-016817.step1.purchase.json (line 15). Entry mode 90 declares a magnetic-stripe read with full track data, so Card Discretionary Block Data must hold the Track 2 data after the separator; the file sends only the 4 digits 0629, with no service code, and the value is not declared as a stand-in. |

**The test data lines - actual, then expected** (`TD-TC-016817.step1.purchase.json`):

```jsonc
// line 7 - actual
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// line 15 - actual
"CardDiscretionaryBlockData": "0629",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2906 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2906 (YYMM), service code, discretionary data - from the client's test card
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ELEM-A-RULE-010** (compendium p.79) [AI review]: "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=79)
- **ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

<details><summary>The other 261 test cases with the same defect (ids only - click to open)</summary>

TC-016818 (BR14_TS1_TC2), TC-016820 (BR14_TS1_TC3), TC-016821 (BR14_TS1_TC4), TC-016822 (BR14_TS1_TC5), TC-016823 (BR14_TS1_TC6), TC-016824 (BR14_TS1_TC7), TC-016826 (BR14_TS1_TC8), TC-016827 (BR14_TS1_TC9), TC-016828 (BR14_TS1_TC10), TC-016829 (BR14_TS1_TC11), TC-016832 (BR14_TS1_TC12), TC-016833 (BR14_TS1_TC13), TC-016834 (BR14_TS1_TC14), TC-016835 (BR14_TS1_TC15), TC-016836 (BR14_TS1_TC16), TC-016838 (BR14_TS1_TC17), TC-016839 (BR14_TS1_TC18), TC-016841 (BR14_TS1_TC19), TC-016842 (BR14_TS1_TC20), TC-016843 (BR14_TS1_TC21), TC-016844 (BR14_TS1_TC22), TC-016845 (BR14_TS1_TC23), TC-016846 (BR14_TS1_TC24), TC-016847 (BR14_TS1_TC25), TC-016848 (BR14_TS1_TC26), TC-016849 (BR14_TS1_TC27), TC-016850 (BR14_TS1_TC28), TC-016851 (BR14_TS1_TC29), TC-016852 (BR14_TS1_TC30), TC-016853 (BR14_TS1_TC31), TC-016854 (BR14_TS1_TC32), TC-016857 (BR14_TS1_TC34), TC-016858 (BR14_TS1_TC35), TC-016859 (BR14_TS2_TC1), TC-016861 (BR14_TS2_TC2), TC-016862 (BR14_TS2_TC3), TC-016863 (BR14_TS2_TC4), TC-016864 (BR14_TS2_TC5), TC-016865 (BR14_TS2_TC6), TC-016867 (BR14_TS2_TC7), TC-016868 (BR14_TS2_TC8), TC-016869 (BR14_TS2_TC9), TC-016870 (BR14_TS2_TC10), TC-016873 (BR14_TS2_TC11), TC-016874 (BR14_TS2_TC12), TC-016875 (BR14_TS2_TC13), TC-016876 (BR14_TS2_TC14), TC-016877 (BR14_TS2_TC15), TC-016879 (BR14_TS2_TC16), TC-016880 (BR14_TS2_TC17), TC-016881 (BR14_TS2_TC18), TC-016882 (BR14_TS2_TC19), TC-016883 (BR14_TS2_TC20), TC-016884 (BR14_TS2_TC21), TC-016885 (BR14_TS2_TC22), TC-016886 (BR14_TS2_TC23), TC-016887 (BR14_TS2_TC24), TC-016888 (BR14_TS2_TC25), TC-016889 (BR14_TS2_TC26), TC-016890 (BR14_TS2_TC27), TC-016891 (BR14_TS2_TC28), TC-016892 (BR14_TS2_TC29), TC-016893 (BR14_TS2_TC30), TC-016894 (BR14_TS2_TC31), TC-016897 (BR14_TS2_TC33), TC-016977 (BR14_TS5_TC1), TC-016979 (BR14_TS5_TC2), TC-016980 (BR14_TS5_TC3), TC-016981 (BR14_TS5_TC4), TC-016982 (BR14_TS5_TC5), TC-016983 (BR14_TS5_TC6), TC-016985 (BR14_TS5_TC7), TC-016986 (BR14_TS5_TC8), TC-016987 (BR14_TS5_TC9), TC-016988 (BR14_TS5_TC10), TC-016991 (BR14_TS5_TC11), TC-016992 (BR14_TS5_TC12), TC-016993 (BR14_TS5_TC13), TC-016994 (BR14_TS5_TC14), TC-016995 (BR14_TS5_TC15), TC-016997 (BR14_TS5_TC16), TC-016998 (BR14_TS5_TC17), TC-016999 (BR14_TS5_TC18), TC-017000 (BR14_TS5_TC19), TC-017001 (BR14_TS5_TC20), TC-017002 (BR14_TS5_TC21), TC-017003 (BR14_TS5_TC22), TC-017004 (BR14_TS5_TC23), TC-017005 (BR14_TS5_TC24), TC-017006 (BR14_TS5_TC25), TC-017007 (BR14_TS5_TC26), TC-017008 (BR14_TS5_TC27), TC-017009 (BR14_TS5_TC28), TC-017010 (BR14_TS5_TC29), TC-017011 (BR14_TS5_TC30), TC-017012 (BR14_TS5_TC31), TC-017015 (BR14_TS5_TC33), TC-017032 (BR14_TS7_TC3), TC-017033 (BR14_TS7_TC4), TC-017034 (BR14_TS7_TC5), TC-017035 (BR14_TS7_TC6), TC-017036 (BR14_TS7_TC7), TC-017037 (BR14_TS7_TC8), TC-017038 (BR14_TS7_TC9), TC-017039 (BR14_TS7_TC10), TC-017040 (BR14_TS7_TC11), TC-017041 (BR14_TS7_TC12), TC-017042 (BR14_TS7_TC13), TC-017043 (BR14_TS7_TC14), TC-017044 (BR14_TS7_TC15), TC-017045 (BR14_TS7_TC16), TC-017046 (BR14_TS7_TC17), TC-017047 (BR14_TS7_TC18), TC-017048 (BR14_TS7_TC19), TC-017049 (BR14_TS7_TC20), TC-017050 (BR14_TS7_TC21), TC-017051 (BR14_TS7_TC22), TC-017055 (BR14_TS8_TC1), TC-017056 (BR14_TS8_TC2), TC-017057 (BR14_TS8_TC3), TC-017058 (BR14_TS8_TC4), TC-017059 (BR14_TS8_TC5), TC-017060 (BR14_TS8_TC6), TC-017061 (BR14_TS8_TC7), TC-017062 (BR14_TS8_TC8), TC-017063 (BR14_TS8_TC9), TC-017064 (BR14_TS8_TC10), TC-017065 (BR14_TS8_TC11), TC-017066 (BR14_TS8_TC12), TC-017067 (BR14_TS8_TC13), TC-017068 (BR14_TS8_TC14), TC-017069 (BR14_TS8_TC15), TC-017070 (BR14_TS8_TC16), TC-017071 (BR14_TS8_TC17), TC-017072 (BR14_TS8_TC18), TC-017118 (BR14_TS11_TC1), TC-017119 (BR14_TS11_TC2), TC-017120 (BR14_TS11_TC3), TC-017121 (BR14_TS11_TC4), TC-017122 (BR14_TS11_TC5), TC-017123 (BR14_TS11_TC6), TC-017124 (BR14_TS11_TC7), TC-017125 (BR14_TS11_TC8), TC-017126 (BR14_TS11_TC9), TC-017127 (BR14_TS11_TC10), TC-017128 (BR14_TS11_TC11), TC-017129 (BR14_TS11_TC12), TC-017130 (BR14_TS11_TC13), TC-017131 (BR14_TS11_TC14), TC-017132 (BR14_TS11_TC15), TC-017133 (BR14_TS11_TC16), TC-017134 (BR14_TS11_TC17), TC-017135 (BR14_TS11_TC18), TC-017154 (BR14_TS12_TC16), TC-017155 (BR14_TS12_TC17), TC-017157 (BR14_TS12_TC19), TC-017158 (BR14_TS13_TC1), TC-017159 (BR14_TS13_TC2), TC-017160 (BR14_TS13_TC3), TC-017161 (BR14_TS13_TC4), TC-017162 (BR14_TS13_TC5), TC-017163 (BR14_TS13_TC6), TC-017164 (BR14_TS13_TC7), TC-017167 (BR14_TS14_TC1), TC-017168 (BR14_TS14_TC2), TC-017169 (BR14_TS14_TC3), TC-017170 (BR14_TS14_TC4), TC-017171 (BR14_TS14_TC5), TC-017172 (BR14_TS14_TC6), TC-017173 (BR14_TS14_TC7), TC-017174 (BR14_TS14_TC8), TC-017195 (BR14_TS17_TC1), TC-017196 (BR14_TS17_TC2), TC-017197 (BR14_TS17_TC3), TC-017198 (BR14_TS17_TC4), TC-017199 (BR14_TS17_TC5), TC-017200 (BR14_TS17_TC6), TC-017201 (BR14_TS17_TC7), TC-017204 (BR14_TS18_TC2), TC-017205 (BR14_TS18_TC3), TC-017208 (BR14_TS19_TC2), TC-017209 (BR14_TS19_TC3), TC-017220 (BR14_TS22_TC1), TC-017221 (BR14_TS22_TC2), TC-017224 (BR14_TS29_TC1), TC-017226 (BR14_TS30_TC1), TC-017232 (BR14_TS33_TC1), TC-017234 (BR14_TS34_TC1), TC-017236 (BR14_TS35_TC1), TC-017242 (BR14_TS38_TC1), TC-017244 (BR14_TS97_TC1), TC-017245 (BR14_TS97_TC2), TC-017247 (BR14_TS98_TC1), TC-017248 (BR14_TS98_TC2), TC-017256 (BR14_TS101_TC1), TC-017257 (BR14_TS101_TC2), TC-017259 (BR14_TS102_TC1), TC-017261 (BR14_TS103_TC1), TC-017267 (BR14_TS106_TC1), TC-017269 (BR14_TS107_TC1), TC-017270 (BR14_TS108_TC1), TC-017273 (BR14_TS111_TC1), TC-017274 (BR14_TS112_TC3), TC-017275 (BR14_TS112_TC4), TC-017276 (BR14_TS112_TC5), TC-017277 (BR14_TS112_TC6), TC-017279 (BR14_TS113_TC1), TC-017280 (BR14_TS113_TC2), TC-017281 (BR14_TS113_TC3), TC-017282 (BR14_TS113_TC4), TC-017284 (BR14_TS114_TC1), TC-017285 (BR14_TS114_TC2), TC-017286 (BR14_TS114_TC3), TC-017287 (BR14_TS114_TC4), TC-017289 (BR14_TS115_TC1), TC-017290 (BR14_TS115_TC2), TC-017291 (BR14_TS115_TC3), TC-017292 (BR14_TS115_TC4), TC-017293 (BR14_TS115_TC5), TC-017294 (BR14_TS115_TC6), TC-017295 (BR14_TS115_TC7), TC-017296 (BR14_TS115_TC8), TC-017297 (BR14_TS115_TC9), TC-017298 (BR14_TS115_TC10), TC-017299 (BR14_TS115_TC11), TC-017301 (BR14_TS116_TC1), TC-017302 (BR14_TS116_TC2), TC-017303 (BR14_TS116_TC3), TC-017304 (BR14_TS116_TC4), TC-017305 (BR14_TS116_TC5), TC-017306 (BR14_TS116_TC6), TC-017307 (BR14_TS116_TC7), TC-017308 (BR14_TS116_TC8), TC-017309 (BR14_TS116_TC9), TC-017311 (BR14_TS117_TC1), TC-017312 (BR14_TS117_TC2), TC-017313 (BR14_TS117_TC3), TC-017314 (BR14_TS117_TC4), TC-017315 (BR14_TS117_TC5), TC-017316 (BR14_TS117_TC6), TC-017317 (BR14_TS117_TC7), TC-017318 (BR14_TS117_TC8), TC-017319 (BR14_TS117_TC9), TC-017321 (BR14_TS118_TC1), TC-017322 (BR14_TS118_TC2), TC-017323 (BR14_TS118_TC3), TC-017324 (BR14_TS118_TC4), TC-017326 (BR14_TS119_TC1), TC-017327 (BR14_TS119_TC2), TC-017328 (BR14_TS119_TC3), TC-017329 (BR14_TS119_TC4), TC-017331 (BR14_TS120_TC1), TC-017332 (BR14_TS120_TC2), TC-017333 (BR14_TS120_TC3), TC-017334 (BR14_TS120_TC4), TC-017336 (BR14_TS18_TC1), TC-017338 (BR14_TS7_TC2), TC-017339 (BR14_TS7_TC1), TC-017341 (BR14_TS19_TC1), TC-017342 (BR14_TS112_TC2), TC-017346 (BR14_TS112_TC1)

</details>

<a id="p3"></a>

### 3. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 17 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md - Defect 4](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md#d4)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-017050** (BR14_TS7_TC21) - BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 201](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201)) |
| **Test data** | step 1: [TD-TC-017050.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json) · step 2: [TD-TC-017050.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json) · **step 3: [TD-TC-017050.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C4: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-017050.step3.totals.json`):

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

<details><summary>The other 16 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017051](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202) | BR14_TS7_TC22 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017071](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221) | BR14_TS8_TC17 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017072](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L222) | BR14_TS8_TC18 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017092](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L241) | BR14_TS9_TC17 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017093](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L242) | BR14_TS9_TC18 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017113](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L261) | BR14_TS10_TC17 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017114](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L262) | BR14_TS10_TC18 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017134](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L281) | BR14_TS11_TC17 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-017135](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L282) | BR14_TS11_TC18 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017149](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L295) | BR14_TS12_TC12 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-017150](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L296) | BR14_TS12_TC13 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017163](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L308) | BR14_TS13_TC6 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017173](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L317) | BR14_TS14_TC7 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017182](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L325) | BR14_TS15_TC6 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017191](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L333) | BR14_TS16_TC6 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-017200](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L341) | BR14_TS17_TC6 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p4"></a>

### 4. Test data does not meet a rule check written in its own test case

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 13 · **Priority:** High · **Defect id:** D-07 / X_RULE_CHECK · technical details: [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md - Defect 6](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md#d6)

**In simple words:** The test data does not meet a check that its own test case writes down.

| Example | |
|---|---|
| **Test case** | **TC-016844** (BR14_TS1_TC22) - BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved ([test case line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) |
| **Test data** | step 1: [TD-TC-016844.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json) · **step 2: [TD-TC-016844.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json)** |
| **Where is the issue** | the test case record ([test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) → `rule_checks SPLIT-TENDER-CARD-B (step 2)` |
| **Actual** | `rule_checks SPLIT-TENDER-CARD-B (step 2)` = `null` |
| **Expected** | Correct the test data (or the rule check) so that the assertion holds. |
| **What is the issue** | The test case asserts 'split tender: a different form of payment pays the remaining balance (p.84, p.87)' (value_differs_from_step, expect hold), but in the test data: Account Number step 2 '5533053771255365' vs step 1 '5533053771255365'. |
| **AI review** | **CONFIRMED** (high): Worklist main C5: Opened TD-TC-016844.step1.purchase.json, TD-TC-016844.step2.split-tender.json. The test case's own rule check says a different form of payment pays the remaining balance, but step 2 sends the same Account Number as step 1. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 12 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016884](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) | BR14_TS2_TC21 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-016924](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L89) | BR14_TS3_TC21 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-016963](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L122) | BR14_TS4_TC21 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-017002](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L155) | BR14_TS5_TC21 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-017046](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L197) | BR14_TS7_TC17 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017067](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L217) | BR14_TS8_TC13 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017088](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L237) | BR14_TS9_TC13 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017109](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L257) | BR14_TS10_TC13 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017130](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L277) | BR14_TS11_TC13 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017298](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L433) | BR14_TS115_TC10 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017308](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L443) | BR14_TS116_TC8 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017318](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L453) | BR14_TS117_TC8 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |

</details>

<a id="p5"></a>

### 5. Other negative tests that break a second rule besides the one under test

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 4 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md - Defect 2](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-017338** (BR14_TS7_TC2) - BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Sequence Number sent empty → declined ([test case line 470](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L470)) |
| **Test data** | **step 1: [TD-TC-017338.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017338.json)** |
| **Where is the issue** | step 1, [TD-TC-017338.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017338.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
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

**Note:** the AI review checked this same validator finding on TC-017336 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C2: Opened TD-TC-017336.json. The negative objective is 'Required field Partial Approval Indicator omitted'. Appendix J lists 02 as magnetic stripe with partial track data and 90 as full track; the finding assumes a magnetic-stripe test always means 90, which the evidence does not establish, so this is not confidently a second violation. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 3 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017339](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L471) | BR14_TS7_TC1 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-017342](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L474) | BR14_TS112_TC2 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture Product Amount contains a character outside its character type (N) → declined |
| [TC-017346](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L476) | BR14_TS112_TC1 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |

</details>

<a id="p6"></a>

### 6. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md - Defect 7](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md#d7)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-017072** (BR14_TS8_TC18) - BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved ([test case line 222](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L222)) |
| **Test data** | step 1: [TD-TC-017072.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017072.step1.auth-only.json) · **step 2: [TD-TC-017072.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017072.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-017072.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017072.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `AO  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'AO  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-017072.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-017051 and rejected it (high confidence): Worklist main C6: Opened TD-TC-017051.step1.auth-only.json, TD-TC-017051.step2.totals.json. The only financial step is an Authorization Only (Transaction Type 3), so its totals belong to the Authorization only category; the validator expects the CC bucket of a MasterCard Credit card, which does not apply to an Authorization Only. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-017093](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L242) | BR14_TS9_TC18 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017114](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L262) | BR14_TS10_TC18 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017135](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L282) | BR14_TS11_TC18 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-017150](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L296) | BR14_TS12_TC13 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p7"></a>

### 7. Other points to confirm

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 1 · **Priority:** Medium · **Defect id:** S-05 / PARTIAL_APPROVAL_PRECONDITION · technical details: [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md - Defect 14](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md#d14)

**In simple words:** A point the validator cannot decide from ATL105 alone; the finding says what BUYPASS or an SME must confirm.

| Example | |
|---|---|
| **Test case** | **TC-016844** (BR14_TS1_TC22) - BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved ([test case line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) |
| **Test data** | **step 1: [TD-TC-016844.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json)** · step 2: [TD-TC-016844.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) → `step 1 expected Response Code` |
| **Actual** | `step 1 expected Response Code` = `null` |
| **Expected** | Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input'). |
| **What is the issue** | Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00. |
| **AI review** | **CONFIRMED** (medium): Worklist main C10: Opened TD-TC-016844.step1.purchase.json, TD-TC-016844.step2.split-tender.json. Step 1 sends Partial Approval Indicator 1 for 1500 and expects Response Code F, which needs the network to approve less than requested - only a client test card or simulator rule can produce that, so the point to confirm stands. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "This information is returned when a Partial Approval Indicator value of 1 is sent in Partial Approval Indicator (Element No. 121)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "F Approved—Partial approval" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.433** (printed 13-100), Element 121 Partial Approval Indicator (Chapter 13): "the network can approve an amount that is less than the amount in the Authorization request" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=433)

The validator reports the same finding for 25 more test cases; they were not reviewed one by one, so they are points to confirm with BUYPASS / SME in the technical sheet.

<a id="p8"></a>

### 8. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 174 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md - Defect 10](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md#d10)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-016841** (BR14_TS1_TC19) - BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved ([test case line 19](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L19)) |
| **Test data** | step 1: [TD-TC-016841.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016841.step1.purchase.json) · step 2: [TD-TC-016841.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016841.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 19](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L19)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-016817 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C9: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-016817.step1.purchase.json, TD-TC-016817.step2.reversal.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 173 test cases with the same defect (ids only - click to open)</summary>

TC-016842 (BR14_TS1_TC20), TC-016843 (BR14_TS1_TC21), TC-016845 (BR14_TS1_TC23), TC-016847 (BR14_TS1_TC25), TC-016848 (BR14_TS1_TC26), TC-016849 (BR14_TS1_TC27), TC-016850 (BR14_TS1_TC28), TC-016851 (BR14_TS1_TC29), TC-016858 (BR14_TS1_TC35), TC-016881 (BR14_TS2_TC18), TC-016882 (BR14_TS2_TC19), TC-016883 (BR14_TS2_TC20), TC-016885 (BR14_TS2_TC22), TC-016887 (BR14_TS2_TC24), TC-016888 (BR14_TS2_TC25), TC-016889 (BR14_TS2_TC26), TC-016890 (BR14_TS2_TC27), TC-016891 (BR14_TS2_TC28), TC-016921 (BR14_TS3_TC18), TC-016922 (BR14_TS3_TC19), TC-016923 (BR14_TS3_TC20), TC-016925 (BR14_TS3_TC22), TC-016927 (BR14_TS3_TC24), TC-016928 (BR14_TS3_TC25), TC-016929 (BR14_TS3_TC26), TC-016930 (BR14_TS3_TC27), TC-016931 (BR14_TS3_TC28), TC-016960 (BR14_TS4_TC18), TC-016961 (BR14_TS4_TC19), TC-016962 (BR14_TS4_TC20), TC-016964 (BR14_TS4_TC22), TC-016966 (BR14_TS4_TC24), TC-016967 (BR14_TS4_TC25), TC-016968 (BR14_TS4_TC26), TC-016969 (BR14_TS4_TC27), TC-016970 (BR14_TS4_TC28), TC-016999 (BR14_TS5_TC18), TC-017000 (BR14_TS5_TC19), TC-017001 (BR14_TS5_TC20), TC-017003 (BR14_TS5_TC22), TC-017005 (BR14_TS5_TC24), TC-017006 (BR14_TS5_TC25), TC-017007 (BR14_TS5_TC26), TC-017008 (BR14_TS5_TC27), TC-017009 (BR14_TS5_TC28), TC-017016 (BR14_TS6_TC1), TC-017023 (BR14_TS6_TC8), TC-017024 (BR14_TS6_TC9), TC-017025 (BR14_TS6_TC10), TC-017026 (BR14_TS6_TC11), TC-017027 (BR14_TS6_TC12), TC-017028 (BR14_TS6_TC13), TC-017032 (BR14_TS7_TC3), TC-017039 (BR14_TS7_TC10), TC-017041 (BR14_TS7_TC12), TC-017042 (BR14_TS7_TC13), TC-017045 (BR14_TS7_TC16), TC-017047 (BR14_TS7_TC18), TC-017048 (BR14_TS7_TC19), TC-017049 (BR14_TS7_TC20), TC-017060 (BR14_TS8_TC6), TC-017062 (BR14_TS8_TC8), TC-017063 (BR14_TS8_TC9), TC-017066 (BR14_TS8_TC12), TC-017068 (BR14_TS8_TC14), TC-017069 (BR14_TS8_TC15), TC-017070 (BR14_TS8_TC16), TC-017081 (BR14_TS9_TC6), TC-017083 (BR14_TS9_TC8), TC-017084 (BR14_TS9_TC9), TC-017087 (BR14_TS9_TC12), TC-017089 (BR14_TS9_TC14), TC-017090 (BR14_TS9_TC15), TC-017091 (BR14_TS9_TC16), TC-017102 (BR14_TS10_TC6), TC-017104 (BR14_TS10_TC8), TC-017105 (BR14_TS10_TC9), TC-017108 (BR14_TS10_TC12), TC-017110 (BR14_TS10_TC14), TC-017111 (BR14_TS10_TC15), TC-017112 (BR14_TS10_TC16), TC-017123 (BR14_TS11_TC6), TC-017125 (BR14_TS11_TC8), TC-017126 (BR14_TS11_TC9), TC-017129 (BR14_TS11_TC12), TC-017131 (BR14_TS11_TC14), TC-017132 (BR14_TS11_TC15), TC-017133 (BR14_TS11_TC16), TC-017144 (BR14_TS12_TC7), TC-017146 (BR14_TS12_TC9), TC-017147 (BR14_TS12_TC10), TC-017148 (BR14_TS12_TC11), TC-017158 (BR14_TS13_TC1), TC-017159 (BR14_TS13_TC2), TC-017160 (BR14_TS13_TC3), TC-017161 (BR14_TS13_TC4), TC-017162 (BR14_TS13_TC5), TC-017163 (BR14_TS13_TC6), TC-017164 (BR14_TS13_TC7), TC-017167 (BR14_TS14_TC1), TC-017168 (BR14_TS14_TC2), TC-017169 (BR14_TS14_TC3), TC-017170 (BR14_TS14_TC4), TC-017171 (BR14_TS14_TC5), TC-017172 (BR14_TS14_TC6), TC-017173 (BR14_TS14_TC7), TC-017174 (BR14_TS14_TC8), TC-017177 (BR14_TS15_TC1), TC-017178 (BR14_TS15_TC2), TC-017179 (BR14_TS15_TC3), TC-017180 (BR14_TS15_TC4), TC-017181 (BR14_TS15_TC5), TC-017182 (BR14_TS15_TC6), TC-017183 (BR14_TS15_TC7), TC-017186 (BR14_TS16_TC1), TC-017187 (BR14_TS16_TC2), TC-017188 (BR14_TS16_TC3), TC-017189 (BR14_TS16_TC4), TC-017190 (BR14_TS16_TC5), TC-017191 (BR14_TS16_TC6), TC-017192 (BR14_TS16_TC7), TC-017195 (BR14_TS17_TC1), TC-017196 (BR14_TS17_TC2), TC-017197 (BR14_TS17_TC3), TC-017198 (BR14_TS17_TC4), TC-017199 (BR14_TS17_TC5), TC-017200 (BR14_TS17_TC6), TC-017201 (BR14_TS17_TC7), TC-017204 (BR14_TS18_TC2), TC-017205 (BR14_TS18_TC3), TC-017208 (BR14_TS19_TC2), TC-017209 (BR14_TS19_TC3), TC-017212 (BR14_TS20_TC1), TC-017213 (BR14_TS20_TC2), TC-017216 (BR14_TS21_TC2), TC-017217 (BR14_TS21_TC3), TC-017220 (BR14_TS22_TC1), TC-017221 (BR14_TS22_TC2), TC-017245 (BR14_TS97_TC2), TC-017248 (BR14_TS98_TC2), TC-017251 (BR14_TS99_TC2), TC-017254 (BR14_TS100_TC3), TC-017257 (BR14_TS101_TC2), TC-017269 (BR14_TS107_TC1), TC-017270 (BR14_TS108_TC1), TC-017271 (BR14_TS109_TC1), TC-017272 (BR14_TS110_TC1), TC-017273 (BR14_TS111_TC1), TC-017275 (BR14_TS112_TC4), TC-017276 (BR14_TS112_TC5), TC-017280 (BR14_TS113_TC2), TC-017281 (BR14_TS113_TC3), TC-017285 (BR14_TS114_TC2), TC-017286 (BR14_TS114_TC3), TC-017289 (BR14_TS115_TC1), TC-017292 (BR14_TS115_TC4), TC-017294 (BR14_TS115_TC6), TC-017297 (BR14_TS115_TC9), TC-017299 (BR14_TS115_TC11), TC-017302 (BR14_TS116_TC2), TC-017304 (BR14_TS116_TC4), TC-017307 (BR14_TS116_TC7), TC-017309 (BR14_TS116_TC9), TC-017312 (BR14_TS117_TC2), TC-017314 (BR14_TS117_TC4), TC-017317 (BR14_TS117_TC7), TC-017319 (BR14_TS117_TC9), TC-017322 (BR14_TS118_TC2), TC-017323 (BR14_TS118_TC3), TC-017327 (BR14_TS119_TC2), TC-017328 (BR14_TS119_TC3), TC-017332 (BR14_TS120_TC2), TC-017333 (BR14_TS120_TC3)

</details>

<a id="p9"></a>

### 9. The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 31 · **Priority:** Low · **Defect id:** Q-04 / QUOTE_CONTEXT · technical details: [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md - Defect 16](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md#d16)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-016843** (BR14_TS1_TC21) - BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved ([test case line 21](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L21)) |
| **Test data** | step 1: [TD-TC-016843.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016843.step1.purchase.json) · step 2: [TD-TC-016843.step2.void.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016843.step2.void.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 21](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L21)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." |
| **Expected** | Cite Section 10.1.2.1 Partial Approval Transaction, 2026-4 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card. |
| **What is the issue** | The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-4 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85)
- **ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)

<details><summary>The other 30 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016844](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) | BR14_TS1_TC22 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-016848](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L26) | BR14_TS1_TC26 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-016883](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L55) | BR14_TS2_TC20 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-016884](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) | BR14_TS2_TC21 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-016888](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L60) | BR14_TS2_TC25 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-016923](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L88) | BR14_TS3_TC20 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-016924](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L89) | BR14_TS3_TC21 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-016928](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L93) | BR14_TS3_TC25 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-016962](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L121) | BR14_TS4_TC20 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-016963](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L122) | BR14_TS4_TC21 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-016967](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L126) | BR14_TS4_TC25 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-017001](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L154) | BR14_TS5_TC20 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-017002](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L155) | BR14_TS5_TC21 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-017006](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L159) | BR14_TS5_TC25 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-017045](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L196) | BR14_TS7_TC16 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-017046](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L197) | BR14_TS7_TC17 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017066](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L216) | BR14_TS8_TC12 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-017067](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L217) | BR14_TS8_TC13 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017087](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L236) | BR14_TS9_TC12 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-017088](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L237) | BR14_TS9_TC13 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017108](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L256) | BR14_TS10_TC12 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-017109](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L257) | BR14_TS10_TC13 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017129](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L276) | BR14_TS11_TC12 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-017130](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L277) | BR14_TS11_TC13 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017297](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L432) | BR14_TS115_TC9 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-017298](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L433) | BR14_TS115_TC10 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017307](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L442) | BR14_TS116_TC7 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-017308](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L443) | BR14_TS116_TC8 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-017317](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L452) | BR14_TS117_TC7 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-017318](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L453) | BR14_TS117_TC8 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |

</details>

<a id="p10"></a>

### 10. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 24 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md - Defect 16](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md#d16)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-016818** (BR14_TS1_TC2) - BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved ([test case line 2](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-016818.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016818.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L2)) → `spec_basis[11]` |
| **Actual** | `spec_basis[11]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 23 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-016826](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L8) | BR14_TS1_TC8 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-016836](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L16) | BR14_TS1_TC16 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-016859](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L36) | BR14_TS2_TC1 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved |
| [TC-016867](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L42) | BR14_TS2_TC7 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-016877](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L50) | BR14_TS2_TC15 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved |
| [TC-016898](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L69) | BR14_TS3_TC1 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved |
| [TC-016906](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L75) | BR14_TS3_TC7 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-016916](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L83) | BR14_TS3_TC15 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved |
| [TC-016938](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L102) | BR14_TS4_TC1 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved |
| [TC-016946](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L108) | BR14_TS4_TC7 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-016956](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L116) | BR14_TS4_TC15 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved |
| [TC-016977](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L135) | BR14_TS5_TC1 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved |
| [TC-016985](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L141) | BR14_TS5_TC7 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-016995](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L149) | BR14_TS5_TC15 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved |
| [TC-017336](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) | BR14_TS18_TC1 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Partial Approval Indicator omitted → declined |
| [TC-017337](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L469) | BR14_TS12_TC1 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined |
| [TC-017338](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L470) | BR14_TS7_TC2 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Sequence Number sent empty → declined |
| [TC-017339](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L471) | BR14_TS7_TC1 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-017340](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L472) | BR14_TS21_TC1 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Balance Inquiry Partial Approval Indicator contains a character outside its character type (N) → declined |
| [TC-017341](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L473) | BR14_TS19_TC1 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry Required field Terminal Identifier sent empty → declined |
| [TC-017342](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L474) | BR14_TS112_TC2 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture Product Amount contains a character outside its character type (N) → declined |
| [TC-017344](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L475) | BR14_TS100_TC1 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum POS Chip Fallback Purchase/Capture Prompt Code one byte over its documented maximum length (4) → declined |
| [TC-017346](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L476) | BR14_TS112_TC1 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture Product Code one byte over its documented maximum length (3) → declined |

</details>

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `moneris_canada_credit:main:20261130-171101-775568` (validated 2026-11-30T17:11, status `finalized`).
- Only defects are listed. Not listed here: 7 points to confirm with BUYPASS / SME (70 test cases), 3 kinds of value awaited from the client or at run time (476 test cases), 2 findings the AI review checked and rejected (2 test cases), 457 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md](Moneris_%28Canada%29_Credit_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key moneris_canada_credit:main:20261130-171101-775568`
