# MasterCard Credit run 24-11 - defects explained simply

This is the easy-read version of [MasterCard_Credit_Defect_Demo_Sheet.md](MasterCard_Credit_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `run_set_24_11_mastercard`, main part, 973 test cases · run key `run_set_24_11_mastercard:main:20261125-183353-e77f1d` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

## How to check a defect yourself

1. Open the example's **test data** file at the line given (the link opens it) and find the field named in **Where is the issue**. Its value is the **Actual**; the **Expected** says what it should be.
2. Open the ATL105 specification [BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf) at the **PDF page** given - the page number your PDF viewer shows; the page number printed in the footer is in brackets - and read the quoted sentence or the field definition. Every quoted sentence was found word for word on that page by the tool.
3. Open the [compendium](../ATL105_Reference_Compendium.pdf) at the page given and read the rule.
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

**26 defects** in 426 test cases of the 973 test cases of this part · priority High 17 · Medium 3 · Low 6

Other parts of this run set:

- [data element validation part](Data_Element_Validation/Data_Element_Validation_Defect_Sheet_Easy_Read.md): 33 defects in 809 test cases
- [terminal and host operations part](Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet_Easy_Read.md): 6 defects in 39 test cases

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p1) | High | TC-000219 | 107 | confirmed |
| 2 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - more test cases found by the AI review](#p2) | High | TC-000231 | 3 | found by the AI review |
| 3 | [Number of Segments does not match the segments sent (Other negative tests that break a second rule besides the one under test)](#p3) | High | TC-000948 | 1 | confirmed |
| 4 | [Totals Request does not match the transactions of the flow](#p4) | High | TC-000437 | 28 | confirmed |
| 5 | [Negative tests whose premise is not in ATL105 - the expected decline is not justified](#p5) | High | TC-000950 | 3 | confirmed |
| 6 | [Same request as another test case but a different expected result](#p6) | High | TC-000963 | 2 | confirmed |
| 7 | [Positive boundary test: the value is not at the documented limit or is not a valid value](#p7) | High | TC-000973 | 1 | confirmed |
| 8 | [Table 082 Incremental Auth Data (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) - found by the AI review](#p8) | High | TC-000226 | - | found by the AI review |
| 9 | [Product Code Data Segment: Segment Type is not 102 (Other negative tests that break a second rule besides the one under test)](#p9) | High | TC-000954 | 3 | not reviewed |
| 10 | [Product Code Data Segment: Segment Length does not match the content (Other negative tests that break a second rule besides the one under test)](#p10) | High | TC-000954 | 3 | not reviewed |
| 11 | [Segment 130 length is wrong (Other negative tests that break a second rule besides the one under test)](#p11) | High | TC-000949 | 1 | not reviewed |
| 12 | [Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)](#p12) | High | TC-000952 | 1 | not reviewed |
| 13 | [Table 005 length is wrong (Other negative tests that break a second rule besides the one under test)](#p13) | High | TC-000960 | 1 | not reviewed |
| 14 | [Card read from the chip or stripe, but the card data is only an MMYY expiry](#p14) | High | TC-000952 | 5 | not reviewed - the same finding was rejected on TC-000084 |
| 15 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p15) | High | TC-000438 | 10 | not reviewed |
| 16 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p16) | High | TC-000343 | 1 | not reviewed |
| 17 | [Encrypted PIN Block Data is not a DUKPT KSN + PIN block (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)](#p17) | High | TC-000078 | 6 | not reviewed - the same finding was rejected on TC-000040 |
| 18 | [Expected Response Code not stated for a step, or several codes accepted](#p18) | Medium | TC-000030 | 279 | confirmed |
| 19 | [Step 1 needs a partial-approval test card (Other points to confirm)](#p19) | Medium | TC-000030 | 1 | confirmed |
| 20 | [Same request as another test case (difference only on the device / response side)](#p20) | Medium | TC-000111 | 1 | confirmed |
| 21 | [The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p21) | Low | TC-000030 | 50 | not reviewed |
| 22 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p22) | Low | TC-000002 | 43 | not reviewed |
| 23 | [The citation of the rule gives no ATL105 page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p23) | Low | TC-000946 | 23 | not reviewed |
| 24 | [Cited Segment 153 rule is for Table 006 on subsequent transactions (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p24) | Low | TC-000025 | 13 | not reviewed |
| 25 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p25) | Low | TC-000958 | 1 | not reviewed |
| 26 | [Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p26) | Low | TC-000960 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 107 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 1](MasterCard_Credit_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-000219** (BR1_TS5_TC18) - Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) ([test case line 219](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L219)) |
| **Test data** | step 1: [TD-TC-000219.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000219.step1.purchase.json) · **step 2: [TD-TC-000219.step2.reversal.json](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-000219.step2.reversal.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0928` |
| **Expected** | `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month. |
| **AI review** | **CONFIRMED** (high): Step 2 is a Purchase Reversal (Transaction Type 8) of a keyed purchase; release 2026-5 Sections 10.1.8.2 and 10.1.1.2 (quoted in this sheet) send a follow-up as Account Number = YYMM, so '0928' read as YYMM is month 28. The requirement is outside the compendium (G-09), and the recorded BA guidance keeps this D-16 case a defect; the test case's own open item raises the same question. |

**The test data lines - actual, then expected** (`TD-TC-000219.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0928",
// expected
"CardDiscretionaryBlockData": "2809",  // INFO: the wire message sends AccountNumber '=' this value: 5187270512804249=0928; D-16: expiry as YYMM - the original's MMYY 0928 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=59)

<details><summary>The other 106 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000220](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L220) | BR1_TS5_TC19 | Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000221](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L221) | BR1_TS5_TC20 | Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000229](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L229) | BR1_TS5_TC28 | Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-000230](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L230) | BR1_TS5_TC29 | Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-000233](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L233) | BR1_TS5_TC32 | Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000234](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L234) | BR1_TS5_TC33 | Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-000235](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L235) | BR1_TS5_TC34 | Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-000236](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L236) | BR1_TS5_TC35 | Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000237](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L237) | BR1_TS5_TC36 | Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-000238](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L238) | BR1_TS5_TC37 | Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-000239](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L239) | BR1_TS5_TC38 | Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-000271](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L271) | BR1_TS6_TC25 | Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-000272](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L272) | BR1_TS6_TC26 | Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000273](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L273) | BR1_TS6_TC27 | Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000279](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L279) | BR1_TS6_TC33 | Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-000280](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L280) | BR1_TS6_TC34 | Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-000283](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L283) | BR1_TS6_TC37 | Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000284](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L284) | BR1_TS6_TC38 | Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-000285](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L285) | BR1_TS6_TC39 | Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-000286](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L286) | BR1_TS6_TC40 | Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000287](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L287) | BR1_TS6_TC41 | Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-000288](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L288) | BR1_TS6_TC42 | Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-000289](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L289) | BR1_TS6_TC43 | Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-000300](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L300) | BR1_TS7_TC1 | Credential on File Purchase/Capture, then Purchase Reversal (Purchase Reversal with Suspected Fraud Reversal Indicator Information) → approved |
| [TC-000319](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L319) | BR1_TS7_TC20 | Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-000320](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L320) | BR1_TS7_TC21 | Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000321](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L321) | BR1_TS7_TC22 | Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000327](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L327) | BR1_TS7_TC28 | Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-000328](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L328) | BR1_TS7_TC29 | Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-000331](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L331) | BR1_TS7_TC32 | Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000332](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L332) | BR1_TS7_TC33 | Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-000333](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L333) | BR1_TS7_TC34 | Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-000334](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L334) | BR1_TS7_TC35 | Credential on File Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000335](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L335) | BR1_TS7_TC36 | Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-000336](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L336) | BR1_TS7_TC37 | Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-000337](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L337) | BR1_TS7_TC38 | Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-000390](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L390) | BR1_TS9_TC2 | Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal (Mail/Phone Reversal with Transaction Link Identifier) → approved |
| [TC-000391](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L391) | BR1_TS9_TC3 | Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal (Mail/Phone Reversal with Universal Unique Identifier) → approved |
| [TC-000393](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L393) | BR1_TS9_TC5 | Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-000394](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L394) | BR1_TS9_TC6 | Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000395](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L395) | BR1_TS9_TC7 | Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000398](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L398) | BR1_TS9_TC10 | Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved |
| [TC-000399](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L399) | BR1_TS9_TC11 | Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-000400](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L400) | BR1_TS9_TC12 | Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000401](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L401) | BR1_TS9_TC13 | Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000402](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L402) | BR1_TS9_TC14 | Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-000403](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L403) | BR1_TS9_TC15 | Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals include it) → approved |
| [TC-000408](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L408) | BR1_TS10_TC3 | Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-000409](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L409) | BR1_TS10_TC4 | Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000410](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L410) | BR1_TS10_TC5 | Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000412](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L412) | BR1_TS10_TC7 | Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved |
| [TC-000413](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L413) | BR1_TS10_TC8 | Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-000414](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L414) | BR1_TS10_TC9 | Credential on File Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000415](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L415) | BR1_TS10_TC10 | Credential on File Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000416](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L416) | BR1_TS10_TC11 | Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-000417](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L417) | BR1_TS10_TC12 | Credential on File Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals include it) → approved |
| [TC-000508](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L508) | BR1_TS15_TC3 | Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-000509](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L509) | BR1_TS15_TC4 | Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000512](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L512) | BR1_TS15_TC7 | Manual / Keyed Authorization Only, then Cancellation → approved |
| [TC-000516](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L516) | BR1_TS15_TC11 | Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000518](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L518) | BR1_TS15_TC13 | Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000519](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L519) | BR1_TS15_TC14 | Manual / Keyed Authorization Only, then Cancellation after 24 hours, at the limit → approved |
| [TC-000520](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L520) | BR1_TS15_TC15 | Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-000527](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L527) | BR1_TS16_TC3 | Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-000528](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L528) | BR1_TS16_TC4 | Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000531](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L531) | BR1_TS16_TC7 | Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-000535](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L535) | BR1_TS16_TC11 | Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000537](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L537) | BR1_TS16_TC13 | Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000538](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L538) | BR1_TS16_TC14 | Chip Fallback Authorization Only, then Cancellation after 24 hours, at the limit → approved |
| [TC-000539](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L539) | BR1_TS16_TC15 | Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-000547](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L547) | BR1_TS17_TC4 | Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-000548](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L548) | BR1_TS17_TC5 | Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000551](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L551) | BR1_TS17_TC8 | Credential on File Authorization Only, then Cancellation → approved |
| [TC-000555](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L555) | BR1_TS17_TC12 | Credential on File Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000557](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L557) | BR1_TS17_TC14 | Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000558](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L558) | BR1_TS17_TC15 | Credential on File Authorization Only, then Cancellation after 72 hours, at the limit → approved |
| [TC-000559](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L559) | BR1_TS17_TC16 | Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-000584](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L584) | BR1_TS19_TC2 | Manual / Keyed Mail/Phone Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-000585](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L585) | BR1_TS19_TC3 | Manual / Keyed Mail/Phone Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000588](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L588) | BR1_TS19_TC6 | Manual / Keyed Mail/Phone Authorization Only, then Cancellation → approved |
| [TC-000590](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L590) | BR1_TS19_TC8 | Manual / Keyed Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000591](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L591) | BR1_TS19_TC9 | Manual / Keyed Mail/Phone Authorization Only, then Cancellation after 24 hours, at the limit → approved |
| [TC-000592](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L592) | BR1_TS19_TC10 | Manual / Keyed Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-000614](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L614) | BR1_TS20_TC3 | Credential on File Mail/Phone Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-000615](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L615) | BR1_TS20_TC4 | Credential on File Mail/Phone Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000618](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L618) | BR1_TS20_TC7 | Credential on File Mail/Phone Authorization Only, then Cancellation → approved |
| [TC-000620](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L620) | BR1_TS20_TC9 | Credential on File Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000621](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L621) | BR1_TS20_TC10 | Credential on File Mail/Phone Authorization Only, then Cancellation after 72 hours, at the limit → approved |
| [TC-000622](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L622) | BR1_TS20_TC11 | Credential on File Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-000664](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L664) | BR1_TS25_TC2 | Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-000665](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L665) | BR1_TS25_TC3 | Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000666](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L666) | BR1_TS25_TC4 | Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-000667](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L667) | BR1_TS25_TC5 | Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000668](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L668) | BR1_TS25_TC6 | Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-000672](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L672) | BR1_TS26_TC2 | Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-000673](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L673) | BR1_TS26_TC3 | Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000674](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L674) | BR1_TS26_TC4 | Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-000675](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L675) | BR1_TS26_TC5 | Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000676](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L676) | BR1_TS26_TC6 | Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-000680](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L680) | BR1_TS27_TC2 | Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) |
| [TC-000681](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L681) | BR1_TS27_TC3 | Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) |
| [TC-000682](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L682) | BR1_TS27_TC4 | Credential on File Merchandise Return, then Void of a Merchandise Return → approved |
| [TC-000683](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L683) | BR1_TS27_TC5 | Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000684](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L684) | BR1_TS27_TC6 | Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-000774](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L774) | BR1_TS151_TC3 | SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-000779](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L779) | BR1_TS152_TC3 | SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p2"></a>

### 2. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - more test cases found by the AI review

**Result:** ❌ Defect - fix needed - found by the AI review (not by the validator) · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-16 · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 1](MasterCard_Credit_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-000231** (BR1_TS5_TC30) - Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved ([test case line 231](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L231)) |
| **Test data** | step 1: [TD-TC-000231.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000231.step1.purchase.json) · **step 2: [TD-TC-000231.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000231.step2.void.json)** |
| **Where is the issue** | step 2, [TD-TC-000231.step2.void.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000231.step2.void.json#L15) → Standard Message Data Segment → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | 0530 - the keyed original's expiry as MMYY (May 2030) |
| **Expected** | 3005 - the expiry as YYMM |
| **What is the issue** | Step 2 is the Purchase reversal/void (Transaction Type 8) of the keyed purchase of step 1 (Table 005 = 011, entry mode 01 Manual/keyed, expiry MMYY 0530) and repeats 0530, which read as YYMM is month 30. A follow-on transaction sends the stored card data as Account Number = YYMM (Section 10.1.8.2). Same defect as D-16 on the other follow-on steps of the run; the validator reports it now that the void is no longer taken for a new purchase. |
| **AI review** | **NEW_DEFECT** (high) - recorded by copilot |

**Check it by hand:**

- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.92** [AI review]: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=59)

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name | AI review |
|---|---|---|---|
| [TC-000281](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L281) | BR1_TS6_TC35 | Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | NEW_DEFECT |
| [TC-000329](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L329) | BR1_TS7_TC30 | Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | NEW_DEFECT |

</details>

<a id="p3"></a>

### 3. Number of Segments does not match the segments sent (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / NUMBER_OF_SEGMENTS · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 2](MasterCard_Credit_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-000948** (BR1_TS29_TC2) - EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined ([test case line 948](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L948)) |
| **Test data** | **step 1: [TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json)** |
| **Where is the issue** | step 1, [TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json) → NumberofSegments - this is Element 63 of ATL105 |
| **Actual** | (empty) |
| **Expected** | 02 |
| **What is the issue** | '' is declared, but 2 segment(s) are present. |
| **AI review** | **CONFIRMED** (high): The negative test is meant to break only the presence of Segment 100, but the request also leaves out Number of Segments, which must follow the Message Format Version Identifier; a decline could come from either deviation. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.388** (printed 13-55), Element 63 Number of Segments (Chapter 13): "Variable length of up to two digits" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=388)
- **ATL105 2026-3, PDF p.388** (printed 13-55): definition of Element 63 Number of Segments (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=388)
- **ELEM-A-RULE-069** (compendium p.81) [AI review]: "followed by No. 63 + mandatory segment (100/105/108/109/116)" - [open compendium](../ATL105_Reference_Compendium.pdf#page=81)
- **ELEM-A-RULE-069** (compendium p.81): "Message Format Version Identifier (55) AN6 = ATL105, in Field No. 1 of Financial, Totals, Loyalty, E-mail requests; followed by No. 63 + mandatory segment (100/105/108/109/116). p13-51/52" - [open compendium](../ATL105_Reference_Compendium.pdf#page=81)
- **Compendium p.67**: Element 63 Number of Segments, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=67)

Only this test case has this defect.

<a id="p4"></a>

### 4. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 28 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 4](MasterCard_Credit_Defect_Demo_Sheet.md#d4)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-000437** (BR1_TS11_TC21) - EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved ([test case line 437](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437)) |
| **Test data** | step 1: [TD-TC-000437.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json) · step 2: [TD-TC-000437.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json) · **step 3: [TD-TC-000437.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-000437.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Count 00001, amount 00001500, grand total 00001500 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. |
| **AI review** | **CONFIRMED** (high): Step 2 completes the Authorization Only with a Purchase/Capture of 15.00 (Transaction Type 0 = purchase / preauthorized completion), which adds one transaction and 15.00; the Authorization Only stays out of the grand total. A count of 1 with amount 0 cannot come from this flow; the sidecar declares the totals as client values, but a content rule broken by a stand-in stands (G-06) and the recorded BA guidance treats totals that do not add up to the flow as defects. |

**The test data lines - actual, then expected** (`TD-TC-000437.step3.totals.json`):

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
- **CODE-RULE-052** (compendium p.292) [AI review]: "Local totals: Purchase +count/+amount" - [open compendium](../ATL105_Reference_Compendium.pdf#page=292)
- **CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](../ATL105_Reference_Compendium.pdf#page=292)
- **CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](../ATL105_Reference_Compendium.pdf#page=292)
- **SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](../ATL105_Reference_Compendium.pdf#page=39)
- **SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](../ATL105_Reference_Compendium.pdf#page=39)

<details><summary>The other 27 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000438](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L438) | BR1_TS11_TC22 | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000459](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L459) | BR1_TS12_TC18 | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-000460](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L460) | BR1_TS12_TC19 | EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000483](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L483) | BR1_TS13_TC20 | Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-000484](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L484) | BR1_TS13_TC21 | Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000502](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L502) | BR1_TS14_TC16 | Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-000503](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L503) | BR1_TS14_TC17 | Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000521](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L521) | BR1_TS15_TC16 | Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-000522](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L522) | BR1_TS15_TC17 | Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000540](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L540) | BR1_TS16_TC16 | Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-000541](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L541) | BR1_TS16_TC17 | Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000560](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L560) | BR1_TS17_TC17 | Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-000561](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L561) | BR1_TS17_TC18 | Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000579](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L579) | BR1_TS18_TC16 | Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-000580](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L580) | BR1_TS18_TC17 | Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000593](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L593) | BR1_TS19_TC11 | Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-000594](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L594) | BR1_TS19_TC12 | Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000623](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L623) | BR1_TS20_TC12 | Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved |
| [TC-000624](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L624) | BR1_TS20_TC13 | Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000632](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L632) | BR1_TS21_TC7 | EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-000641](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L641) | BR1_TS22_TC6 | EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-000650](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L650) | BR1_TS23_TC6 | Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-000660](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L660) | BR1_TS24_TC8 | Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-000668](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L668) | BR1_TS25_TC6 | Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-000676](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L676) | BR1_TS26_TC6 | Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-000684](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L684) | BR1_TS27_TC6 | Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-000692](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L692) | BR1_TS28_TC6 | Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved |

</details>

<a id="p5"></a>

### 5. Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** C-02 / X_NEG_PREMISE · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 5](MasterCard_Credit_Defect_Demo_Sheet.md#d5)

**In simple words:** A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else.

| Example | |
|---|---|
| **Test case** | **TC-000950** (BR1_TS1_TC5) - EMV Contact Chip Purchase/Capture NFC Payment Tokenization Data Segment omitted where requires it → declined ([test case line 950](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L950)) |
| **Test data** | step 1: [TD-TC-000950.json](../run_set_24_11_mastercard/test_data/TD-TC-000950.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 950](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L950)) → `test_objective` |
| **Actual** | `test_objective` = `NFC Payment Tokenization Data Segment (segment 123) omitted where p.688 requires it`; expected Response Code `1`; `spec_basis[0]` = p.688: "Payment tokens must not have the same value as a cardholder PAN." |
| **Expected** | Remove the test or rewrite it around a rule ATL105 states. |
| **What is the issue** | 2026-5 PDF p.688 (printed Appendix O-1) does not mention NFC Payment Tokenization Data Segment at all. The test case's own citation for p.688 (spec_basis, ATL105) reads "Payment tokens must not have the same value as a cardholder PAN." - it says nothing about NFC Payment Tokenization Data Segment. Section 11.1 lists Segment 123 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. |
| **AI review** | **CONFIRMED** (high): Segment 123 is required only for tokenized transactions and for MasterCard Token, DSRP or Visa TAVV data; this purchase has none, so leaving Segment 123 out is correct and the expected decline has no ATL105 basis. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "123 NFC Payment Tokenization Data Segment 186 C Contains data needed to process NFC tokenized transactions." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165)
- **SEG-RULE-108** (compendium p.41) [AI review]: "Transaction with MasterCard Token, DSRP, or Visa TAVV data -> Seg 123 required" - [open compendium](../ATL105_Reference_Compendium.pdf#page=41)
- **SEG-RULE-107** (compendium p.41): "Tokenized transaction (initial or recurring) -> Seg 123 required. (p12-50)" - [open compendium](../ATL105_Reference_Compendium.pdf#page=41)
- **SEG-RULE-108** (compendium p.41): "Transaction with MasterCard Token, DSRP, or Visa TAVV data -> Seg 123 required. (p12-50)" - [open compendium](../ATL105_Reference_Compendium.pdf#page=41)

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000963](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L963) | BR1_TS6_TC1 | Chip Fallback Purchase/Capture EMV Request Data Segment omitted where requires it → declined |
| [TC-000972](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L972) | BR1_TS3_TC1 | Magnetic Stripe Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p6"></a>

### 6. Same request as another test case but a different expected result

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 2 · **Priority:** High · **Defect id:** C-01 / X_SAME_REQUEST_DIFFERENT_OUTCOME · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 10](MasterCard_Credit_Defect_Demo_Sheet.md#d10)

**In simple words:** Two test cases send the same request but expect different results - they cannot both be right.

| Example | |
|---|---|
| **Test case** | **TC-000963** (BR1_TS6_TC1) - Chip Fallback Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 963](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L963)) |
| **Test data** | **step 1: [TD-TC-000963.json](../run_set_24_11_mastercard/test_data/TD-TC-000963.json)** |
| **Where is the issue** | TD-TC-000963.json vs TD-TC-000248.json |
| **Actual** | `expected 1 vs 0` |
| **Expected** | Make the request of the decline test different (decline test card, amount or simulator rule). |
| **What is the issue** | Apart from the Sequence Number the message is identical to TC-000248 (all segments compared). TC-000248 expects 0; this test expects 1. |
| **AI review** | **CONFIRMED** (high): The negative test claims Segment 130 is missing where required, but the approved happy path TC-000248 sends exactly the same message, so the two expected results contradict each other. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 1 test case with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000972](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L972) | BR1_TS3_TC1 | Magnetic Stripe Purchase/Capture EMV Request Data Segment omitted where requires it → declined |

</details>

<a id="p7"></a>

### 7. Positive boundary test: the value is not at the documented limit or is not a valid value

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / FIELD_44 · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 11](MasterCard_Credit_Defect_Demo_Sheet.md#d11)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-000973** (BR1_TS29_TC1) - EMV Contact Chip Balance Inquiry Information Byte exactly at its documented maximum length (1 bytes) is accepted → approved ([test case line 973](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973)) |
| **Test data** | **step 1: [TD-TC-000973.json](../run_set_24_11_mastercard/test_data/TD-TC-000973.json)** |
| **Where is the issue** | step 1, [TD-TC-000973.json line 8](../run_set_24_11_mastercard/test_data/TD-TC-000973.json#L8) → Standard Message Data Segment (Segment 100) → `InformationByte` - this is Element 44 of ATL105 |
| **Actual** | `A` |
| **Expected** | A value that meets: 1 character: 'A' = not a valid code. |
| **What is the issue** | 'A' is not a valid Information Byte (?, 0 or 1). |
| **AI review** | **CONFIRMED** (high): The positive boundary test expects the request to be accepted but sends 'A', which is not a valid Information Byte, so it tests an invalid value instead of the boundary. |

**The test data lines - actual, then expected** (`TD-TC-000973.json`):

```jsonc
// line 8 - actual
"InformationByte": "A",
// expected
"InformationByte": "A",  // D-15: A value that meets: 1 character: 'A' = not a valid code.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.379** (printed 13-46), Element 44 Information Byte (Chapter 13): "0 Single-message transmission" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379)
- **ATL105 2026-3, PDF p.379** (printed 13-46): definition of Element 44 Information Byte (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=379)
- **ELEM-A-RULE-063** (compendium p.80) [AI review]: "? download, 0 single-message, 1 multimessage" - [open compendium](../ATL105_Reference_Compendium.pdf#page=80)
- **ELEM-A-RULE-063** (compendium p.80): "Information Byte (44) ∈ {? download, 0 single-message, 1 multimessage (line remains open)}. p13-46" - [open compendium](../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.65**: Element 44 Information Byte, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=65)

Only this test case has this defect.

<a id="p8"></a>

### 8. Table 082 Incremental Auth Data (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)) - found by the AI review

**Result:** ❌ Defect - fix needed - found by the AI review (not by the validator) · **Test cases with this defect:** see below · **Priority:** High · **Defect id:** D-11

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-000226** (BR1_TS5_TC25) - Manual / Keyed Purchase/Capture with incremental = original → approved ([test case line 226](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L226)) |
| **Test data** | step 1: [TD-TC-000226.json](../run_set_24_11_mastercard/test_data/TD-TC-000226.json) |
| **Where is the issue** | Variable Information Data Segment -> Table 082 Incremental Auth Data (Variable Information Length / Variable Information) |
| **Actual** | Table 082 length 001, data 'E' (sidecar: awaiting_client_value stand-in) |
| **Expected** | Table 082 length 004 carrying a 4-digit numeric Terminal Transaction Number (N4) |
| **What is the issue** | All 25 Incremental Auth test cases of the main run (e.g. TC-000224, TC-000225, TC-000226, TC-000025, TC-000026) send Table 082 with length 001 and a one-character value (W, E, R, B, 1, 2, 0, P, 8, A, H, L, U); the I-082 layout fixes the table length at 004 with an N4 Terminal Transaction Number. The sidecar declares the value as a client stand-in, but the delivery contract requires stand-ins in the element's own layout, so the format defect stands (G-06). |
| **AI review** | **NEW_DEFECT** (high) - recorded by copilot |

**Check it by hand:**

- Table 082 is not defined in the ATL105 2026-3 or 2026-5 PDF - the compendium marks it as new in v2026-5, so check it in the compendium below
- **compendium p.247** [AI review]: "Table Length N3 Fixed length 004 Terminal Transaction Number N4" - [open compendium](../ATL105_Reference_Compendium.pdf#page=247)
- **CODE-RULE-063** (compendium p.293): "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - [open compendium](../ATL105_Reference_Compendium.pdf#page=293)
- **Compendium p.247**: Table 082 Incremental Auth Data, the table in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=247)

The other test cases with this defect are named in 'What is the issue'.

<a id="p9"></a>

### 9. Product Code Data Segment: Segment Type is not 102 (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-09 / X_SEGMENT_TYPE · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 2](MasterCard_Credit_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-000954** (BR1_TS147_TC2) - SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Product Code contains a character outside its character type (N) → declined ([test case line 954](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L954)) |
| **Test data** | **step 1: [TD-TC-000954.json](../run_set_24_11_mastercard/test_data/TD-TC-000954.json)** |
| **Where is the issue** | step 1, [TD-TC-000954.json line 6](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L6) → Product Code Data Segment (Segment 102) → `SegmentType` - this is Element 85 of ATL105 |
| **Actual** | (empty) |
| **Expected** | 102 |
| **What is the issue** | Segment 102 has the fixed Segment Type value 102. |

**The test data lines - actual, then expected** (`TD-TC-000954.json`):

```jsonc
// line 6 - actual
"SegmentType": "100",
// expected
"SegmentType": "100",  // D-09: 102
// line 7 - actual
"SegmentLength": "083",
// expected
"SegmentLength": "083",  // D-09: 011; I-01: recalculate: 070 + length of the real Terminal Identifier
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.226** (printed 12-12), Section 12.3 Product Code Data Segment: "A Field Separator always follows Segment Type and Segment Length." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=226)
- **ATL105 2026-3, PDF p.401** (printed 13-68): definition of Element 85 Segment Type (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=401)
- **Compendium p.72**: Element 85 Segment Type, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=72)

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000964](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L964) | BR1_TS161_TC1 | SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Purchase Code one byte over its documented maximum length (16) → declined |
| [TC-000971](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L971) | BR1_TS148_TC1 | SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Loyalty Track 2 Data one byte over its documented maximum length (38) → declined |

</details>

<a id="p10"></a>

### 10. Product Code Data Segment: Segment Length does not match the content (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 3 · **Priority:** High · **Defect id:** D-09 / X_SEGMENT_LENGTH · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 2](MasterCard_Credit_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-000954** (BR1_TS147_TC2) - SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Product Code contains a character outside its character type (N) → declined ([test case line 954](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L954)) |
| **Test data** | **step 1: [TD-TC-000954.json](../run_set_24_11_mastercard/test_data/TD-TC-000954.json)** |
| **Where is the issue** | step 1, [TD-TC-000954.json line 7](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L7) → Product Code Data Segment (Segment 102) → `SegmentLength` - this is Element 84 of ATL105 |
| **Actual** | `014` |
| **Expected** | 011 |
| **What is the issue** | '014' is declared, but the segment adds up to 011 with the Field Separator rule of Segment 102. |

**The test data lines - actual, then expected** (`TD-TC-000954.json`):

```jsonc
// line 6 - actual
"SegmentType": "100",
// expected
"SegmentType": "100",  // D-09: 102
// line 7 - actual
"SegmentLength": "083",
// expected
"SegmentLength": "083",  // D-09: 011; I-01: recalculate: 070 + length of the real Terminal Identifier
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.226** (printed 12-12), Section 12.3 Product Code Data Segment: "A Field Separator always follows Segment Type and Segment Length." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=226)
- **ATL105 2026-3, PDF p.226** (printed 12-12), Section 12.3 Product Code Data Segment: "A Product Data Field Delimiter always follows Quantity and Unit Price." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=226)
- **ATL105 2026-3, PDF p.226** (printed 12-12), Section 12.3 Product Code Data Segment: "A Field Separator follows Product Amount when Product Amount is the very last element in the segment." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=226)
- **ATL105 2026-3, PDF p.226** (printed 12-12), Section 12.3 Product Code Data Segment: "It has a maximum length of 381 alphanumeric characters" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=226)
- **ATL105 2026-3, PDF p.399** (printed 13-66), Element 84 Segment Length (Chapter 13): "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=399)
- **ATL105 2026-3, PDF p.399** (printed 13-66): definition of Element 84 Segment Length (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=399)
- **Compendium p.71**: Element 84 Segment Length, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=71)

<details><summary>The other 2 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000964](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L964) | BR1_TS161_TC1 | SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Purchase Code one byte over its documented maximum length (16) → declined |
| [TC-000971](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L971) | BR1_TS148_TC1 | SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Loyalty Track 2 Data one byte over its documented maximum length (38) → declined |

</details>

<a id="p11"></a>

### 11. Segment 130 length is wrong (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / SEG130_LENGTH · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 2](MasterCard_Credit_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-000949** (BR1_TS11_TC1) - EMV Contact Chip Authorization Only Required field EMV Chip Data Length sent empty → declined ([test case line 949](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949)) |
| **Test data** | **step 1: [TD-TC-000949.json](../run_set_24_11_mastercard/test_data/TD-TC-000949.json)** |
| **Where is the issue** | step 1, [TD-TC-000949.json line 7](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L7) → EMV Request Data Segment (Segment 130) → `SegmentLength` - this is Element 84 of ATL105 |
| **Actual** | `0054` |
| **Expected** | 0201 |
| **What is the issue** | '0054' is declared, but the segment adds up to 0201. |

**The test data lines - actual, then expected** (`TD-TC-000949.json`):

```jsonc
// line 7 - actual
"SegmentLength": "083",
// expected
"SegmentLength": "083",  // D-09: 0201; I-01: recalculate: 070 + length of the real Terminal Identifier
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.267** (printed 12-53), Section 12.20 EMV Request Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=267)
- **ATL105 2026-3, PDF p.267** (printed 12-53), Section 12.20 EMV Request Data Segment: "A Field Separator follows the final EMV Additional Information Section." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=267)
- **ATL105 2026-3, PDF p.399** (printed 13-66): definition of Element 84 Segment Length (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=399)
- **Compendium p.71**: Element 84 Segment Length, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=71)

Only this test case has this defect.

<a id="p12"></a>

### 12. Table 005 value is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_005 · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 2](MasterCard_Credit_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-000952** (BR1_TS175_TC1) - SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined ([test case line 952](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952)) |
| **Test data** | **step 1: [TD-TC-000952.json](../run_set_24_11_mastercard/test_data/TD-TC-000952.json)** |
| **Where is the issue** | step 1, [TD-TC-000952.json line 35](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L35) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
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

<a id="p13"></a>

### 13. Table 005 length is wrong (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / VARINFO_LENGTH · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 2](MasterCard_Credit_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-000960** (BR1_TS1_TC3) - EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined ([test case line 960](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L960)) |
| **Test data** | **step 1: [TD-TC-000960.json](../run_set_24_11_mastercard/test_data/TD-TC-000960.json)** |
| **Where is the issue** | step 1, [TD-TC-000960.json line 27](../run_set_24_11_mastercard/test_data/TD-TC-000960.json#L27) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]` |
| **Actual** | (empty) |
| **Expected** | 983 |
| **What is the issue** | '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA' is 983 characters long. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.243** (printed 12-29), Section 12.10 Variable Information Data Segment: "Identifies the length of Variable Information (Element No. 113)." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=228)

Only this test case has this defect.

<a id="p14"></a>

### 14. Card read from the chip or stripe, but the card data is only an MMYY expiry

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 5 · **Priority:** High · **Defect id:** D-13 / FIELD_12 · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 3](MasterCard_Credit_Defect_Demo_Sheet.md#d3)

**In simple words:** Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself.

| Example | |
|---|---|
| **Test case** | **TC-000952** (BR1_TS175_TC1) - SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined ([test case line 952](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952)) |
| **Test data** | **step 1: [TD-TC-000952.json](../run_set_24_11_mastercard/test_data/TD-TC-000952.json)** |
| **Where is the issue** | step 1, [TD-TC-000952.json line 12](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L12) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `1030` |
| **Expected** | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| **What is the issue** | '1030' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. |

**The test data lines - actual, then expected** (`TD-TC-000952.json`):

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

**Note:** the AI review checked this same validator finding on TC-000084 and rejected it (high confidence): Step 2 is the Purchase reversal/void (Transaction Type 8) of the card-read purchase of step 1, not a new card read. A void passes only the account number and the expiration date (Appendix J note 1) and follow-up transactions use truncated Track 2 (Section 10.1.1.2, ATL105 2026-3, PDF p.79), so Card Discretionary Block Data is the first 4 digits of the step 1 track data, the YYMM expiry (TC-000084: 271120104617719 -> 2711). The validator did not know the leg role void and took the step for a new purchase - fixed in the validator on 25-11-2026. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 4 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000953](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L953) | BR1_TS174_TC1 | SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined |
| [TC-000961](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L961) | BR1_TS11_TC3 | EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined |
| [TC-000962](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L962) | BR1_TS21_TC1 | EMV Contact Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined |
| [TC-000970](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L970) | BR1_TS2_TC2 | EMV Contactless Chip Purchase/Capture Required field Prompt Code omitted → declined |

</details>

<a id="p15"></a>

### 15. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 10 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 7](MasterCard_Credit_Defect_Demo_Sheet.md#d7)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-000438** (BR1_TS11_TC22) - EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved ([test case line 438](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L438)) |
| **Test data** | step 1: [TD-TC-000438.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json) · **step 2: [TD-TC-000438.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-000438.step2.totals.json line 20](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `AO  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'AO  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-000438.step2.totals.json`):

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
| [TC-000460](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L460) | BR1_TS12_TC19 | EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000484](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L484) | BR1_TS13_TC21 | Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000503](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L503) | BR1_TS14_TC17 | Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000522](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L522) | BR1_TS15_TC17 | Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000541](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L541) | BR1_TS16_TC17 | Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000561](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L561) | BR1_TS17_TC18 | Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000580](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L580) | BR1_TS18_TC17 | Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000594](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L594) | BR1_TS19_TC12 | Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |
| [TC-000624](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L624) | BR1_TS20_TC13 | Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p16"></a>

### 16. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 7](MasterCard_Credit_Defect_Demo_Sheet.md#d7)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-000343** (BR1_TS7_TC44) - Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved ([test case line 343](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L343)) |
| **Test data** | **step 1: [TD-TC-000343.json](../run_set_24_11_mastercard/test_data/TD-TC-000343.json)** |
| **Where is the issue** | step 1, [TD-TC-000343.json line 27](../run_set_24_11_mastercard/test_data/TD-TC-000343.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 056` |
| **Expected** | Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). |

**The test data lines - actual, then expected** (`TD-TC-000343.json`):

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

<a id="p17"></a>

### 17. Encrypted PIN Block Data is not a DUKPT KSN + PIN block (Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 6 · **Priority:** High · **Defect id:** D-02 / X_PIN_BLOCK_FORMAT · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 8](MasterCard_Credit_Defect_Demo_Sheet.md#d8)

**In simple words:** Optional fields of the standard message block (Segment 100) are filled although their condition does not apply, or with a value that does not have the field's format - for example an Approval Number on a new authorization, or a value in the PIN block field that is not a PIN block.

| Example | |
|---|---|
| **Test case** | **TC-000078** (BR1_TS2_TC27) - EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved ([test case line 78](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L78)) |
| **Test data** | **step 1: [TD-TC-000078.json](../run_set_24_11_mastercard/test_data/TD-TC-000078.json)** |
| **Where is the issue** | step 1, [TD-TC-000078.json line 16](../run_set_24_11_mastercard/test_data/TD-TC-000078.json#L16) → Standard Message Data Segment (Segment 100) → `EncryptedPINBlockData` - this is Element 33 of ATL105 |
| **Actual** | `RHWG3ZEF9CF7EWBQO0OE8HT3PTS45Z5E6OEN` |
| **Expected** | A real DUKPT KSN + PIN block, or leave it empty for credit. |
| **What is the issue** | Note: test_data_meta/TD-TC-000078.meta.json declares EncryptedPINBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Element 33 carries a 16- to 20-byte Key Serial Number plus a 16-byte PIN block (32-36 characters); 'RHWG3ZEF9CF7EWBQO0OE8HT3PTS45Z5E6OEN' has 36 characters. |

**The test data lines - actual, then expected** (`TD-TC-000078.json`):

```jsonc
// line 7 - actual
"SegmentLength": "119",
// expected
"SegmentLength": "119",  // I-01/D-02: recalculate: 070 + length of the real Terminal Identifier
// line 16 - actual
"EncryptedPINBlockData": "RHWG3ZEF9CF7EWBQO0OE8HT3PTS45Z5E6OEN",
// expected
"EncryptedPINBlockData": "",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-02: empty - 'RHWG3ZEF9CF7EWBQO0OE8HT3PTS45Z5E6OEN' is not a DUKPT KSN + PIN block; no online PIN on this credit request
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.375** (printed 13-42), Element 33 Encrypted PIN Block Data (Chapter 13): "For DUKPT PIN encryption, this is a 16- to 20-byte Key Serial Number (KSN) plus a 16-byte PIN block." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=375)
- **ATL105 2026-3, PDF p.375** (printed 13-42): definition of Element 33 Encrypted PIN Block Data (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=375)
- **ELEM-A-RULE-026** (compendium p.79): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28" - [open compendium](../ATL105_Reference_Compendium.pdf#page=79)
- **SEG-RULE-016** (compendium p.38): "Seg 100 Local Date and Local Time (F16, Elem 49) -> 10 bytes, local date/time of the preauthorized transaction. (p12-8)" - [open compendium](../ATL105_Reference_Compendium.pdf#page=38)
- **SEG-RULE-013** (compendium p.38): "Seg 100 PIN transaction using DUKPT -> Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block. (p12-7)" - [open compendium](../ATL105_Reference_Compendium.pdf#page=38)
- **ELEM-A-RULE-054** (compendium p.80): "Encrypted PIN Block Data (33) AN ≤36 = KSN (16–20) + PIN block (16); DUKPT; required for debit/EBT; not for completion; FS inserted if absent. p13-42" - [open compendium](../ATL105_Reference_Compendium.pdf#page=80)
- **Compendium p.63**: Element 33 Encrypted PIN Block Data, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=63)

**Note:** the AI review checked this same validator finding on TC-000040 and rejected it (medium confidence): The stand-in has the element's own layout (AN, 36 characters = a 20-character KSN + a 16-character PIN block); whether it is a real DUKPT block depends only on the value the client supplies, and neither the compendium nor the 2026-5 Element 33 text asks more of it. The finding's own text gives 36 characters, inside the 32-36 range. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 5 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000151](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L151) | BR1_TS3_TC45 | Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved |
| [TC-000196](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L196) | BR1_TS4_TC39 | Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved |
| [TC-000241](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L241) | BR1_TS5_TC40 | Manual / Keyed Purchase/Capture on a POS terminal with online pin → approved |
| [TC-000291](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L291) | BR1_TS6_TC45 | Chip Fallback Purchase/Capture on a POS terminal with online pin → approved |
| [TC-000384](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L384) | BR1_TS8_TC38 | Contactless Mobile Commerce Device Purchase/Capture on a POS terminal with online pin → approved |

</details>

<a id="p18"></a>

### 18. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 279 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 16](MasterCard_Credit_Defect_Demo_Sheet.md#d16)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-000030** (BR1_TS1_TC36) - EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved ([test case line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) |
| **Test data** | step 1: [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json) · step 2: [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the void step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |
| **AI review** | **CONFIRMED** (medium): Element 83 defines 0 Approved - Purchase/Capture and 2 Approved - Authorization only; 2 does not fit a purchase reversal and the spec names no reversal-specific code, so the test cannot pass or fail on one stated code until BUYPASS confirms it. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

<details><summary>The other 278 test cases with the same defect (ids only - click to open)</summary>

TC-000028 (BR1_TS1_TC34), TC-000029 (BR1_TS1_TC35), TC-000032 (BR1_TS1_TC38), TC-000034 (BR1_TS1_TC40), TC-000035 (BR1_TS1_TC41), TC-000036 (BR1_TS1_TC42), TC-000037 (BR1_TS1_TC43), TC-000038 (BR1_TS1_TC44), TC-000082 (BR1_TS2_TC31), TC-000083 (BR1_TS2_TC32), TC-000084 (BR1_TS2_TC33), TC-000086 (BR1_TS2_TC35), TC-000088 (BR1_TS2_TC37), TC-000089 (BR1_TS2_TC38), TC-000090 (BR1_TS2_TC39), TC-000091 (BR1_TS2_TC40), TC-000092 (BR1_TS2_TC41), TC-000108 (BR1_TS3_TC2), TC-000109 (BR1_TS3_TC3), TC-000139 (BR1_TS3_TC33), TC-000140 (BR1_TS3_TC34), TC-000141 (BR1_TS3_TC35), TC-000143 (BR1_TS3_TC37), TC-000145 (BR1_TS3_TC39), TC-000146 (BR1_TS3_TC40), TC-000147 (BR1_TS3_TC41), TC-000148 (BR1_TS3_TC42), TC-000149 (BR1_TS3_TC43), TC-000157 (BR1_TS3_TC51), TC-000184 (BR1_TS4_TC27), TC-000185 (BR1_TS4_TC28), TC-000186 (BR1_TS4_TC29), TC-000188 (BR1_TS4_TC31), TC-000190 (BR1_TS4_TC33), TC-000191 (BR1_TS4_TC34), TC-000192 (BR1_TS4_TC35), TC-000193 (BR1_TS4_TC36), TC-000194 (BR1_TS4_TC37), TC-000229 (BR1_TS5_TC28), TC-000230 (BR1_TS5_TC29), TC-000231 (BR1_TS5_TC30), TC-000233 (BR1_TS5_TC32), TC-000235 (BR1_TS5_TC34), TC-000236 (BR1_TS5_TC35), TC-000237 (BR1_TS5_TC36), TC-000238 (BR1_TS5_TC37), TC-000239 (BR1_TS5_TC38), TC-000279 (BR1_TS6_TC33), TC-000280 (BR1_TS6_TC34), TC-000281 (BR1_TS6_TC35), TC-000283 (BR1_TS6_TC37), TC-000285 (BR1_TS6_TC39), TC-000286 (BR1_TS6_TC40), TC-000287 (BR1_TS6_TC41), TC-000288 (BR1_TS6_TC42), TC-000289 (BR1_TS6_TC43), TC-000300 (BR1_TS7_TC1), TC-000327 (BR1_TS7_TC28), TC-000328 (BR1_TS7_TC29), TC-000329 (BR1_TS7_TC30), TC-000331 (BR1_TS7_TC32), TC-000333 (BR1_TS7_TC34), TC-000334 (BR1_TS7_TC35), TC-000335 (BR1_TS7_TC36), TC-000336 (BR1_TS7_TC37), TC-000337 (BR1_TS7_TC38), TC-000372 (BR1_TS8_TC26), TC-000373 (BR1_TS8_TC27), TC-000374 (BR1_TS8_TC28), TC-000376 (BR1_TS8_TC30), TC-000378 (BR1_TS8_TC32), TC-000379 (BR1_TS8_TC33), TC-000380 (BR1_TS8_TC34), TC-000381 (BR1_TS8_TC35), TC-000382 (BR1_TS8_TC36), TC-000390 (BR1_TS9_TC2), TC-000391 (BR1_TS9_TC3), TC-000398 (BR1_TS9_TC10), TC-000399 (BR1_TS9_TC11), TC-000400 (BR1_TS9_TC12), TC-000401 (BR1_TS9_TC13), TC-000402 (BR1_TS9_TC14), TC-000403 (BR1_TS9_TC15), TC-000412 (BR1_TS10_TC7), TC-000413 (BR1_TS10_TC8), TC-000414 (BR1_TS10_TC9), TC-000415 (BR1_TS10_TC10), TC-000416 (BR1_TS10_TC11), TC-000417 (BR1_TS10_TC12), TC-000426 (BR1_TS11_TC10), TC-000430 (BR1_TS11_TC14), TC-000434 (BR1_TS11_TC18), TC-000435 (BR1_TS11_TC19), TC-000436 (BR1_TS11_TC20), TC-000448 (BR1_TS12_TC7), TC-000452 (BR1_TS12_TC11), TC-000456 (BR1_TS12_TC15), TC-000457 (BR1_TS12_TC16), TC-000458 (BR1_TS12_TC17), TC-000464 (BR1_TS13_TC1), TC-000466 (BR1_TS13_TC3), TC-000474 (BR1_TS13_TC11), TC-000478 (BR1_TS13_TC15), TC-000480 (BR1_TS13_TC17), TC-000481 (BR1_TS13_TC18), TC-000482 (BR1_TS13_TC19), TC-000493 (BR1_TS14_TC7), TC-000497 (BR1_TS14_TC11), TC-000499 (BR1_TS14_TC13), TC-000500 (BR1_TS14_TC14), TC-000501 (BR1_TS14_TC15), TC-000512 (BR1_TS15_TC7), TC-000516 (BR1_TS15_TC11), TC-000518 (BR1_TS15_TC13), TC-000519 (BR1_TS15_TC14), TC-000520 (BR1_TS15_TC15), TC-000531 (BR1_TS16_TC7), TC-000535 (BR1_TS16_TC11), TC-000537 (BR1_TS16_TC13), TC-000538 (BR1_TS16_TC14), TC-000539 (BR1_TS16_TC15), TC-000551 (BR1_TS17_TC8), TC-000555 (BR1_TS17_TC12), TC-000557 (BR1_TS17_TC14), TC-000558 (BR1_TS17_TC15), TC-000559 (BR1_TS17_TC16), TC-000570 (BR1_TS18_TC7), TC-000574 (BR1_TS18_TC11), TC-000576 (BR1_TS18_TC13), TC-000577 (BR1_TS18_TC14), TC-000578 (BR1_TS18_TC15), TC-000588 (BR1_TS19_TC6), TC-000590 (BR1_TS19_TC8), TC-000591 (BR1_TS19_TC9), TC-000592 (BR1_TS19_TC10), TC-000597 (BR1_TS19_TC15), TC-000598 (BR1_TS19_TC16), TC-000599 (BR1_TS19_TC17), TC-000600 (BR1_TS19_TC18), TC-000601 (BR1_TS19_TC19), TC-000602 (BR1_TS19_TC20), TC-000603 (BR1_TS19_TC21), TC-000604 (BR1_TS19_TC22), TC-000605 (BR1_TS19_TC23), TC-000618 (BR1_TS20_TC7), TC-000620 (BR1_TS20_TC9), TC-000621 (BR1_TS20_TC10), TC-000622 (BR1_TS20_TC11), TC-000627 (BR1_TS21_TC2), TC-000628 (BR1_TS21_TC3), TC-000629 (BR1_TS21_TC4), TC-000630 (BR1_TS21_TC5), TC-000631 (BR1_TS21_TC6), TC-000632 (BR1_TS21_TC7), TC-000633 (BR1_TS21_TC8), TC-000634 (BR1_TS21_TC9), TC-000636 (BR1_TS22_TC1), TC-000637 (BR1_TS22_TC2), TC-000638 (BR1_TS22_TC3), TC-000639 (BR1_TS22_TC4), TC-000640 (BR1_TS22_TC5), TC-000641 (BR1_TS22_TC6), TC-000642 (BR1_TS22_TC7), TC-000643 (BR1_TS22_TC8), TC-000645 (BR1_TS23_TC1), TC-000646 (BR1_TS23_TC2), TC-000647 (BR1_TS23_TC3), TC-000648 (BR1_TS23_TC4), TC-000649 (BR1_TS23_TC5), TC-000650 (BR1_TS23_TC6), TC-000651 (BR1_TS23_TC7), TC-000653 (BR1_TS24_TC1), TC-000654 (BR1_TS24_TC2), TC-000655 (BR1_TS24_TC3), TC-000656 (BR1_TS24_TC4), TC-000657 (BR1_TS24_TC5), TC-000658 (BR1_TS24_TC6), TC-000659 (BR1_TS24_TC7), TC-000660 (BR1_TS24_TC8), TC-000661 (BR1_TS24_TC9), TC-000663 (BR1_TS25_TC1), TC-000664 (BR1_TS25_TC2), TC-000665 (BR1_TS25_TC3), TC-000666 (BR1_TS25_TC4), TC-000667 (BR1_TS25_TC5), TC-000668 (BR1_TS25_TC6), TC-000669 (BR1_TS25_TC7), TC-000671 (BR1_TS26_TC1), TC-000672 (BR1_TS26_TC2), TC-000673 (BR1_TS26_TC3), TC-000674 (BR1_TS26_TC4), TC-000675 (BR1_TS26_TC5), TC-000676 (BR1_TS26_TC6), TC-000677 (BR1_TS26_TC7), TC-000679 (BR1_TS27_TC1), TC-000680 (BR1_TS27_TC2), TC-000681 (BR1_TS27_TC3), TC-000682 (BR1_TS27_TC4), TC-000683 (BR1_TS27_TC5), TC-000684 (BR1_TS27_TC6), TC-000685 (BR1_TS27_TC7), TC-000687 (BR1_TS28_TC1), TC-000688 (BR1_TS28_TC2), TC-000689 (BR1_TS28_TC3), TC-000690 (BR1_TS28_TC4), TC-000691 (BR1_TS28_TC5), TC-000692 (BR1_TS28_TC6), TC-000693 (BR1_TS28_TC7), TC-000695 (BR1_TS29_TC3), TC-000696 (BR1_TS29_TC4), TC-000697 (BR1_TS29_TC5), TC-000699 (BR1_TS30_TC1), TC-000700 (BR1_TS30_TC2), TC-000701 (BR1_TS30_TC3), TC-000703 (BR1_TS31_TC1), TC-000704 (BR1_TS31_TC2), TC-000706 (BR1_TS32_TC1), TC-000707 (BR1_TS32_TC2), TC-000709 (BR1_TS33_TC1), TC-000710 (BR1_TS33_TC2), TC-000712 (BR1_TS34_TC1), TC-000713 (BR1_TS34_TC2), TC-000715 (BR1_TS35_TC1), TC-000716 (BR1_TS35_TC2), TC-000718 (BR1_TS36_TC1), TC-000719 (BR1_TS36_TC2), TC-000752 (BR1_TS147_TC5), TC-000758 (BR1_TS148_TC5), TC-000764 (BR1_TS149_TC3), TC-000769 (BR1_TS150_TC3), TC-000774 (BR1_TS151_TC3), TC-000779 (BR1_TS152_TC3), TC-000784 (BR1_TS153_TC3), TC-000801 (BR1_TS161_TC3), TC-000802 (BR1_TS162_TC1), TC-000803 (BR1_TS163_TC1), TC-000804 (BR1_TS164_TC1), TC-000805 (BR1_TS165_TC1), TC-000806 (BR1_TS166_TC1), TC-000807 (BR1_TS167_TC1), TC-000811 (BR1_TS168_TC5), TC-000812 (BR1_TS168_TC6), TC-000821 (BR1_TS169_TC4), TC-000822 (BR1_TS169_TC5), TC-000831 (BR1_TS170_TC4), TC-000832 (BR1_TS170_TC5), TC-000840 (BR1_TS171_TC4), TC-000841 (BR1_TS171_TC5), TC-000849 (BR1_TS172_TC4), TC-000850 (BR1_TS172_TC5), TC-000856 (BR1_TS173_TC3), TC-000860 (BR1_TS173_TC7), TC-000864 (BR1_TS173_TC11), TC-000867 (BR1_TS174_TC3), TC-000871 (BR1_TS174_TC7), TC-000875 (BR1_TS174_TC11), TC-000877 (BR1_TS175_TC2), TC-000879 (BR1_TS175_TC4), TC-000882 (BR1_TS175_TC7), TC-000886 (BR1_TS175_TC11), TC-000888 (BR1_TS175_TC13), TC-000891 (BR1_TS176_TC2), TC-000895 (BR1_TS176_TC6), TC-000897 (BR1_TS176_TC8), TC-000900 (BR1_TS177_TC2), TC-000904 (BR1_TS177_TC6), TC-000906 (BR1_TS177_TC8), TC-000910 (BR1_TS178_TC3), TC-000911 (BR1_TS178_TC4), TC-000916 (BR1_TS179_TC3), TC-000917 (BR1_TS179_TC4), TC-000921 (BR1_TS180_TC2), TC-000922 (BR1_TS180_TC3), TC-000925 (BR1_TS181_TC2), TC-000926 (BR1_TS181_TC3), TC-000929 (BR1_TS182_TC2), TC-000930 (BR1_TS182_TC3), TC-000973 (BR1_TS29_TC1)

</details>

<a id="p19"></a>

### 19. Step 1 needs a partial-approval test card (Other points to confirm)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** Medium · **Defect id:** S-05 / PARTIAL_APPROVAL_PRECONDITION · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 17](MasterCard_Credit_Defect_Demo_Sheet.md#d17)

**In simple words:** A point the validator cannot decide from ATL105 alone; the finding says what BUYPASS or an SME must confirm.

| Example | |
|---|---|
| **Test case** | **TC-000030** (BR1_TS1_TC36) - EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved ([test case line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) |
| **Test data** | **step 1: [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json)** · step 2: [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) → `step 1 expected Response Code` |
| **Actual** | `step 1 expected Response Code` = `null` |
| **Expected** | Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input'). |
| **What is the issue** | Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00. |
| **AI review** | **CONFIRMED** (high): Response Code F needs the network to approve less than the requested 15.00, which only a client test card or simulator rule can produce; the test case lists the same open item and is correctly needs_client_input. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "This information is returned when a Partial Approval Indicator value of 1 is sent in Partial Approval Indicator (Element No. 121)." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "F Approved—Partial approval" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.433** (printed 13-100), Element 121 Partial Approval Indicator (Chapter 13): "the network can approve an amount that is less than the amount in the Authorization request" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=433)

The validator reports the same finding for 41 more test cases; they were not reviewed one by one, so they are points to confirm with BUYPASS / SME in the technical sheet.

<a id="p20"></a>

### 20. Same request as another test case (difference only on the device / response side)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** Medium · **Defect id:** C-08 / X_SAME_REQUEST · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 21](MasterCard_Credit_Defect_Demo_Sheet.md#d21)

**In simple words:** Two test cases send exactly the same request (only the Sequence Number differs). Any difference between them can only come from the device or the response side.

| Example | |
|---|---|
| **Test case** | **TC-000111** (BR1_TS3_TC5) - Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 111](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L111)) |
| **Test data** | **step 1: [TD-TC-000111.json](../run_set_24_11_mastercard/test_data/TD-TC-000111.json)** |
| **Where is the issue** | TD-TC-000111.json vs TD-TC-000110.json |
| **Actual** | `expected 0 vs 0` |
| **Expected** | Check the difference on the device / in the response; optionally use another card. |
| **What is the issue** | Apart from the Sequence Number the message is identical to TC-000110 (all segments compared). TC-000110 expects 0; this test expects 0. What makes the two tests different is not in the message sent to BUYPASS. |
| **AI review** | **CONFIRMED** (high): Every request of the run sends Table 005, so the variant that claims to send it sends exactly what the happy path sends; what makes the two tests different is not in the message. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

The validator reports the same finding for 93 more test cases; they were not reviewed one by one, so they are points to confirm with BUYPASS / SME in the technical sheet.

<a id="p21"></a>

### 21. The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 50 · **Priority:** Low · **Defect id:** Q-04 / QUOTE_CONTEXT · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 23](MasterCard_Credit_Defect_Demo_Sheet.md#d23)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-000030** (BR1_TS1_TC36) - EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved ([test case line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) |
| **Test data** | step 1: [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json) · step 2: [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." |
| **Expected** | Cite Section 10.1.2.1 Partial Approval Transaction, 2026-5 PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card. |
| **What is the issue** | The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), 2026-5 PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85)
- **ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82)

<details><summary>The other 49 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000031](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L31) | BR1_TS1_TC37 | EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-000035](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L35) | BR1_TS1_TC41 | EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000084](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L84) | BR1_TS2_TC33 | EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-000085](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L85) | BR1_TS2_TC34 | EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-000089](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L89) | BR1_TS2_TC38 | EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000141](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141) | BR1_TS3_TC35 | Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-000142](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L142) | BR1_TS3_TC36 | Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-000146](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L146) | BR1_TS3_TC40 | Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000186](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L186) | BR1_TS4_TC29 | Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-000187](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L187) | BR1_TS4_TC30 | Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-000191](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L191) | BR1_TS4_TC34 | Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000231](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L231) | BR1_TS5_TC30 | Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-000232](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L232) | BR1_TS5_TC31 | Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-000236](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L236) | BR1_TS5_TC35 | Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000281](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L281) | BR1_TS6_TC35 | Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-000282](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L282) | BR1_TS6_TC36 | Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-000286](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L286) | BR1_TS6_TC40 | Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000329](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L329) | BR1_TS7_TC30 | Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-000330](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L330) | BR1_TS7_TC31 | Credential on File Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-000334](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L334) | BR1_TS7_TC35 | Credential on File Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000374](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L374) | BR1_TS8_TC28 | Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved |
| [TC-000375](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L375) | BR1_TS8_TC29 | Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved |
| [TC-000379](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L379) | BR1_TS8_TC33 | Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved |
| [TC-000430](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L430) | BR1_TS11_TC14 | EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000431](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L431) | BR1_TS11_TC15 | EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000452](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L452) | BR1_TS12_TC11 | EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000453](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L453) | BR1_TS12_TC12 | EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000478](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L478) | BR1_TS13_TC15 | Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000479](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L479) | BR1_TS13_TC16 | Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000497](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L497) | BR1_TS14_TC11 | Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000498](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L498) | BR1_TS14_TC12 | Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000516](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L516) | BR1_TS15_TC11 | Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000517](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L517) | BR1_TS15_TC12 | Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000535](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L535) | BR1_TS16_TC11 | Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000536](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L536) | BR1_TS16_TC12 | Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000555](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L555) | BR1_TS17_TC12 | Credential on File Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000556](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L556) | BR1_TS17_TC13 | Credential on File Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000574](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L574) | BR1_TS18_TC11 | Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000575](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L575) | BR1_TS18_TC12 | Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000860](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L860) | BR1_TS173_TC7 | SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000861](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L861) | BR1_TS173_TC8 | SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000871](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L871) | BR1_TS174_TC7 | SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000872](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L872) | BR1_TS174_TC8 | SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000886](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L886) | BR1_TS175_TC11 | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000887](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L887) | BR1_TS175_TC12 | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000895](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L895) | BR1_TS176_TC6 | SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000896](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L896) | BR1_TS176_TC7 | SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |
| [TC-000904](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L904) | BR1_TS177_TC6 | SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved |
| [TC-000905](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L905) | BR1_TS177_TC7 | SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved |

</details>

<a id="p22"></a>

### 22. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 43 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 23](MasterCard_Credit_Defect_Demo_Sheet.md#d23)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-000002** (BR1_TS1_TC8) - EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved ([test case line 2](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L2)) |
| **Test data** | step 1: [TD-TC-000002.json](../run_set_24_11_mastercard/test_data/TD-TC-000002.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 2](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L2)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 42 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000008](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L8) | BR1_TS1_TC14 | EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-000009](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L9) | BR1_TS1_TC15 | EMV Contact Chip Purchase/Capture with Country Subdivision → approved |
| [TC-000018](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L18) | BR1_TS1_TC24 | EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-000055](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L55) | BR1_TS2_TC4 | EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-000061](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L61) | BR1_TS2_TC10 | EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-000062](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L62) | BR1_TS2_TC11 | EMV Contactless Chip Purchase/Capture with Country Subdivision → approved |
| [TC-000071](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L71) | BR1_TS2_TC20 | EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-000111](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L111) | BR1_TS3_TC5 | Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-000117](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L117) | BR1_TS3_TC11 | Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-000128](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L128) | BR1_TS3_TC22 | Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-000159](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L159) | BR1_TS4_TC2 | Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-000165](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L165) | BR1_TS4_TC8 | Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved |
| [TC-000173](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L173) | BR1_TS4_TC16 | Contactless Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-000203](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L203) | BR1_TS5_TC2 | Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-000209](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L209) | BR1_TS5_TC8 | Manual / Keyed Purchase/Capture with Country Subdivision → approved |
| [TC-000217](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L217) | BR1_TS5_TC16 | Manual / Keyed Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-000225](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L225) | BR1_TS5_TC24 | Manual / Keyed Purchase/Capture with incremental = incremental → approved |
| [TC-000249](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L249) | BR1_TS6_TC3 | Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-000255](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L255) | BR1_TS6_TC9 | Chip Fallback Purchase/Capture with Country Subdivision → approved |
| [TC-000268](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L268) | BR1_TS6_TC22 | Chip Fallback Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-000300](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L300) | BR1_TS7_TC1 | Credential on File Purchase/Capture, then Purchase Reversal (Purchase Reversal with Suspected Fraud Reversal Indicator Information) → approved |
| [TC-000303](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L303) | BR1_TS7_TC4 | Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-000309](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L309) | BR1_TS7_TC10 | Credential on File Purchase/Capture with Country Subdivision → approved |
| [TC-000317](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L317) | BR1_TS7_TC18 | Credential on File Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-000348](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L348) | BR1_TS8_TC2 | Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved |
| [TC-000354](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L354) | BR1_TS8_TC8 | Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved |
| [TC-000362](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L362) | BR1_TS8_TC16 | Contactless Mobile Commerce Device Purchase/Capture via the alternate path for Sub Table ID "23" → approved |
| [TC-000597](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L597) | BR1_TS19_TC15 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides |
| [TC-000598](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L598) | BR1_TS19_TC16 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns N (Neither ZIP nor address match) → issuer_decides |
| [TC-000599](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L599) | BR1_TS19_TC17 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns R (System unavailabl e, retry) → issuer_decides |
| [TC-000600](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L600) | BR1_TS19_TC18 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns S (AVS not supported) → issuer_decides |
| [TC-000601](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L601) | BR1_TS19_TC19 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns U (Information not available) → issuer_decides |
| [TC-000602](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L602) | BR1_TS19_TC20 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns W (For U.S., 9-digit ZIP matches, address does not. For non- US, ZIP matches, address does not) → issuer_decides |
| [TC-000603](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L603) | BR1_TS19_TC21 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns X (For U.S., all digits match. For non-U.S., ZIP and address match) → issuer_decides |
| [TC-000604](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L604) | BR1_TS19_TC22 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns Y (Address & 5-digit ZIP match) → issuer_decides |
| [TC-000605](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L605) | BR1_TS19_TC23 | Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns Z (5-digit ZIP matches, address does not) → issuer_decides |
| [TC-000730](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L730) | BR1_TS51_TC2 | SAMPLE Hospitality POS Manual / Keyed Purchase/Capture with incremental = incremental → approved |
| [TC-000909](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L909) | BR1_TS178_TC2 | SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-000915](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L915) | BR1_TS179_TC2 | SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved |
| [TC-000960](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L960) | BR1_TS1_TC3 | EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined |
| [TC-000961](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L961) | BR1_TS11_TC3 | EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined |
| [TC-000962](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L962) | BR1_TS21_TC1 | EMV Contact Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined |

</details>

<a id="p23"></a>

### 23. The citation of the rule gives no ATL105 page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 23 · **Priority:** Low · **Defect id:** Q-01 / QUOTE_NO_PAGE · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 23](MasterCard_Credit_Defect_Demo_Sheet.md#d23)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-000946** (BR1_TS9_TC1) - Manual / Keyed Mail/Phone Purchase Required field Partial Approval Indicator omitted → declined ([test case line 946](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L946)) |
| **Test data** | step 1: [TD-TC-000946.json](../run_set_24_11_mastercard/test_data/TD-TC-000946.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 946](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L946)) → `spec_basis[3]` |
| **Actual** | `spec_basis[3]` = `p.None: "Partial Approval Indicator: N max 1"` |
| **Expected** | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| **What is the issue** | The spec_basis entry quotes "Partial Approval Indicator: N max 1" with page = null, so it cannot be traced to ATL105. The text is a summary of the element's attributes, not an ATL105 sentence. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 22 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000947](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L947) | BR1_TS11_TC2 | EMV Contact Chip Authorization Only Partial Approval Indicator value not in its documented valid values → declined |
| [TC-000949](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949) | BR1_TS11_TC1 | EMV Contact Chip Authorization Only Required field EMV Chip Data Length sent empty → declined |
| [TC-000951](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L951) | BR1_TS168_TC1 | SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Product Amount contains a character outside its character type (N) → declined |
| [TC-000952](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952) | BR1_TS175_TC1 | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined |
| [TC-000953](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L953) | BR1_TS174_TC1 | SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined |
| [TC-000954](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L954) | BR1_TS147_TC2 | SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Product Code contains a character outside its character type (N) → declined |
| [TC-000955](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L955) | BR1_TS173_TC1 | SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-000956](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L956) | BR1_TS1_TC1 | EMV Contact Chip Purchase/Capture Required field EMV Chip Data omitted → declined |
| [TC-000957](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L957) | BR1_TS1_TC2 | EMV Contact Chip Purchase/Capture EMV Chip Data one byte over its documented maximum length → declined |
| [TC-000959](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L959) | BR1_TS2_TC1 | EMV Contactless Chip Purchase/Capture CA Public Key File Checksum exactly at its documented maximum length (25 bytes) is accepted → approved |
| [TC-000960](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L960) | BR1_TS1_TC3 | EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined |
| [TC-000961](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L961) | BR1_TS11_TC3 | EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined |
| [TC-000962](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L962) | BR1_TS21_TC1 | EMV Contact Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined |
| [TC-000964](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L964) | BR1_TS161_TC1 | SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Purchase Code one byte over its documented maximum length (16) → declined |
| [TC-000965](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L965) | BR1_TS148_TC2 | SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Information Byte value not in its documented valid values → declined |
| [TC-000966](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L966) | BR1_TS157_TC1 | SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only Required field Information Byte omitted → declined |
| [TC-000967](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L967) | BR1_TS161_TC2 | SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Information Byte sent empty → declined |
| [TC-000968](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L968) | BR1_TS147_TC1 | SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Additional Information exactly at its documented maximum length (984 bytes) is accepted → approved |
| [TC-000969](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L969) | BR1_TS1_TC4 | EMV Contact Chip Purchase/Capture EMV Card Sequence Number value not in its documented valid values → declined |
| [TC-000970](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L970) | BR1_TS2_TC2 | EMV Contactless Chip Purchase/Capture Required field Prompt Code omitted → declined |
| [TC-000971](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L971) | BR1_TS148_TC1 | SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Loyalty Track 2 Data one byte over its documented maximum length (38) → declined |
| [TC-000973](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973) | BR1_TS29_TC1 | EMV Contact Chip Balance Inquiry Information Byte exactly at its documented maximum length (1 bytes) is accepted → approved |

</details>

<a id="p24"></a>

### 24. Cited Segment 153 rule is for Table 006 on subsequent transactions (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 13 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_CONTEXT · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 23](MasterCard_Credit_Defect_Demo_Sheet.md#d23)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-000025** (BR1_TS1_TC31) - EMV Contact Chip Purchase/Capture with incremental = completion → approved ([test case line 25](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L25)) |
| **Test data** | step 1: [TD-TC-000025.json](../run_set_24_11_mastercard/test_data/TD-TC-000025.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 25](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L25)) → `spec_basis[2]` |
| **Actual** | `spec_basis[2]` = p.312: "This data is applicable only to subsequent transactions (Example: Reversal, Completion, Cancellation)." |
| **Expected** | Cite the Segment 153 layout (p.310) as the basis. |
| **What is the issue** | The quote is the description of Network Token PAN Indicator (Table 006), which applies only to subsequent transactions. This test sends an original transaction and does not send Table 006. |

**Check it by hand:**

- Not word for word in the 2026-3 PDF (text of a later release): **ATL105 2026-5, PDF p.312** (printed 12-95), Section 12.38 Network Token Data Request Segment: "This data is applicable only to subsequent transactions (Example: Reversal, Completion, Cancellation)." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf#page=312)
- **ATL105 2026-3, PDF p.307** (printed 12-93), Section 12.38 Network Token Data Request Segment: "All or some of the Network Token sub-segment data is specified below. Data is in <tag><len><data> format." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=307)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 006 Currency Code (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.228**: Table 006 Currency Code, the table in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=228)

<details><summary>The other 12 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-000079](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L79) | BR1_TS2_TC28 | EMV Contactless Chip Purchase/Capture with incremental = completion → approved |
| [TC-000135](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L135) | BR1_TS3_TC29 | Magnetic Stripe Purchase/Capture with incremental = completion → approved |
| [TC-000180](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L180) | BR1_TS4_TC23 | Contactless Magnetic Stripe Purchase/Capture with incremental = completion → approved |
| [TC-000224](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L224) | BR1_TS5_TC23 | Manual / Keyed Purchase/Capture with incremental = completion → approved |
| [TC-000276](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L276) | BR1_TS6_TC30 | Chip Fallback Purchase/Capture with incremental = completion → approved |
| [TC-000369](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L369) | BR1_TS8_TC23 | Contactless Mobile Commerce Device Purchase/Capture with incremental = completion → approved |
| [TC-000396](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L396) | BR1_TS9_TC8 | Manual / Keyed Mail/Phone Purchase with incremental = completion → approved |
| [TC-000810](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L810) | BR1_TS168_TC4 | SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with incremental = completion → approved |
| [TC-000820](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L820) | BR1_TS169_TC3 | SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with incremental = completion → approved |
| [TC-000830](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L830) | BR1_TS170_TC3 | SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture with incremental = completion → approved |
| [TC-000839](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L839) | BR1_TS171_TC3 | SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture with incremental = completion → approved |
| [TC-000848](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L848) | BR1_TS172_TC3 | SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture with incremental = completion → approved |

</details>

<a id="p25"></a>

### 25. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 23](MasterCard_Credit_Defect_Demo_Sheet.md#d23)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-000958** (BR1_TS1_TC6) - EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 958](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L958)) |
| **Test data** | step 1: [TD-TC-000958.json](../run_set_24_11_mastercard/test_data/TD-TC-000958.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 958](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L958)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-5 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

<a id="p26"></a>

### 26. Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-02 / CITATION_OUTDATED_PAGE · technical details: [MasterCard_Credit_Defect_Demo_Sheet.md - Defect 23](MasterCard_Credit_Defect_Demo_Sheet.md#d23)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-000960** (BR1_TS1_TC3) - EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined ([test case line 960](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L960)) |
| **Test data** | step 1: [TD-TC-000960.json](../run_set_24_11_mastercard/test_data/TD-TC-000960.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 960](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L960)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step` |
| **Actual** | `request -> Variable Information Data Segment -> Variable Information (source_page), every step` = `null` |
| **Expected** | Change the cited page from 246 to 555. The data values are not affected. |
| **What is the issue** | The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-5, 2026-5 PDF p.246 (printed 12-29) does not contain it; it is on 2026-5 PDF p.555 (printed Appendix I-6). |

**Check it by hand:**

- **ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **ATL105 2026-3, PDF p.419** (printed 13-86): definition of Element 113 Variable Information (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=419)
- **ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548)
- **Compendium p.92**: Element 113 Variable Information, the field in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=92)
- **Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](../ATL105_Reference_Compendium.pdf#page=228)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `run_set_24_11_mastercard:main:20261125-183353-e77f1d` (validated 2026-11-25T18:34, status `finalized`).
- Only defects are listed. Not listed here: 8 points to confirm with BUYPASS / SME (304 test cases), 6 kinds of value awaited from the client or at run time (972 test cases), 7 findings the AI review checked and rejected (10 test cases), 648 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [MasterCard_Credit_Defect_Demo_Sheet.md](MasterCard_Credit_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key run_set_24_11_mastercard:main:20261125-183353-e77f1d`
