# PayPoint Stored Value run 65BR-27-11 - defects explained simply

This is the easy-read version of [PayPoint_Stored_Value_Defect_Demo_Sheet.md](PayPoint_Stored_Value_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `paypoint_stored_value`, main part, 542 test cases · run key `paypoint_stored_value:main:20261130-170143-368849` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**14 defects** in 539 test cases of the 542 test cases of this part · priority High 11 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p1) | High | TC-032551 | 59 | confirmed |
| 2 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p2) | High | TC-033108 | 1 | confirmed |
| 3 | [Totals Request does not match the transactions of the flow](#p3) | High | TC-032496 | 32 | confirmed |
| 4 | [Positive boundary test: the value is not at the documented limit or is not a valid value](#p4) | High | TC-033118 | 1 | confirmed |
| 5 | [CardLabel - new defect found by the AI review](#p5) | High | TC-032496 | - | found by the AI review |
| 6 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-032485 | 124 | not reviewed - the same finding was rejected on TC-032484 |
| 7 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p7) | High | TC-032584 | 12 | not reviewed - the same finding was rejected on TC-032583 |
| 8 | [The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)](#p8) | High | TC-033117 | 1 | not reviewed |
| 9 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-032488 | 415 | not reviewed - the same finding was rejected on TC-032483 |
| 10 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-032587 | 44 | not reviewed - the same finding was rejected on TC-032582 |
| 11 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-032683 | 7 | not reviewed - the same finding was rejected on TC-032643 |
| 12 | [Expected Response Code not stated for a step, or several codes accepted](#p12) | Medium | TC-032489 | 208 | not reviewed - the same finding was sent to BUYPASS / SME on TC-032496 |
| 13 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p13) | Low | TC-032615 | 36 | not reviewed |
| 14 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p14) | Low | TC-033116 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 59 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 1](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-032551** (BR52_TS5_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) ([test case line 65](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L65)) |
| **Test data** | step 1: [TD-TC-032551.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032551.step1.purchase.json) · **step 2: [TD-TC-032551.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032551.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-032551.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032551.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0828` |
| **Expected** | `CardDiscretionaryBlockData` = `2808` - the expiry as YYMM (the original's MMYY `0828` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Note: test_data_meta/TD-TC-032551.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0828' (August 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2808'; the file repeats '0828', which read as YYMM is month '28' - not a valid month. |
| **AI review** | **CONFIRMED** (medium): Worklist main E3: Opened TD-TC-032551.step1.purchase.json and TD-TC-032551.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0828) and repeats 0828, which read in the storage format YYMM is month 28 - not a valid month. The stored value card track support requirements give follow-on card data as Track 2 with the expiry in YYMM; the sidecar itself asks for the expiry as YYMM, and a declared stand-in must still be format-valid. |

**The test data lines - actual, then expected** (`TD-TC-032551.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0828",
// expected
"CardDiscretionaryBlockData": "2808",  // INFO: the wire message sends AccountNumber '=' this value: 5563622268789467=0828; D-16: expiry as YYMM - the original's MMYY 0828 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92)
- **ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.129** [AI review]: "followed by the 4-digit expiration date (Storage format:  YYMM)" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=129)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

<details><summary>The other 58 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-032552](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L66) | BR52_TS5_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032553](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L67) | BR52_TS5_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032554](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L68) | BR52_TS5_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032556](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L70) | BR52_TS5_TC7 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-032557](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L71) | BR52_TS5_TC8 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-032558](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L72) | BR52_TS5_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032559](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L73) | BR52_TS5_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032560](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L74) | BR52_TS5_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-032561](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L75) | BR52_TS5_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-032562](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L76) | BR52_TS5_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-032563](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L77) | BR52_TS5_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032567](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L80) | BR52_TS6_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032568](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L81) | BR52_TS6_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032569](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L82) | BR52_TS6_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032570](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L83) | BR52_TS6_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032572](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L85) | BR52_TS6_TC7 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-032573](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L86) | BR52_TS6_TC8 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-032574](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L87) | BR52_TS6_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032575](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L88) | BR52_TS6_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032576](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L89) | BR52_TS6_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-032577](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L90) | BR52_TS6_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-032578](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L91) | BR52_TS6_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-032579](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L92) | BR52_TS6_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032583](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L95) | BR52_TS7_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032584](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L96) | BR52_TS7_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032585](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L97) | BR52_TS7_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032586](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L98) | BR52_TS7_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032588](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L100) | BR52_TS7_TC7 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-032589](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L101) | BR52_TS7_TC8 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-032590](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L102) | BR52_TS7_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032591](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L103) | BR52_TS7_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032592](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L104) | BR52_TS7_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-032593](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L105) | BR52_TS7_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-032594](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L106) | BR52_TS7_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-032595](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L107) | BR52_TS7_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032775](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L271) | BR52_TS13_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032776](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L272) | BR52_TS13_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032781](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L276) | BR52_TS13_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved |
| [TC-032783](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L278) | BR52_TS13_TC17 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032784](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L279) | BR52_TS13_TC18 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032787](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L282) | BR52_TS13_TC21 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032788](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L283) | BR52_TS13_TC22 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-032808](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L299) | BR52_TS14_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032809](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L300) | BR52_TS14_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032814](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L304) | BR52_TS14_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-032816](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L306) | BR52_TS14_TC17 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032817](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L307) | BR52_TS14_TC18 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032820](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L310) | BR52_TS14_TC21 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032821](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L311) | BR52_TS14_TC22 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-032841](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L327) | BR52_TS15_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032842](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L328) | BR52_TS15_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032846](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L332) | BR52_TS15_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-032848](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L334) | BR52_TS15_TC17 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032849](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L335) | BR52_TS15_TC18 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032852](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L338) | BR52_TS15_TC21 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032853](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L339) | BR52_TS15_TC22 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-033071](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L503) | BR52_TS240_TC2 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033073](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L505) | BR52_TS241_TC2 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p2"></a>

### 2. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 2](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-033108** (BR52_TS61_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined ([test case line 533](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L533)) |
| **Test data** | **step 1: [TD-TC-033108.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-033108.json)** |
| **Where is the issue** | step 1, [TD-TC-033108.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-033108.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-033108.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Terminal Identifier omitted') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-033108.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type 'Q' = Recharge Card; Card Type '078' = see Appendix E.
// line 27 - actual
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-09: Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.; D-09: Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-t
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)
- **ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243)
- **ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561)
- **VARINFO-RULE-044** (compendium p.258) [AI review]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)
- **VARINFO-RULE-044** (compendium p.258): "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars pI-19" - [open compendium](../../ATL105_Reference_Compendium.pdf#page=258)
- **Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=232)

Only this test case has this defect.

<a id="p3"></a>

### 3. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 32 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 3](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-032496** (BR52_TS1_TC15) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-032496.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032496.step1.purchase.json) · step 2: [TD-TC-032496.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032496.step2.reversal.json) · **step 3: [TD-TC-032496.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032496.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-032496.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032496.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Leave out the CC bucket and send Grand Total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-032496.step3.totals.json`):

```jsonc
// line 5 - actual
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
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

<details><summary>The other 31 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-032497](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L15) | BR52_TS1_TC16 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032513](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L30) | BR52_TS2_TC16 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032514](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L31) | BR52_TS2_TC17 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032531](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L47) | BR52_TS3_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032532](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L48) | BR52_TS3_TC16 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032547](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L62) | BR52_TS4_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032548](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L63) | BR52_TS4_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032563](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L77) | BR52_TS5_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032564](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L78) | BR52_TS5_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032579](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L92) | BR52_TS6_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032580](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L93) | BR52_TS6_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032595](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L107) | BR52_TS7_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032596](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L108) | BR52_TS7_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032611](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L122) | BR52_TS8_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032612](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L123) | BR52_TS8_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032642](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L152) | BR52_TS9_TC30 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032643](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L153) | BR52_TS9_TC31 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032682](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L191) | BR52_TS10_TC30 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032683](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L192) | BR52_TS10_TC31 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032718](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L223) | BR52_TS11_TC25 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032719](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L224) | BR52_TS11_TC26 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032756](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L256) | BR52_TS12_TC23 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032757](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L257) | BR52_TS12_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032789](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L284) | BR52_TS13_TC23 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032790](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L285) | BR52_TS13_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032822](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L312) | BR52_TS14_TC23 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032823](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L313) | BR52_TS14_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032854](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L340) | BR52_TS15_TC23 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032855](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L341) | BR52_TS15_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032888](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L368) | BR52_TS16_TC23 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032889](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L369) | BR52_TS16_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p4"></a>

### 4. Positive boundary test: the value is not at the documented limit or is not a valid value

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / X_BOUNDARY_NOT_AT_LIMIT · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 7](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d7)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-033118** (BR52_TS2_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved ([test case line 542](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L542)) |
| **Test data** | **step 1: [TD-TC-033118.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-033118.json)** |
| **Where is the issue** | step 1, [TD-TC-033118.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-033118.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105 |
| **Actual** | `5569944680040707` |
| **Expected** | A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved. |
| **What is the issue** | Note: test_data_meta/TD-TC-033118.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5569944680040707' has 16, so the boundary is not tested. |
| **AI review** | **CONFIRMED** (high): Worklist main E4: Opened TD-TC-033118.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. |

**The test data lines - actual, then expected** (`TD-TC-033118.json`):

```jsonc
// line 14 - actual
"AccountNumber": "5569944680040707",
// expected
"AccountNumber": "5569944680040707",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)
- **ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356)
- **Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=56)

Only this test case has this defect.

<a id="p5"></a>

### 5. CardLabel - new defect found by the AI review

**Result:** ❌ Defect - fix needed - found by the AI review (not by the validator) · **Test cases with this defect:** see below · **Priority:** High · **Defect id:** NEW

| Example | |
|---|---|
| **Test case** | **TC-032496** (BR52_TS1_TC15) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-032496.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032496.step1.purchase.json) · step 2: [TD-TC-032496.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032496.step2.reversal.json) · step 3: [TD-TC-032496.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032496.step3.totals.json) |
| **Where is the issue** | Step 3 Segment 105 -> CardLabel |
| **Actual** | 'CC  ' |
| **Expected** | 'SV2 ' for the PayPoint Stored Value transactions of this flow |
| **What is the issue** | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-032496.step1.purchase.json, TD-TC-032496.step2.reversal.json, TD-TC-032496.step3.totals.json. The financial steps are PayPoint Stored Value transactions (Prompt Code card type 078), but the totals request (line 20) puts them in the 'CC' category; Section 9.2 lists the 'SV2' category for them. The validator checks the arithmetic of the bucket only, not its label. |
| **AI review** | **NEW_DEFECT** (high) - recorded by copilot |

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.69** [AI review]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

The other test cases with this defect are named in 'What is the issue'.

<a id="p6"></a>

### 6. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 124 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 2](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-032485** (BR52_TS1_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 3](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L3)) |
| **Test data** | **step 1: [TD-TC-032485.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032485.step1.purchase.json)** · **step 2: [TD-TC-032485.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032485.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-032485.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032485.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0078` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| **What is the issue** | '0078' has Card Type '078', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-032485.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-032484 and rejected it (high confidence): Worklist main C2: Opened TD-TC-032484.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a PayPoint Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 123 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-032486](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L4) | BR52_TS1_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032487](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L5) | BR52_TS1_TC6 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032491](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L9) | BR52_TS1_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032492](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L10) | BR52_TS1_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032501](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L18) | BR52_TS2_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032502](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L19) | BR52_TS2_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032503](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L20) | BR52_TS2_TC6 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032504](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L21) | BR52_TS2_TC7 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032508](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L25) | BR52_TS2_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032509](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L26) | BR52_TS2_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032519](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L35) | BR52_TS3_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032520](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L36) | BR52_TS3_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032521](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L37) | BR52_TS3_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032522](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L38) | BR52_TS3_TC6 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032526](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L42) | BR52_TS3_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032527](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L43) | BR52_TS3_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032535](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L50) | BR52_TS4_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032536](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L51) | BR52_TS4_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032537](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L52) | BR52_TS4_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032538](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L53) | BR52_TS4_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032542](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L57) | BR52_TS4_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032543](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L58) | BR52_TS4_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032551](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L65) | BR52_TS5_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032552](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L66) | BR52_TS5_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032553](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L67) | BR52_TS5_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032554](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L68) | BR52_TS5_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032558](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L72) | BR52_TS5_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032559](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L73) | BR52_TS5_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032567](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L80) | BR52_TS6_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032568](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L81) | BR52_TS6_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032569](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L82) | BR52_TS6_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032570](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L83) | BR52_TS6_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032574](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L87) | BR52_TS6_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032575](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L88) | BR52_TS6_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032583](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L95) | BR52_TS7_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032584](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L96) | BR52_TS7_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032585](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L97) | BR52_TS7_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032586](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L98) | BR52_TS7_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032590](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L102) | BR52_TS7_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032591](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L103) | BR52_TS7_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032599](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L110) | BR52_TS8_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032600](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L111) | BR52_TS8_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032601](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L112) | BR52_TS8_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032602](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L113) | BR52_TS8_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032606](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L117) | BR52_TS8_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032607](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L118) | BR52_TS8_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032626](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L136) | BR52_TS9_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032627](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L137) | BR52_TS9_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032628](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L138) | BR52_TS9_TC16 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032629](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L139) | BR52_TS9_TC17 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032640](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L150) | BR52_TS9_TC28 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032648](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L158) | BR52_TS9_TC36 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032665](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L174) | BR52_TS10_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032666](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L175) | BR52_TS10_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032667](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L176) | BR52_TS10_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032668](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L177) | BR52_TS10_TC16 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032680](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L189) | BR52_TS10_TC28 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032686](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L195) | BR52_TS10_TC34 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032704](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L210) | BR52_TS11_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032705](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L211) | BR52_TS11_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032706](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L212) | BR52_TS11_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032707](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L213) | BR52_TS11_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032716](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L221) | BR52_TS11_TC23 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032721](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L226) | BR52_TS11_TC28 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032728](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L231) | BR52_TS11_TC33 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-032729](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L232) | BR52_TS11_TC34 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-032742](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L243) | BR52_TS12_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032743](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L244) | BR52_TS12_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032744](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L245) | BR52_TS12_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032745](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L246) | BR52_TS12_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032754](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L254) | BR52_TS12_TC21 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032759](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L259) | BR52_TS12_TC26 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032775](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L271) | BR52_TS13_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032776](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L272) | BR52_TS13_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032777](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L273) | BR52_TS13_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032778](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L274) | BR52_TS13_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032787](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L282) | BR52_TS13_TC21 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032792](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L287) | BR52_TS13_TC26 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032808](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L299) | BR52_TS14_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032809](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L300) | BR52_TS14_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032810](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L301) | BR52_TS14_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032811](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L302) | BR52_TS14_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032820](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L310) | BR52_TS14_TC21 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032825](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L315) | BR52_TS14_TC26 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032841](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L327) | BR52_TS15_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032842](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L328) | BR52_TS15_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032843](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L329) | BR52_TS15_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032844](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L330) | BR52_TS15_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032852](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L338) | BR52_TS15_TC21 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032856](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L342) | BR52_TS15_TC25 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032874](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L355) | BR52_TS16_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032875](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L356) | BR52_TS16_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032876](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L357) | BR52_TS16_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032877](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L358) | BR52_TS16_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032886](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L366) | BR52_TS16_TC21 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032891](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L371) | BR52_TS16_TC26 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-032951](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L412) | BR52_TS33_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Activate sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-032952](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L413) | BR52_TS33_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Activate sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-032971](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L426) | BR52_TS39_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-032972](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L427) | BR52_TS39_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-032991](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L440) | BR52_TS45_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-032992](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L441) | BR52_TS45_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-033011](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L454) | BR52_TS51_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-033012](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L455) | BR52_TS51_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-033031](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L468) | BR52_TS57_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-033032](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L469) | BR52_TS57_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-033063](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L495) | BR52_TS236_TC2 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033065](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L497) | BR52_TS237_TC3 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033067](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L499) | BR52_TS238_TC2 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033069](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L501) | BR52_TS239_TC2 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033071](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L503) | BR52_TS240_TC2 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033073](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L505) | BR52_TS241_TC2 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033075](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L507) | BR52_TS242_TC2 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-033106](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L531) | BR52_TS56_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card Required field Sequence Number omitted → declined |
| [TC-033107](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L532) | BR52_TS26_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-033108](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L533) | BR52_TS61_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |
| [TC-033109](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L534) | BR52_TS18_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-033110](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L535) | BR52_TS9_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-033111](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L536) | BR52_TS17_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-033113](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L537) | BR52_TS244_TC1 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-033114](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L538) | BR52_TS237_TC1 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-033116](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L540) | BR52_TS1_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |
| [TC-033117](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L541) | BR52_TS26_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |

</details>

<a id="p7"></a>

### 7. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 12 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 2](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-032584** (BR52_TS7_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 96](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L96)) |
| **Test data** | **step 1: [TD-TC-032584.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032584.step1.purchase.json)** · **step 2: [TD-TC-032584.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032584.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-032584.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032584.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-032584.step1.purchase.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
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

**Note:** the AI review checked this same validator finding on TC-032583 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-032583.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a PayPoint Stored Value test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 11 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-032585](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L97) | BR52_TS7_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-032586](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L98) | BR52_TS7_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032590](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L102) | BR52_TS7_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032591](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L103) | BR52_TS7_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-032841](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L327) | BR52_TS15_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-032842](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L328) | BR52_TS15_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032843](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L329) | BR52_TS15_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-032844](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L330) | BR52_TS15_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-032852](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L338) | BR52_TS15_TC21 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-032856](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L342) | BR52_TS15_TC25 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-033108](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L533) | BR52_TS61_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |

</details>

<a id="p8"></a>

### 8. The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / CARD_DATA_MISSING · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 2](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-033117** (BR52_TS26_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined ([test case line 541](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L541)) |
| **Test data** | **step 1: [TD-TC-033117.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-033117.json)** |
| **Where is the issue** | step 1, [TD-TC-033117.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-033117.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| **What is the issue** | This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. |

**The test data lines - actual, then expected** (`TD-TC-033117.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '078' = see Appendix E.
// line 15 - actual
"CardDiscretionaryBlockData": "",
// expected
"CardDiscretionaryBlockData": "",  // D-09: Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card pr
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364)
- **Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=59)

Only this test case has this defect.

<a id="p9"></a>

### 9. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 415 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 6](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-032488** (BR52_TS1_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved ([test case line 6](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L6)) |
| **Test data** | **step 1: [TD-TC-032488.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032488.json)** |
| **Where is the issue** | step 1, [TD-TC-032488.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032488.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0078` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| **What is the issue** | '0078' has Card Type '078', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-032488.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538)
- **ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514)
- **ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393)
- **Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=69)

**Note:** the AI review checked this same validator finding on TC-032483 and rejected it (high confidence): Worklist main C5: Opened TD-TC-032483.json. The validator expects card type 020 (Credit) on every request, but this is a PayPoint Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 414 test cases with the same defect (ids only - click to open)</summary>

TC-032489 (BR52_TS1_TC8), TC-032490 (BR52_TS1_TC9), TC-032493 (BR52_TS1_TC12), TC-032494 (BR52_TS1_TC13), TC-032495 (BR52_TS1_TC14), TC-032496 (BR52_TS1_TC15), TC-032497 (BR52_TS1_TC16), TC-032498 (BR52_TS1_TC17), TC-032500 (BR52_TS2_TC3), TC-032505 (BR52_TS2_TC8), TC-032506 (BR52_TS2_TC9), TC-032507 (BR52_TS2_TC10), TC-032510 (BR52_TS2_TC13), TC-032511 (BR52_TS2_TC14), TC-032512 (BR52_TS2_TC15), TC-032513 (BR52_TS2_TC16), TC-032514 (BR52_TS2_TC17), TC-032515 (BR52_TS2_TC18), TC-032517 (BR52_TS3_TC1), TC-032518 (BR52_TS3_TC2), TC-032523 (BR52_TS3_TC7), TC-032524 (BR52_TS3_TC8), TC-032525 (BR52_TS3_TC9), TC-032528 (BR52_TS3_TC12), TC-032529 (BR52_TS3_TC13), TC-032530 (BR52_TS3_TC14), TC-032531 (BR52_TS3_TC15), TC-032532 (BR52_TS3_TC16), TC-032534 (BR52_TS4_TC1), TC-032539 (BR52_TS4_TC6), TC-032540 (BR52_TS4_TC7), TC-032541 (BR52_TS4_TC8), TC-032544 (BR52_TS4_TC11), TC-032545 (BR52_TS4_TC12), TC-032546 (BR52_TS4_TC13), TC-032547 (BR52_TS4_TC14), TC-032548 (BR52_TS4_TC15), TC-032550 (BR52_TS5_TC1), TC-032555 (BR52_TS5_TC6), TC-032556 (BR52_TS5_TC7), TC-032557 (BR52_TS5_TC8), TC-032560 (BR52_TS5_TC11), TC-032561 (BR52_TS5_TC12), TC-032562 (BR52_TS5_TC13), TC-032563 (BR52_TS5_TC14), TC-032564 (BR52_TS5_TC15), TC-032566 (BR52_TS6_TC1), TC-032571 (BR52_TS6_TC6), TC-032572 (BR52_TS6_TC7), TC-032573 (BR52_TS6_TC8), TC-032576 (BR52_TS6_TC11), TC-032577 (BR52_TS6_TC12), TC-032578 (BR52_TS6_TC13), TC-032579 (BR52_TS6_TC14), TC-032580 (BR52_TS6_TC15), TC-032582 (BR52_TS7_TC1), TC-032587 (BR52_TS7_TC6), TC-032588 (BR52_TS7_TC7), TC-032589 (BR52_TS7_TC8), TC-032592 (BR52_TS7_TC11), TC-032593 (BR52_TS7_TC12), TC-032594 (BR52_TS7_TC13), TC-032595 (BR52_TS7_TC14), TC-032596 (BR52_TS7_TC15), TC-032598 (BR52_TS8_TC1), TC-032603 (BR52_TS8_TC6), TC-032604 (BR52_TS8_TC7), TC-032605 (BR52_TS8_TC8), TC-032608 (BR52_TS8_TC11), TC-032609 (BR52_TS8_TC12), TC-032610 (BR52_TS8_TC13), TC-032611 (BR52_TS8_TC14), TC-032612 (BR52_TS8_TC15), TC-032614 (BR52_TS9_TC2), TC-032615 (BR52_TS9_TC3), TC-032616 (BR52_TS9_TC4), TC-032617 (BR52_TS9_TC5), TC-032618 (BR52_TS9_TC6), TC-032619 (BR52_TS9_TC7), TC-032620 (BR52_TS9_TC8), TC-032621 (BR52_TS9_TC9), TC-032622 (BR52_TS9_TC10), TC-032623 (BR52_TS9_TC11), TC-032624 (BR52_TS9_TC12), TC-032625 (BR52_TS9_TC13), TC-032630 (BR52_TS9_TC18), TC-032631 (BR52_TS9_TC19), TC-032632 (BR52_TS9_TC20), TC-032633 (BR52_TS9_TC21), TC-032634 (BR52_TS9_TC22), TC-032635 (BR52_TS9_TC23), TC-032636 (BR52_TS9_TC24), TC-032637 (BR52_TS9_TC25), TC-032638 (BR52_TS9_TC26), TC-032639 (BR52_TS9_TC27), TC-032641 (BR52_TS9_TC29), TC-032642 (BR52_TS9_TC30), TC-032643 (BR52_TS9_TC31), TC-032644 (BR52_TS9_TC32), TC-032645 (BR52_TS9_TC33), TC-032646 (BR52_TS9_TC34), TC-032647 (BR52_TS9_TC35), TC-032649 (BR52_TS9_TC37), TC-032650 (BR52_TS9_TC38), TC-032652 (BR52_TS9_TC39), TC-032653 (BR52_TS10_TC1), TC-032654 (BR52_TS10_TC2), TC-032655 (BR52_TS10_TC3), TC-032656 (BR52_TS10_TC4), TC-032657 (BR52_TS10_TC5), TC-032658 (BR52_TS10_TC6), TC-032659 (BR52_TS10_TC7), TC-032660 (BR52_TS10_TC8), TC-032661 (BR52_TS10_TC9), TC-032662 (BR52_TS10_TC10), TC-032663 (BR52_TS10_TC11), TC-032664 (BR52_TS10_TC12), TC-032669 (BR52_TS10_TC17), TC-032670 (BR52_TS10_TC18), TC-032671 (BR52_TS10_TC19), TC-032672 (BR52_TS10_TC20), TC-032673 (BR52_TS10_TC21), TC-032674 (BR52_TS10_TC22), TC-032675 (BR52_TS10_TC23), TC-032676 (BR52_TS10_TC24), TC-032677 (BR52_TS10_TC25), TC-032678 (BR52_TS10_TC26), TC-032679 (BR52_TS10_TC27), TC-032681 (BR52_TS10_TC29), TC-032682 (BR52_TS10_TC30), TC-032683 (BR52_TS10_TC31), TC-032684 (BR52_TS10_TC32), TC-032685 (BR52_TS10_TC33), TC-032687 (BR52_TS10_TC35), TC-032688 (BR52_TS10_TC36), TC-032690 (BR52_TS10_TC37), TC-032691 (BR52_TS11_TC1), TC-032692 (BR52_TS11_TC2), TC-032693 (BR52_TS11_TC3), TC-032695 (BR52_TS11_TC4), TC-032696 (BR52_TS11_TC5), TC-032697 (BR52_TS11_TC6), TC-032698 (BR52_TS11_TC7), TC-032700 (BR52_TS11_TC8), TC-032701 (BR52_TS11_TC9), TC-032702 (BR52_TS11_TC10), TC-032703 (BR52_TS11_TC11), TC-032708 (BR52_TS11_TC16), TC-032710 (BR52_TS11_TC17), TC-032711 (BR52_TS11_TC18), TC-032712 (BR52_TS11_TC19), TC-032713 (BR52_TS11_TC20), TC-032714 (BR52_TS11_TC21), TC-032715 (BR52_TS11_TC22), TC-032717 (BR52_TS11_TC24), TC-032718 (BR52_TS11_TC25), TC-032719 (BR52_TS11_TC26), TC-032720 (BR52_TS11_TC27), TC-032722 (BR52_TS11_TC29), TC-032723 (BR52_TS11_TC30), TC-032726 (BR52_TS11_TC31), TC-032727 (BR52_TS11_TC32), TC-032730 (BR52_TS11_TC35), TC-032731 (BR52_TS12_TC1), TC-032733 (BR52_TS12_TC2), TC-032734 (BR52_TS12_TC3), TC-032735 (BR52_TS12_TC4), TC-032736 (BR52_TS12_TC5), TC-032738 (BR52_TS12_TC6), TC-032739 (BR52_TS12_TC7), TC-032740 (BR52_TS12_TC8), TC-032741 (BR52_TS12_TC9), TC-032746 (BR52_TS12_TC14), TC-032748 (BR52_TS12_TC15), TC-032749 (BR52_TS12_TC16), TC-032750 (BR52_TS12_TC17), TC-032751 (BR52_TS12_TC18), TC-032752 (BR52_TS12_TC19), TC-032753 (BR52_TS12_TC20), TC-032755 (BR52_TS12_TC22), TC-032756 (BR52_TS12_TC23), TC-032757 (BR52_TS12_TC24), TC-032758 (BR52_TS12_TC25), TC-032760 (BR52_TS12_TC27), TC-032761 (BR52_TS12_TC28), TC-032764 (BR52_TS13_TC1), TC-032766 (BR52_TS13_TC2), TC-032767 (BR52_TS13_TC3), TC-032768 (BR52_TS13_TC4), TC-032769 (BR52_TS13_TC5), TC-032771 (BR52_TS13_TC6), TC-032772 (BR52_TS13_TC7), TC-032773 (BR52_TS13_TC8), TC-032774 (BR52_TS13_TC9), TC-032779 (BR52_TS13_TC14), TC-032781 (BR52_TS13_TC15), TC-032782 (BR52_TS13_TC16), TC-032783 (BR52_TS13_TC17), TC-032784 (BR52_TS13_TC18), TC-032785 (BR52_TS13_TC19), TC-032786 (BR52_TS13_TC20), TC-032788 (BR52_TS13_TC22), TC-032789 (BR52_TS13_TC23), TC-032790 (BR52_TS13_TC24), TC-032791 (BR52_TS13_TC25), TC-032793 (BR52_TS13_TC27), TC-032794 (BR52_TS13_TC28), TC-032797 (BR52_TS14_TC1), TC-032799 (BR52_TS14_TC2), TC-032800 (BR52_TS14_TC3), TC-032801 (BR52_TS14_TC4), TC-032802 (BR52_TS14_TC5), TC-032804 (BR52_TS14_TC6), TC-032805 (BR52_TS14_TC7), TC-032806 (BR52_TS14_TC8), TC-032807 (BR52_TS14_TC9), TC-032812 (BR52_TS14_TC14), TC-032814 (BR52_TS14_TC15), TC-032815 (BR52_TS14_TC16), TC-032816 (BR52_TS14_TC17), TC-032817 (BR52_TS14_TC18), TC-032818 (BR52_TS14_TC19), TC-032819 (BR52_TS14_TC20), TC-032821 (BR52_TS14_TC22), TC-032822 (BR52_TS14_TC23), TC-032823 (BR52_TS14_TC24), TC-032824 (BR52_TS14_TC25), TC-032826 (BR52_TS14_TC27), TC-032827 (BR52_TS14_TC28), TC-032830 (BR52_TS15_TC1), TC-032832 (BR52_TS15_TC2), TC-032833 (BR52_TS15_TC3), TC-032834 (BR52_TS15_TC4), TC-032835 (BR52_TS15_TC5), TC-032837 (BR52_TS15_TC6), TC-032838 (BR52_TS15_TC7), TC-032839 (BR52_TS15_TC8), TC-032840 (BR52_TS15_TC9), TC-032845 (BR52_TS15_TC14), TC-032846 (BR52_TS15_TC15), TC-032847 (BR52_TS15_TC16), TC-032848 (BR52_TS15_TC17), TC-032849 (BR52_TS15_TC18), TC-032850 (BR52_TS15_TC19), TC-032851 (BR52_TS15_TC20), TC-032853 (BR52_TS15_TC22), TC-032854 (BR52_TS15_TC23), TC-032855 (BR52_TS15_TC24), TC-032857 (BR52_TS15_TC26), TC-032858 (BR52_TS15_TC27), TC-032862 (BR52_TS15_TC28), TC-032863 (BR52_TS16_TC1), TC-032865 (BR52_TS16_TC2), TC-032866 (BR52_TS16_TC3), TC-032867 (BR52_TS16_TC4), TC-032868 (BR52_TS16_TC5), TC-032870 (BR52_TS16_TC6), TC-032871 (BR52_TS16_TC7), TC-032872 (BR52_TS16_TC8), TC-032873 (BR52_TS16_TC9), TC-032878 (BR52_TS16_TC14), TC-032880 (BR52_TS16_TC15), TC-032881 (BR52_TS16_TC16), TC-032882 (BR52_TS16_TC17), TC-032883 (BR52_TS16_TC18), TC-032884 (BR52_TS16_TC19), TC-032885 (BR52_TS16_TC20), TC-032887 (BR52_TS16_TC22), TC-032888 (BR52_TS16_TC23), TC-032889 (BR52_TS16_TC24), TC-032890 (BR52_TS16_TC25), TC-032892 (BR52_TS16_TC27), TC-032893 (BR52_TS16_TC28), TC-032896 (BR52_TS17_TC2), TC-032897 (BR52_TS17_TC3), TC-032898 (BR52_TS17_TC4), TC-032900 (BR52_TS18_TC2), TC-032901 (BR52_TS18_TC3), TC-032902 (BR52_TS18_TC4), TC-032904 (BR52_TS19_TC1), TC-032905 (BR52_TS19_TC2), TC-032907 (BR52_TS20_TC1), TC-032908 (BR52_TS20_TC2), TC-032910 (BR52_TS21_TC1), TC-032911 (BR52_TS21_TC2), TC-032913 (BR52_TS22_TC1), TC-032914 (BR52_TS22_TC2), TC-032916 (BR52_TS23_TC1), TC-032917 (BR52_TS23_TC2), TC-032919 (BR52_TS24_TC1), TC-032920 (BR52_TS24_TC2), TC-032922 (BR52_TS25_TC1), TC-032923 (BR52_TS25_TC2), TC-032924 (BR52_TS25_TC3), TC-032926 (BR52_TS26_TC3), TC-032927 (BR52_TS26_TC4), TC-032928 (BR52_TS26_TC5), TC-032930 (BR52_TS27_TC1), TC-032931 (BR52_TS27_TC2), TC-032933 (BR52_TS28_TC1), TC-032934 (BR52_TS28_TC2), TC-032936 (BR52_TS29_TC1), TC-032937 (BR52_TS29_TC2), TC-032939 (BR52_TS30_TC1), TC-032940 (BR52_TS30_TC2), TC-032942 (BR52_TS31_TC1), TC-032943 (BR52_TS31_TC2), TC-032945 (BR52_TS32_TC1), TC-032946 (BR52_TS32_TC2), TC-032948 (BR52_TS33_TC1), TC-032949 (BR52_TS33_TC2), TC-032953 (BR52_TS34_TC1), TC-032954 (BR52_TS34_TC2), TC-032956 (BR52_TS35_TC1), TC-032957 (BR52_TS35_TC2), TC-032959 (BR52_TS36_TC1), TC-032960 (BR52_TS36_TC2), TC-032962 (BR52_TS37_TC1), TC-032963 (BR52_TS37_TC2), TC-032965 (BR52_TS38_TC1), TC-032966 (BR52_TS38_TC2), TC-032968 (BR52_TS39_TC1), TC-032969 (BR52_TS39_TC2), TC-032973 (BR52_TS40_TC1), TC-032974 (BR52_TS40_TC2), TC-032976 (BR52_TS41_TC1), TC-032977 (BR52_TS41_TC2), TC-032979 (BR52_TS42_TC1), TC-032980 (BR52_TS42_TC2), TC-032982 (BR52_TS43_TC1), TC-032983 (BR52_TS43_TC2), TC-032985 (BR52_TS44_TC1), TC-032986 (BR52_TS44_TC2), TC-032988 (BR52_TS45_TC1), TC-032989 (BR52_TS45_TC2), TC-032993 (BR52_TS46_TC1), TC-032994 (BR52_TS46_TC2), TC-032996 (BR52_TS47_TC1), TC-032997 (BR52_TS47_TC2), TC-032999 (BR52_TS48_TC1), TC-033000 (BR52_TS48_TC2), TC-033002 (BR52_TS49_TC1), TC-033003 (BR52_TS49_TC2), TC-033005 (BR52_TS50_TC1), TC-033006 (BR52_TS50_TC2), TC-033008 (BR52_TS51_TC1), TC-033009 (BR52_TS51_TC2), TC-033013 (BR52_TS52_TC1), TC-033014 (BR52_TS52_TC2), TC-033016 (BR52_TS53_TC1), TC-033017 (BR52_TS53_TC2), TC-033019 (BR52_TS54_TC1), TC-033020 (BR52_TS54_TC2), TC-033022 (BR52_TS55_TC1), TC-033023 (BR52_TS55_TC2), TC-033025 (BR52_TS56_TC2), TC-033026 (BR52_TS56_TC3), TC-033028 (BR52_TS57_TC1), TC-033029 (BR52_TS57_TC2), TC-033033 (BR52_TS58_TC1), TC-033034 (BR52_TS58_TC2), TC-033036 (BR52_TS59_TC1), TC-033037 (BR52_TS59_TC2), TC-033039 (BR52_TS60_TC1), TC-033040 (BR52_TS60_TC2), TC-033042 (BR52_TS61_TC2), TC-033043 (BR52_TS61_TC3), TC-033045 (BR52_TS62_TC1), TC-033046 (BR52_TS62_TC2), TC-033048 (BR52_TS63_TC1), TC-033049 (BR52_TS64_TC1), TC-033050 (BR52_TS65_TC1), TC-033051 (BR52_TS66_TC1), TC-033052 (BR52_TS67_TC1), TC-033053 (BR52_TS68_TC1), TC-033054 (BR52_TS69_TC1), TC-033055 (BR52_TS70_TC1), TC-033056 (BR52_TS71_TC1), TC-033057 (BR52_TS72_TC1), TC-033058 (BR52_TS73_TC1), TC-033059 (BR52_TS74_TC1), TC-033060 (BR52_TS75_TC1), TC-033061 (BR52_TS76_TC1), TC-033062 (BR52_TS236_TC1), TC-033064 (BR52_TS237_TC2), TC-033066 (BR52_TS238_TC1), TC-033068 (BR52_TS239_TC1), TC-033070 (BR52_TS240_TC1), TC-033072 (BR52_TS241_TC1), TC-033074 (BR52_TS242_TC1), TC-033076 (BR52_TS243_TC1), TC-033077 (BR52_TS243_TC2), TC-033079 (BR52_TS244_TC2), TC-033080 (BR52_TS244_TC3), TC-033082 (BR52_TS245_TC1), TC-033084 (BR52_TS246_TC1), TC-033086 (BR52_TS247_TC1), TC-033088 (BR52_TS248_TC1), TC-033090 (BR52_TS249_TC1), TC-033092 (BR52_TS250_TC1), TC-033093 (BR52_TS251_TC1), TC-033094 (BR52_TS252_TC1), TC-033095 (BR52_TS253_TC1), TC-033096 (BR52_TS254_TC1), TC-033097 (BR52_TS255_TC1), TC-033098 (BR52_TS256_TC1), TC-033099 (BR52_TS257_TC1), TC-033100 (BR52_TS258_TC1), TC-033101 (BR52_TS259_TC1), TC-033102 (BR52_TS260_TC1), TC-033103 (BR52_TS261_TC1), TC-033104 (BR52_TS262_TC1), TC-033105 (BR52_TS263_TC1), TC-033118 (BR52_TS2_TC1)

</details>

<a id="p10"></a>

### 10. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 44 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 6](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-032587** (BR52_TS7_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved ([test case line 99](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L99)) |
| **Test data** | **step 1: [TD-TC-032587.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032587.json)** |
| **Where is the issue** | step 1, [TD-TC-032587.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032587.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 082` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-032587.json`):

```jsonc
// line 10 - actual
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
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

**Note:** the AI review checked this same validator finding on TC-032582 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-032582.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a PayPoint Stored Value test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 43 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-032588](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L100) | BR52_TS7_TC7 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-032589](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L101) | BR52_TS7_TC8 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-032592](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L104) | BR52_TS7_TC11 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-032593](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L105) | BR52_TS7_TC12 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-032594](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L106) | BR52_TS7_TC13 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-032595](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L107) | BR52_TS7_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-032596](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L108) | BR52_TS7_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032830](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L318) | BR52_TS15_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-032832](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L319) | BR52_TS15_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with Currency Code Information → approved |
| [TC-032833](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L320) | BR52_TS15_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with Market-Specific Data Indicator Information → approved |
| [TC-032834](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L321) | BR52_TS15_TC4 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with User Data Information → approved |
| [TC-032835](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L322) | BR52_TS15_TC5 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with Card Acceptor Terminal Identifier Information → approved |
| [TC-032837](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L323) | BR52_TS15_TC6 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with Country Subdivision → approved |
| [TC-032838](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L324) | BR52_TS15_TC7 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with Cardholder Language → approved |
| [TC-032839](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L325) | BR52_TS15_TC8 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with Experience Provider Value → approved |
| [TC-032840](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L326) | BR52_TS15_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with Real Time Account Updater Request Data → approved |
| [TC-032845](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L331) | BR52_TS15_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with avs = true → approved |
| [TC-032846](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L332) | BR52_TS15_TC15 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-032847](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L333) | BR52_TS15_TC16 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-032848](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L334) | BR52_TS15_TC17 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032849](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L335) | BR52_TS15_TC18 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-032850](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L336) | BR52_TS15_TC19 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-032851](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L337) | BR52_TS15_TC20 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-032853](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L339) | BR52_TS15_TC22 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-032854](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L340) | BR52_TS15_TC23 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-032855](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L341) | BR52_TS15_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032857](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L343) | BR52_TS15_TC26 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only (Real Time Account Updater Response Segment returned) → approved |
| [TC-032858](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L344) | BR52_TS15_TC27 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-032862](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L345) | BR52_TS15_TC28 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with CVV Information (match), result returned → approved |
| [TC-032916](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L388) | BR52_TS23_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-032917](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L389) | BR52_TS23_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-032942](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L406) | BR52_TS31_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Balance Inquiry → approved |
| [TC-032943](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L407) | BR52_TS31_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-032962](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L420) | BR52_TS37_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Activate → approved |
| [TC-032963](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L421) | BR52_TS37_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Activate, then Totals Request (totals include it) → approved |
| [TC-032982](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L434) | BR52_TS43_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Deactivate → approved |
| [TC-032983](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L435) | BR52_TS43_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Deactivate, then Totals Request (totals include it) → approved |
| [TC-033002](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L448) | BR52_TS49_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Balance Merge → approved |
| [TC-033003](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L449) | BR52_TS49_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Balance Merge, then Totals Request (totals include it) → approved |
| [TC-033022](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L462) | BR52_TS55_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Replace Card → approved |
| [TC-033023](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L463) | BR52_TS55_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Replace Card, then Totals Request (totals include it) → approved |
| [TC-033042](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L476) | BR52_TS61_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Recharge Card → approved |
| [TC-033043](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L477) | BR52_TS61_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Recharge Card, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 6](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-032683** (BR52_TS10_TC31) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved ([test case line 192](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L192)) |
| **Test data** | step 1: [TD-TC-032683.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032683.step1.auth-only.json) · **step 2: [TD-TC-032683.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032683.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-032683.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032683.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `AO  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'AO  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-032683.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-032643 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-032643.step1.auth-only.json, TD-TC-032643.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 6 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-032719](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L224) | BR52_TS11_TC26 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032757](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L257) | BR52_TS12_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032790](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L285) | BR52_TS13_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032823](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L313) | BR52_TS14_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032855](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L341) | BR52_TS15_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-032889](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L369) | BR52_TS16_TC24 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p12"></a>

### 12. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 208 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 12](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d12)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-032489** (BR52_TS1_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved ([test case line 7](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L7)) |
| **Test data** | step 1: [TD-TC-032489.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032489.step1.purchase.json) · step 2: [TD-TC-032489.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032489.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 7](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L7)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-032496 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-032496.step1.purchase.json, TD-TC-032496.step2.reversal.json, TD-TC-032496.step3.totals.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 207 test cases with the same defect (ids only - click to open)</summary>

TC-032490 (BR52_TS1_TC9), TC-032491 (BR52_TS1_TC10), TC-032493 (BR52_TS1_TC12), TC-032494 (BR52_TS1_TC13), TC-032495 (BR52_TS1_TC14), TC-032506 (BR52_TS2_TC9), TC-032507 (BR52_TS2_TC10), TC-032508 (BR52_TS2_TC11), TC-032510 (BR52_TS2_TC13), TC-032511 (BR52_TS2_TC14), TC-032512 (BR52_TS2_TC15), TC-032513 (BR52_TS2_TC16), TC-032517 (BR52_TS3_TC1), TC-032524 (BR52_TS3_TC8), TC-032525 (BR52_TS3_TC9), TC-032526 (BR52_TS3_TC10), TC-032528 (BR52_TS3_TC12), TC-032529 (BR52_TS3_TC13), TC-032530 (BR52_TS3_TC14), TC-032531 (BR52_TS3_TC15), TC-032540 (BR52_TS4_TC7), TC-032541 (BR52_TS4_TC8), TC-032542 (BR52_TS4_TC9), TC-032544 (BR52_TS4_TC11), TC-032545 (BR52_TS4_TC12), TC-032546 (BR52_TS4_TC13), TC-032547 (BR52_TS4_TC14), TC-032556 (BR52_TS5_TC7), TC-032557 (BR52_TS5_TC8), TC-032558 (BR52_TS5_TC9), TC-032560 (BR52_TS5_TC11), TC-032561 (BR52_TS5_TC12), TC-032562 (BR52_TS5_TC13), TC-032563 (BR52_TS5_TC14), TC-032572 (BR52_TS6_TC7), TC-032573 (BR52_TS6_TC8), TC-032574 (BR52_TS6_TC9), TC-032576 (BR52_TS6_TC11), TC-032577 (BR52_TS6_TC12), TC-032578 (BR52_TS6_TC13), TC-032579 (BR52_TS6_TC14), TC-032588 (BR52_TS7_TC7), TC-032589 (BR52_TS7_TC8), TC-032590 (BR52_TS7_TC9), TC-032592 (BR52_TS7_TC11), TC-032593 (BR52_TS7_TC12), TC-032594 (BR52_TS7_TC13), TC-032595 (BR52_TS7_TC14), TC-032604 (BR52_TS8_TC7), TC-032605 (BR52_TS8_TC8), TC-032606 (BR52_TS8_TC9), TC-032608 (BR52_TS8_TC11), TC-032609 (BR52_TS8_TC12), TC-032610 (BR52_TS8_TC13), TC-032611 (BR52_TS8_TC14), TC-032632 (BR52_TS9_TC20), TC-032634 (BR52_TS9_TC22), TC-032635 (BR52_TS9_TC23), TC-032640 (BR52_TS9_TC28), TC-032641 (BR52_TS9_TC29), TC-032672 (BR52_TS10_TC20), TC-032674 (BR52_TS10_TC22), TC-032675 (BR52_TS10_TC23), TC-032680 (BR52_TS10_TC28), TC-032681 (BR52_TS10_TC29), TC-032691 (BR52_TS11_TC1), TC-032710 (BR52_TS11_TC17), TC-032712 (BR52_TS11_TC19), TC-032713 (BR52_TS11_TC20), TC-032716 (BR52_TS11_TC23), TC-032717 (BR52_TS11_TC24), TC-032730 (BR52_TS11_TC35), TC-032748 (BR52_TS12_TC15), TC-032750 (BR52_TS12_TC17), TC-032751 (BR52_TS12_TC18), TC-032754 (BR52_TS12_TC21), TC-032755 (BR52_TS12_TC22), TC-032781 (BR52_TS13_TC15), TC-032783 (BR52_TS13_TC17), TC-032784 (BR52_TS13_TC18), TC-032787 (BR52_TS13_TC21), TC-032788 (BR52_TS13_TC22), TC-032814 (BR52_TS14_TC15), TC-032816 (BR52_TS14_TC17), TC-032817 (BR52_TS14_TC18), TC-032820 (BR52_TS14_TC21), TC-032821 (BR52_TS14_TC22), TC-032846 (BR52_TS15_TC15), TC-032848 (BR52_TS15_TC17), TC-032849 (BR52_TS15_TC18), TC-032852 (BR52_TS15_TC21), TC-032853 (BR52_TS15_TC22), TC-032880 (BR52_TS16_TC15), TC-032882 (BR52_TS16_TC17), TC-032883 (BR52_TS16_TC18), TC-032886 (BR52_TS16_TC21), TC-032887 (BR52_TS16_TC22), TC-032896 (BR52_TS17_TC2), TC-032897 (BR52_TS17_TC3), TC-032898 (BR52_TS17_TC4), TC-032900 (BR52_TS18_TC2), TC-032901 (BR52_TS18_TC3), TC-032902 (BR52_TS18_TC4), TC-032904 (BR52_TS19_TC1), TC-032905 (BR52_TS19_TC2), TC-032907 (BR52_TS20_TC1), TC-032908 (BR52_TS20_TC2), TC-032910 (BR52_TS21_TC1), TC-032911 (BR52_TS21_TC2), TC-032913 (BR52_TS22_TC1), TC-032914 (BR52_TS22_TC2), TC-032916 (BR52_TS23_TC1), TC-032917 (BR52_TS23_TC2), TC-032919 (BR52_TS24_TC1), TC-032920 (BR52_TS24_TC2), TC-032922 (BR52_TS25_TC1), TC-032923 (BR52_TS25_TC2), TC-032924 (BR52_TS25_TC3), TC-032926 (BR52_TS26_TC3), TC-032927 (BR52_TS26_TC4), TC-032928 (BR52_TS26_TC5), TC-032930 (BR52_TS27_TC1), TC-032931 (BR52_TS27_TC2), TC-032933 (BR52_TS28_TC1), TC-032934 (BR52_TS28_TC2), TC-032936 (BR52_TS29_TC1), TC-032937 (BR52_TS29_TC2), TC-032939 (BR52_TS30_TC1), TC-032940 (BR52_TS30_TC2), TC-032942 (BR52_TS31_TC1), TC-032943 (BR52_TS31_TC2), TC-032945 (BR52_TS32_TC1), TC-032946 (BR52_TS32_TC2), TC-032948 (BR52_TS33_TC1), TC-032949 (BR52_TS33_TC2), TC-032953 (BR52_TS34_TC1), TC-032954 (BR52_TS34_TC2), TC-032956 (BR52_TS35_TC1), TC-032957 (BR52_TS35_TC2), TC-032959 (BR52_TS36_TC1), TC-032960 (BR52_TS36_TC2), TC-032962 (BR52_TS37_TC1), TC-032963 (BR52_TS37_TC2), TC-032965 (BR52_TS38_TC1), TC-032966 (BR52_TS38_TC2), TC-032968 (BR52_TS39_TC1), TC-032969 (BR52_TS39_TC2), TC-032973 (BR52_TS40_TC1), TC-032974 (BR52_TS40_TC2), TC-032976 (BR52_TS41_TC1), TC-032977 (BR52_TS41_TC2), TC-032979 (BR52_TS42_TC1), TC-032980 (BR52_TS42_TC2), TC-032982 (BR52_TS43_TC1), TC-032983 (BR52_TS43_TC2), TC-032985 (BR52_TS44_TC1), TC-032986 (BR52_TS44_TC2), TC-032988 (BR52_TS45_TC1), TC-032989 (BR52_TS45_TC2), TC-032993 (BR52_TS46_TC1), TC-032994 (BR52_TS46_TC2), TC-032996 (BR52_TS47_TC1), TC-032997 (BR52_TS47_TC2), TC-032999 (BR52_TS48_TC1), TC-033000 (BR52_TS48_TC2), TC-033002 (BR52_TS49_TC1), TC-033003 (BR52_TS49_TC2), TC-033005 (BR52_TS50_TC1), TC-033006 (BR52_TS50_TC2), TC-033008 (BR52_TS51_TC1), TC-033009 (BR52_TS51_TC2), TC-033013 (BR52_TS52_TC1), TC-033014 (BR52_TS52_TC2), TC-033016 (BR52_TS53_TC1), TC-033017 (BR52_TS53_TC2), TC-033019 (BR52_TS54_TC1), TC-033020 (BR52_TS54_TC2), TC-033022 (BR52_TS55_TC1), TC-033023 (BR52_TS55_TC2), TC-033025 (BR52_TS56_TC2), TC-033026 (BR52_TS56_TC3), TC-033028 (BR52_TS57_TC1), TC-033029 (BR52_TS57_TC2), TC-033033 (BR52_TS58_TC1), TC-033034 (BR52_TS58_TC2), TC-033036 (BR52_TS59_TC1), TC-033037 (BR52_TS59_TC2), TC-033039 (BR52_TS60_TC1), TC-033040 (BR52_TS60_TC2), TC-033042 (BR52_TS61_TC2), TC-033043 (BR52_TS61_TC3), TC-033045 (BR52_TS62_TC1), TC-033046 (BR52_TS62_TC2), TC-033063 (BR52_TS236_TC2), TC-033065 (BR52_TS237_TC3), TC-033067 (BR52_TS238_TC2), TC-033069 (BR52_TS239_TC2), TC-033071 (BR52_TS240_TC2), TC-033073 (BR52_TS241_TC2), TC-033075 (BR52_TS242_TC2), TC-033092 (BR52_TS250_TC1), TC-033093 (BR52_TS251_TC1), TC-033094 (BR52_TS252_TC1), TC-033095 (BR52_TS253_TC1), TC-033096 (BR52_TS254_TC1), TC-033097 (BR52_TS255_TC1), TC-033098 (BR52_TS256_TC1)

</details>

<a id="p13"></a>

### 13. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 36 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 17](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d17)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-032615** (BR52_TS9_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L125)) |
| **Test data** | step 1: [TD-TC-032615.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-032615.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L125)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 35 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-032621](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L131) | BR52_TS9_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Final Amount Indicator → approved |
| [TC-032622](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L132) | BR52_TS9_TC10 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Country Subdivision → approved |
| [TC-032630](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L140) | BR52_TS9_TC18 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved |
| [TC-032654](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L163) | BR52_TS10_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Point-of-Service Entry Mode Information → approved |
| [TC-032660](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L169) | BR52_TS10_TC8 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Final Amount Indicator → approved |
| [TC-032661](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L170) | BR52_TS10_TC9 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Country Subdivision → approved |
| [TC-032669](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L178) | BR52_TS10_TC17 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved |
| [TC-032693](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L201) | BR52_TS11_TC3 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved |
| [TC-032700](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L206) | BR52_TS11_TC8 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-032708](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L214) | BR52_TS11_TC16 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-032731](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L234) | BR52_TS12_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved |
| [TC-032738](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L239) | BR52_TS12_TC6 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-032746](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L247) | BR52_TS12_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-032764](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L262) | BR52_TS13_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved |
| [TC-032771](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L267) | BR52_TS13_TC6 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Country Subdivision → approved |
| [TC-032779](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L275) | BR52_TS13_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved |
| [TC-032797](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L290) | BR52_TS14_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only → approved |
| [TC-032804](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L295) | BR52_TS14_TC6 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only with Country Subdivision → approved |
| [TC-032812](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L303) | BR52_TS14_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved |
| [TC-032830](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L318) | BR52_TS15_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-032837](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L323) | BR52_TS15_TC6 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with Country Subdivision → approved |
| [TC-032845](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L331) | BR52_TS15_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Authorization Only with avs = true → approved |
| [TC-032863](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L346) | BR52_TS16_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved |
| [TC-032870](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L351) | BR52_TS16_TC6 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Country Subdivision → approved |
| [TC-032878](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L359) | BR52_TS16_TC14 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved |
| [TC-033106](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L531) | BR52_TS56_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card Required field Sequence Number omitted → declined |
| [TC-033107](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L532) | BR52_TS26_TC2 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-033108](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L533) | BR52_TS61_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |
| [TC-033109](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L534) | BR52_TS18_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-033110](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L535) | BR52_TS9_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-033111](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L536) | BR52_TS17_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-033113](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L537) | BR52_TS244_TC1 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-033114](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L538) | BR52_TS237_TC1 | BUYPASS ATL105 PayPoint Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-033117](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L541) | BR52_TS26_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |
| [TC-033118](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L542) | BR52_TS2_TC1 | BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved |

</details>

<a id="p14"></a>

### 14. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [PayPoint_Stored_Value_Defect_Demo_Sheet.md - Defect 17](PayPoint_Stored_Value_Defect_Demo_Sheet.md#d17)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-033116** (BR52_TS1_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 540](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L540)) |
| **Test data** | step 1: [TD-TC-033116.json](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_data/TD-TC-033116.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 540](../../../../../../../Downloads/65_BR_dump_27_11/paypoint_stored_value/test_cases/test_cases.jsonl#L540)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `paypoint_stored_value:main:20261130-170143-368849` (validated 2026-11-30T17:02, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (121 test cases), 6 kinds of value awaited from the client or at run time (541 test cases), 7 findings the AI review checked and rejected (7 test cases), 416 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [PayPoint_Stored_Value_Defect_Demo_Sheet.md](PayPoint_Stored_Value_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key paypoint_stored_value:main:20261130-170143-368849`
