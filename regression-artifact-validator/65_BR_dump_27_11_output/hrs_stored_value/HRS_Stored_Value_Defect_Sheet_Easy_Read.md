# HRS Stored Value run 65BR-27-11 - defects explained simply

This is the easy-read version of [HRS_Stored_Value_Defect_Demo_Sheet.md](HRS_Stored_Value_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `hrs_stored_value`, main part, 542 test cases · run key `hrs_stored_value:main:20261130-170615-62141d` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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
| 1 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p1) | High | TC-034178 | 59 | confirmed |
| 2 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p2) | High | TC-034735 | 1 | confirmed |
| 3 | [Totals Request does not match the transactions of the flow](#p3) | High | TC-034123 | 32 | confirmed |
| 4 | [Positive boundary test: the value is not at the documented limit or is not a valid value](#p4) | High | TC-034745 | 1 | confirmed |
| 5 | [CardLabel - new defect found by the AI review](#p5) | High | TC-034123 | - | found by the AI review |
| 6 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-034112 | 124 | not reviewed - the same finding was rejected on TC-034111 |
| 7 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p7) | High | TC-034211 | 12 | not reviewed - the same finding was rejected on TC-034210 |
| 8 | [The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)](#p8) | High | TC-034744 | 1 | not reviewed |
| 9 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-034115 | 415 | not reviewed - the same finding was rejected on TC-034110 |
| 10 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-034214 | 44 | not reviewed - the same finding was rejected on TC-034209 |
| 11 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-034310 | 7 | not reviewed - the same finding was rejected on TC-034270 |
| 12 | [Expected Response Code not stated for a step, or several codes accepted](#p12) | Medium | TC-034116 | 208 | not reviewed - the same finding was sent to BUYPASS / SME on TC-034123 |
| 13 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p13) | Low | TC-034242 | 36 | not reviewed |
| 14 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p14) | Low | TC-034743 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 59 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 1](HRS_Stored_Value_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-034178** (BR56_TS5_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) ([test case line 65](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L65)) |
| **Test data** | step 1: [TD-TC-034178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034178.step1.purchase.json) · **step 2: [TD-TC-034178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034178.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-034178.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034178.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0732` |
| **Expected** | `CardDiscretionaryBlockData` = `3207` - the expiry as YYMM (the original's MMYY `0732` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Note: test_data_meta/TD-TC-034178.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0732' (July 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3207'; the file repeats '0732', which read as YYMM is month '32' - not a valid month. |
| **AI review** | **CONFIRMED** (medium): Worklist main E3: Opened TD-TC-034178.step1.purchase.json and TD-TC-034178.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0732) and repeats 0732, which read in the storage format YYMM is month 32 - not a valid month. The stored value card track support requirements give follow-on card data as Track 2 with the expiry in YYMM; the sidecar itself asks for the expiry as YYMM, and a declared stand-in must still be format-valid. |

**The test data lines - actual, then expected** (`TD-TC-034178.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0732",
// expected
"CardDiscretionaryBlockData": "3207",  // INFO: the wire message sends AccountNumber '=' this value: 5569913389091980=0732; D-16: expiry as YYMM - the original's MMYY 0732 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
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
| [TC-034179](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L66) | BR56_TS5_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034180](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L67) | BR56_TS5_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034181](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L68) | BR56_TS5_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034183](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L70) | BR56_TS5_TC7 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-034184](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L71) | BR56_TS5_TC8 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034185](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L72) | BR56_TS5_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034186](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L73) | BR56_TS5_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034187](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L74) | BR56_TS5_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034188](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L75) | BR56_TS5_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034189](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L76) | BR56_TS5_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034190](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L77) | BR56_TS5_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034194](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L80) | BR56_TS6_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034195](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L81) | BR56_TS6_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034196](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L82) | BR56_TS6_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034197](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L83) | BR56_TS6_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034199](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L85) | BR56_TS6_TC7 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-034200](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L86) | BR56_TS6_TC8 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034201](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L87) | BR56_TS6_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034202](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L88) | BR56_TS6_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034203](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L89) | BR56_TS6_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034204](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L90) | BR56_TS6_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034205](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L91) | BR56_TS6_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034206](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L92) | BR56_TS6_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034210](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L95) | BR56_TS7_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034211](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L96) | BR56_TS7_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034212](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L97) | BR56_TS7_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034213](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L98) | BR56_TS7_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034215](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L100) | BR56_TS7_TC7 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-034216](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L101) | BR56_TS7_TC8 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034217](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L102) | BR56_TS7_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034218](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L103) | BR56_TS7_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034219](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L104) | BR56_TS7_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034220](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L105) | BR56_TS7_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034221](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L106) | BR56_TS7_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034222](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L107) | BR56_TS7_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034402](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L271) | BR56_TS13_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034403](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L272) | BR56_TS13_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034408](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L276) | BR56_TS13_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved |
| [TC-034410](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L278) | BR56_TS13_TC17 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-034411](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L279) | BR56_TS13_TC18 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-034414](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L282) | BR56_TS13_TC21 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034415](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L283) | BR56_TS13_TC22 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-034435](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L299) | BR56_TS14_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034436](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L300) | BR56_TS14_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034441](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L304) | BR56_TS14_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-034443](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L306) | BR56_TS14_TC17 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-034444](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L307) | BR56_TS14_TC18 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-034447](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L310) | BR56_TS14_TC21 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034448](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L311) | BR56_TS14_TC22 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-034468](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L327) | BR56_TS15_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034469](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L328) | BR56_TS15_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034473](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L332) | BR56_TS15_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-034475](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L334) | BR56_TS15_TC17 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-034476](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L335) | BR56_TS15_TC18 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-034479](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L338) | BR56_TS15_TC21 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034480](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L339) | BR56_TS15_TC22 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-034698](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L503) | BR56_TS240_TC2 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034700](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L505) | BR56_TS241_TC2 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p2"></a>

### 2. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 2](HRS_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-034735** (BR56_TS61_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined ([test case line 533](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L533)) |
| **Test data** | **step 1: [TD-TC-034735.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034735.json)** |
| **Where is the issue** | step 1, [TD-TC-034735.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034735.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-034735.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Terminal Identifier omitted') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-034735.json`):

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

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 32 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 3](HRS_Stored_Value_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-034123** (BR56_TS1_TC15) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-034123.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034123.step1.purchase.json) · step 2: [TD-TC-034123.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034123.step2.reversal.json) · **step 3: [TD-TC-034123.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034123.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-034123.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034123.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Leave out the CC bucket and send Grand Total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-034123.step3.totals.json`):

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
| [TC-034124](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L15) | BR56_TS1_TC16 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034140](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L30) | BR56_TS2_TC16 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034141](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L31) | BR56_TS2_TC17 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034158](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L47) | BR56_TS3_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034159](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L48) | BR56_TS3_TC16 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034174](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L62) | BR56_TS4_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034175](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L63) | BR56_TS4_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034190](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L77) | BR56_TS5_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034191](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L78) | BR56_TS5_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034206](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L92) | BR56_TS6_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034207](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L93) | BR56_TS6_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034222](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L107) | BR56_TS7_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034223](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L108) | BR56_TS7_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034238](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L122) | BR56_TS8_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034239](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L123) | BR56_TS8_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034269](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L152) | BR56_TS9_TC30 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034270](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L153) | BR56_TS9_TC31 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034309](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L191) | BR56_TS10_TC30 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034310](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L192) | BR56_TS10_TC31 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034345](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L223) | BR56_TS11_TC25 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034346](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L224) | BR56_TS11_TC26 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034383](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L256) | BR56_TS12_TC23 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034384](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L257) | BR56_TS12_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034416](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L284) | BR56_TS13_TC23 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034417](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L285) | BR56_TS13_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034449](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L312) | BR56_TS14_TC23 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034450](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L313) | BR56_TS14_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034481](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L340) | BR56_TS15_TC23 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034482](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L341) | BR56_TS15_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034515](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L368) | BR56_TS16_TC23 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034516](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L369) | BR56_TS16_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p4"></a>

### 4. Positive boundary test: the value is not at the documented limit or is not a valid value

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / X_BOUNDARY_NOT_AT_LIMIT · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 7](HRS_Stored_Value_Defect_Demo_Sheet.md#d7)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-034745** (BR56_TS2_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved ([test case line 542](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L542)) |
| **Test data** | **step 1: [TD-TC-034745.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034745.json)** |
| **Where is the issue** | step 1, [TD-TC-034745.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034745.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105 |
| **Actual** | `5560917410079640` |
| **Expected** | A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved. |
| **What is the issue** | Note: test_data_meta/TD-TC-034745.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5560917410079640' has 16, so the boundary is not tested. |
| **AI review** | **CONFIRMED** (high): Worklist main E4: Opened TD-TC-034745.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. |

**The test data lines - actual, then expected** (`TD-TC-034745.json`):

```jsonc
// line 14 - actual
"AccountNumber": "5560917410079640",
// expected
"AccountNumber": "5560917410079640",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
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
| **Test case** | **TC-034123** (BR56_TS1_TC15) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-034123.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034123.step1.purchase.json) · step 2: [TD-TC-034123.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034123.step2.reversal.json) · step 3: [TD-TC-034123.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034123.step3.totals.json) |
| **Where is the issue** | Step 3 Segment 105 -> CardLabel |
| **Actual** | 'CC  ' |
| **Expected** | 'SV2 ' for the HRS Stored Value transactions of this flow |
| **What is the issue** | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-034123.step1.purchase.json, TD-TC-034123.step2.reversal.json, TD-TC-034123.step3.totals.json. The financial steps are HRS Stored Value transactions (Prompt Code card type 078), but the totals request (line 20) puts them in the 'CC' category; Section 9.2 lists the 'SV2' category for them. The validator checks the arithmetic of the bucket only, not its label. |
| **AI review** | **NEW_DEFECT** (high) - recorded by copilot |

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.69** [AI review]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

The other test cases with this defect are named in 'What is the issue'.

<a id="p6"></a>

### 6. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 124 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 2](HRS_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-034112** (BR56_TS1_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 3](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L3)) |
| **Test data** | **step 1: [TD-TC-034112.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034112.step1.purchase.json)** · **step 2: [TD-TC-034112.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034112.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-034112.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034112.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0078` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| **What is the issue** | '0078' has Card Type '078', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-034112.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-034111 and rejected it (high confidence): Worklist main C2: Opened TD-TC-034111.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a HRS Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 123 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034113](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L4) | BR56_TS1_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034114](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L5) | BR56_TS1_TC6 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034118](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L9) | BR56_TS1_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034119](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L10) | BR56_TS1_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034128](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L18) | BR56_TS2_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034129](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L19) | BR56_TS2_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034130](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L20) | BR56_TS2_TC6 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034131](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L21) | BR56_TS2_TC7 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034135](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L25) | BR56_TS2_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034136](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L26) | BR56_TS2_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034146](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L35) | BR56_TS3_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034147](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L36) | BR56_TS3_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034148](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L37) | BR56_TS3_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034149](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L38) | BR56_TS3_TC6 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034153](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L42) | BR56_TS3_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034154](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L43) | BR56_TS3_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034162](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L50) | BR56_TS4_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034163](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L51) | BR56_TS4_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034164](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L52) | BR56_TS4_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034165](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L53) | BR56_TS4_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034169](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L57) | BR56_TS4_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034170](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L58) | BR56_TS4_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034178](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L65) | BR56_TS5_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034179](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L66) | BR56_TS5_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034180](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L67) | BR56_TS5_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034181](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L68) | BR56_TS5_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034185](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L72) | BR56_TS5_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034186](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L73) | BR56_TS5_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034194](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L80) | BR56_TS6_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034195](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L81) | BR56_TS6_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034196](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L82) | BR56_TS6_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034197](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L83) | BR56_TS6_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034201](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L87) | BR56_TS6_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034202](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L88) | BR56_TS6_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034210](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L95) | BR56_TS7_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034211](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L96) | BR56_TS7_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034212](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L97) | BR56_TS7_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034213](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L98) | BR56_TS7_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034217](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L102) | BR56_TS7_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034218](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L103) | BR56_TS7_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034226](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L110) | BR56_TS8_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034227](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L111) | BR56_TS8_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034228](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L112) | BR56_TS8_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034229](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L113) | BR56_TS8_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034233](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L117) | BR56_TS8_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034234](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L118) | BR56_TS8_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034253](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L136) | BR56_TS9_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034254](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L137) | BR56_TS9_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034255](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L138) | BR56_TS9_TC16 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-034256](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L139) | BR56_TS9_TC17 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034267](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L150) | BR56_TS9_TC28 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034275](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L158) | BR56_TS9_TC36 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-034292](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L174) | BR56_TS10_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034293](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L175) | BR56_TS10_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034294](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L176) | BR56_TS10_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-034295](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L177) | BR56_TS10_TC16 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034307](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L189) | BR56_TS10_TC28 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034313](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L195) | BR56_TS10_TC34 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-034331](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L210) | BR56_TS11_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034332](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L211) | BR56_TS11_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034333](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L212) | BR56_TS11_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-034334](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L213) | BR56_TS11_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034343](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L221) | BR56_TS11_TC23 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034348](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L226) | BR56_TS11_TC28 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-034355](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L231) | BR56_TS11_TC33 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-034356](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L232) | BR56_TS11_TC34 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-034369](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L243) | BR56_TS12_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034370](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L244) | BR56_TS12_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034371](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L245) | BR56_TS12_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-034372](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L246) | BR56_TS12_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034381](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L254) | BR56_TS12_TC21 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034386](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L259) | BR56_TS12_TC26 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-034402](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L271) | BR56_TS13_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034403](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L272) | BR56_TS13_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034404](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L273) | BR56_TS13_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-034405](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L274) | BR56_TS13_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034414](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L282) | BR56_TS13_TC21 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034419](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L287) | BR56_TS13_TC26 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-034435](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L299) | BR56_TS14_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034436](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L300) | BR56_TS14_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034437](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L301) | BR56_TS14_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-034438](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L302) | BR56_TS14_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034447](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L310) | BR56_TS14_TC21 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034452](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L315) | BR56_TS14_TC26 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-034468](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L327) | BR56_TS15_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034469](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L328) | BR56_TS15_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034470](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L329) | BR56_TS15_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-034471](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L330) | BR56_TS15_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034479](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L338) | BR56_TS15_TC21 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034483](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L342) | BR56_TS15_TC25 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-034501](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L355) | BR56_TS16_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034502](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L356) | BR56_TS16_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034503](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L357) | BR56_TS16_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-034504](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L358) | BR56_TS16_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034513](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L366) | BR56_TS16_TC21 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034518](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L371) | BR56_TS16_TC26 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-034578](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L412) | BR56_TS33_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Activate sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-034579](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L413) | BR56_TS33_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Activate sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-034598](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L426) | BR56_TS39_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-034599](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L427) | BR56_TS39_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-034618](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L440) | BR56_TS45_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-034619](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L441) | BR56_TS45_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-034638](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L454) | BR56_TS51_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-034639](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L455) | BR56_TS51_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-034658](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L468) | BR56_TS57_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-034659](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L469) | BR56_TS57_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-034690](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L495) | BR56_TS236_TC2 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034692](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L497) | BR56_TS237_TC3 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034694](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L499) | BR56_TS238_TC2 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034696](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L501) | BR56_TS239_TC2 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034698](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L503) | BR56_TS240_TC2 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034700](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L505) | BR56_TS241_TC2 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034702](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L507) | BR56_TS242_TC2 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034733](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L531) | BR56_TS56_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card Required field Sequence Number omitted → declined |
| [TC-034734](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L532) | BR56_TS26_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-034735](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L533) | BR56_TS61_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |
| [TC-034736](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L534) | BR56_TS18_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-034737](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L535) | BR56_TS9_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-034738](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L536) | BR56_TS17_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-034740](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L537) | BR56_TS244_TC1 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-034741](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L538) | BR56_TS237_TC1 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-034743](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L540) | BR56_TS1_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |
| [TC-034744](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L541) | BR56_TS26_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |

</details>

<a id="p7"></a>

### 7. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 12 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 2](HRS_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-034211** (BR56_TS7_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 96](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L96)) |
| **Test data** | **step 1: [TD-TC-034211.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034211.step1.purchase.json)** · **step 2: [TD-TC-034211.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034211.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-034211.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034211.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-034211.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-034210 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-034210.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a HRS Stored Value test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 11 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034212](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L97) | BR56_TS7_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-034213](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L98) | BR56_TS7_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034217](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L102) | BR56_TS7_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034218](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L103) | BR56_TS7_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-034468](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L327) | BR56_TS15_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-034469](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L328) | BR56_TS15_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034470](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L329) | BR56_TS15_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-034471](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L330) | BR56_TS15_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-034479](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L338) | BR56_TS15_TC21 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-034483](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L342) | BR56_TS15_TC25 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-034735](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L533) | BR56_TS61_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |

</details>

<a id="p8"></a>

### 8. The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / CARD_DATA_MISSING · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 2](HRS_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-034744** (BR56_TS26_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined ([test case line 541](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L541)) |
| **Test data** | **step 1: [TD-TC-034744.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034744.json)** |
| **Where is the issue** | step 1, [TD-TC-034744.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034744.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| **What is the issue** | This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. |

**The test data lines - actual, then expected** (`TD-TC-034744.json`):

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

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 415 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 6](HRS_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-034115** (BR56_TS1_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved ([test case line 6](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L6)) |
| **Test data** | **step 1: [TD-TC-034115.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034115.json)** |
| **Where is the issue** | step 1, [TD-TC-034115.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034115.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0078` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| **What is the issue** | '0078' has Card Type '078', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-034115.json`):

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

**Note:** the AI review checked this same validator finding on TC-034110 and rejected it (high confidence): Worklist main C5: Opened TD-TC-034110.json. The validator expects card type 020 (Credit) on every request, but this is a HRS Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 414 test cases with the same defect (ids only - click to open)</summary>

TC-034116 (BR56_TS1_TC8), TC-034117 (BR56_TS1_TC9), TC-034120 (BR56_TS1_TC12), TC-034121 (BR56_TS1_TC13), TC-034122 (BR56_TS1_TC14), TC-034123 (BR56_TS1_TC15), TC-034124 (BR56_TS1_TC16), TC-034125 (BR56_TS1_TC17), TC-034127 (BR56_TS2_TC3), TC-034132 (BR56_TS2_TC8), TC-034133 (BR56_TS2_TC9), TC-034134 (BR56_TS2_TC10), TC-034137 (BR56_TS2_TC13), TC-034138 (BR56_TS2_TC14), TC-034139 (BR56_TS2_TC15), TC-034140 (BR56_TS2_TC16), TC-034141 (BR56_TS2_TC17), TC-034142 (BR56_TS2_TC18), TC-034144 (BR56_TS3_TC1), TC-034145 (BR56_TS3_TC2), TC-034150 (BR56_TS3_TC7), TC-034151 (BR56_TS3_TC8), TC-034152 (BR56_TS3_TC9), TC-034155 (BR56_TS3_TC12), TC-034156 (BR56_TS3_TC13), TC-034157 (BR56_TS3_TC14), TC-034158 (BR56_TS3_TC15), TC-034159 (BR56_TS3_TC16), TC-034161 (BR56_TS4_TC1), TC-034166 (BR56_TS4_TC6), TC-034167 (BR56_TS4_TC7), TC-034168 (BR56_TS4_TC8), TC-034171 (BR56_TS4_TC11), TC-034172 (BR56_TS4_TC12), TC-034173 (BR56_TS4_TC13), TC-034174 (BR56_TS4_TC14), TC-034175 (BR56_TS4_TC15), TC-034177 (BR56_TS5_TC1), TC-034182 (BR56_TS5_TC6), TC-034183 (BR56_TS5_TC7), TC-034184 (BR56_TS5_TC8), TC-034187 (BR56_TS5_TC11), TC-034188 (BR56_TS5_TC12), TC-034189 (BR56_TS5_TC13), TC-034190 (BR56_TS5_TC14), TC-034191 (BR56_TS5_TC15), TC-034193 (BR56_TS6_TC1), TC-034198 (BR56_TS6_TC6), TC-034199 (BR56_TS6_TC7), TC-034200 (BR56_TS6_TC8), TC-034203 (BR56_TS6_TC11), TC-034204 (BR56_TS6_TC12), TC-034205 (BR56_TS6_TC13), TC-034206 (BR56_TS6_TC14), TC-034207 (BR56_TS6_TC15), TC-034209 (BR56_TS7_TC1), TC-034214 (BR56_TS7_TC6), TC-034215 (BR56_TS7_TC7), TC-034216 (BR56_TS7_TC8), TC-034219 (BR56_TS7_TC11), TC-034220 (BR56_TS7_TC12), TC-034221 (BR56_TS7_TC13), TC-034222 (BR56_TS7_TC14), TC-034223 (BR56_TS7_TC15), TC-034225 (BR56_TS8_TC1), TC-034230 (BR56_TS8_TC6), TC-034231 (BR56_TS8_TC7), TC-034232 (BR56_TS8_TC8), TC-034235 (BR56_TS8_TC11), TC-034236 (BR56_TS8_TC12), TC-034237 (BR56_TS8_TC13), TC-034238 (BR56_TS8_TC14), TC-034239 (BR56_TS8_TC15), TC-034241 (BR56_TS9_TC2), TC-034242 (BR56_TS9_TC3), TC-034243 (BR56_TS9_TC4), TC-034244 (BR56_TS9_TC5), TC-034245 (BR56_TS9_TC6), TC-034246 (BR56_TS9_TC7), TC-034247 (BR56_TS9_TC8), TC-034248 (BR56_TS9_TC9), TC-034249 (BR56_TS9_TC10), TC-034250 (BR56_TS9_TC11), TC-034251 (BR56_TS9_TC12), TC-034252 (BR56_TS9_TC13), TC-034257 (BR56_TS9_TC18), TC-034258 (BR56_TS9_TC19), TC-034259 (BR56_TS9_TC20), TC-034260 (BR56_TS9_TC21), TC-034261 (BR56_TS9_TC22), TC-034262 (BR56_TS9_TC23), TC-034263 (BR56_TS9_TC24), TC-034264 (BR56_TS9_TC25), TC-034265 (BR56_TS9_TC26), TC-034266 (BR56_TS9_TC27), TC-034268 (BR56_TS9_TC29), TC-034269 (BR56_TS9_TC30), TC-034270 (BR56_TS9_TC31), TC-034271 (BR56_TS9_TC32), TC-034272 (BR56_TS9_TC33), TC-034273 (BR56_TS9_TC34), TC-034274 (BR56_TS9_TC35), TC-034276 (BR56_TS9_TC37), TC-034277 (BR56_TS9_TC38), TC-034279 (BR56_TS9_TC39), TC-034280 (BR56_TS10_TC1), TC-034281 (BR56_TS10_TC2), TC-034282 (BR56_TS10_TC3), TC-034283 (BR56_TS10_TC4), TC-034284 (BR56_TS10_TC5), TC-034285 (BR56_TS10_TC6), TC-034286 (BR56_TS10_TC7), TC-034287 (BR56_TS10_TC8), TC-034288 (BR56_TS10_TC9), TC-034289 (BR56_TS10_TC10), TC-034290 (BR56_TS10_TC11), TC-034291 (BR56_TS10_TC12), TC-034296 (BR56_TS10_TC17), TC-034297 (BR56_TS10_TC18), TC-034298 (BR56_TS10_TC19), TC-034299 (BR56_TS10_TC20), TC-034300 (BR56_TS10_TC21), TC-034301 (BR56_TS10_TC22), TC-034302 (BR56_TS10_TC23), TC-034303 (BR56_TS10_TC24), TC-034304 (BR56_TS10_TC25), TC-034305 (BR56_TS10_TC26), TC-034306 (BR56_TS10_TC27), TC-034308 (BR56_TS10_TC29), TC-034309 (BR56_TS10_TC30), TC-034310 (BR56_TS10_TC31), TC-034311 (BR56_TS10_TC32), TC-034312 (BR56_TS10_TC33), TC-034314 (BR56_TS10_TC35), TC-034315 (BR56_TS10_TC36), TC-034317 (BR56_TS10_TC37), TC-034318 (BR56_TS11_TC1), TC-034319 (BR56_TS11_TC2), TC-034320 (BR56_TS11_TC3), TC-034322 (BR56_TS11_TC4), TC-034323 (BR56_TS11_TC5), TC-034324 (BR56_TS11_TC6), TC-034325 (BR56_TS11_TC7), TC-034327 (BR56_TS11_TC8), TC-034328 (BR56_TS11_TC9), TC-034329 (BR56_TS11_TC10), TC-034330 (BR56_TS11_TC11), TC-034335 (BR56_TS11_TC16), TC-034337 (BR56_TS11_TC17), TC-034338 (BR56_TS11_TC18), TC-034339 (BR56_TS11_TC19), TC-034340 (BR56_TS11_TC20), TC-034341 (BR56_TS11_TC21), TC-034342 (BR56_TS11_TC22), TC-034344 (BR56_TS11_TC24), TC-034345 (BR56_TS11_TC25), TC-034346 (BR56_TS11_TC26), TC-034347 (BR56_TS11_TC27), TC-034349 (BR56_TS11_TC29), TC-034350 (BR56_TS11_TC30), TC-034353 (BR56_TS11_TC31), TC-034354 (BR56_TS11_TC32), TC-034357 (BR56_TS11_TC35), TC-034358 (BR56_TS12_TC1), TC-034360 (BR56_TS12_TC2), TC-034361 (BR56_TS12_TC3), TC-034362 (BR56_TS12_TC4), TC-034363 (BR56_TS12_TC5), TC-034365 (BR56_TS12_TC6), TC-034366 (BR56_TS12_TC7), TC-034367 (BR56_TS12_TC8), TC-034368 (BR56_TS12_TC9), TC-034373 (BR56_TS12_TC14), TC-034375 (BR56_TS12_TC15), TC-034376 (BR56_TS12_TC16), TC-034377 (BR56_TS12_TC17), TC-034378 (BR56_TS12_TC18), TC-034379 (BR56_TS12_TC19), TC-034380 (BR56_TS12_TC20), TC-034382 (BR56_TS12_TC22), TC-034383 (BR56_TS12_TC23), TC-034384 (BR56_TS12_TC24), TC-034385 (BR56_TS12_TC25), TC-034387 (BR56_TS12_TC27), TC-034388 (BR56_TS12_TC28), TC-034391 (BR56_TS13_TC1), TC-034393 (BR56_TS13_TC2), TC-034394 (BR56_TS13_TC3), TC-034395 (BR56_TS13_TC4), TC-034396 (BR56_TS13_TC5), TC-034398 (BR56_TS13_TC6), TC-034399 (BR56_TS13_TC7), TC-034400 (BR56_TS13_TC8), TC-034401 (BR56_TS13_TC9), TC-034406 (BR56_TS13_TC14), TC-034408 (BR56_TS13_TC15), TC-034409 (BR56_TS13_TC16), TC-034410 (BR56_TS13_TC17), TC-034411 (BR56_TS13_TC18), TC-034412 (BR56_TS13_TC19), TC-034413 (BR56_TS13_TC20), TC-034415 (BR56_TS13_TC22), TC-034416 (BR56_TS13_TC23), TC-034417 (BR56_TS13_TC24), TC-034418 (BR56_TS13_TC25), TC-034420 (BR56_TS13_TC27), TC-034421 (BR56_TS13_TC28), TC-034424 (BR56_TS14_TC1), TC-034426 (BR56_TS14_TC2), TC-034427 (BR56_TS14_TC3), TC-034428 (BR56_TS14_TC4), TC-034429 (BR56_TS14_TC5), TC-034431 (BR56_TS14_TC6), TC-034432 (BR56_TS14_TC7), TC-034433 (BR56_TS14_TC8), TC-034434 (BR56_TS14_TC9), TC-034439 (BR56_TS14_TC14), TC-034441 (BR56_TS14_TC15), TC-034442 (BR56_TS14_TC16), TC-034443 (BR56_TS14_TC17), TC-034444 (BR56_TS14_TC18), TC-034445 (BR56_TS14_TC19), TC-034446 (BR56_TS14_TC20), TC-034448 (BR56_TS14_TC22), TC-034449 (BR56_TS14_TC23), TC-034450 (BR56_TS14_TC24), TC-034451 (BR56_TS14_TC25), TC-034453 (BR56_TS14_TC27), TC-034454 (BR56_TS14_TC28), TC-034457 (BR56_TS15_TC1), TC-034459 (BR56_TS15_TC2), TC-034460 (BR56_TS15_TC3), TC-034461 (BR56_TS15_TC4), TC-034462 (BR56_TS15_TC5), TC-034464 (BR56_TS15_TC6), TC-034465 (BR56_TS15_TC7), TC-034466 (BR56_TS15_TC8), TC-034467 (BR56_TS15_TC9), TC-034472 (BR56_TS15_TC14), TC-034473 (BR56_TS15_TC15), TC-034474 (BR56_TS15_TC16), TC-034475 (BR56_TS15_TC17), TC-034476 (BR56_TS15_TC18), TC-034477 (BR56_TS15_TC19), TC-034478 (BR56_TS15_TC20), TC-034480 (BR56_TS15_TC22), TC-034481 (BR56_TS15_TC23), TC-034482 (BR56_TS15_TC24), TC-034484 (BR56_TS15_TC26), TC-034485 (BR56_TS15_TC27), TC-034489 (BR56_TS15_TC28), TC-034490 (BR56_TS16_TC1), TC-034492 (BR56_TS16_TC2), TC-034493 (BR56_TS16_TC3), TC-034494 (BR56_TS16_TC4), TC-034495 (BR56_TS16_TC5), TC-034497 (BR56_TS16_TC6), TC-034498 (BR56_TS16_TC7), TC-034499 (BR56_TS16_TC8), TC-034500 (BR56_TS16_TC9), TC-034505 (BR56_TS16_TC14), TC-034507 (BR56_TS16_TC15), TC-034508 (BR56_TS16_TC16), TC-034509 (BR56_TS16_TC17), TC-034510 (BR56_TS16_TC18), TC-034511 (BR56_TS16_TC19), TC-034512 (BR56_TS16_TC20), TC-034514 (BR56_TS16_TC22), TC-034515 (BR56_TS16_TC23), TC-034516 (BR56_TS16_TC24), TC-034517 (BR56_TS16_TC25), TC-034519 (BR56_TS16_TC27), TC-034520 (BR56_TS16_TC28), TC-034523 (BR56_TS17_TC2), TC-034524 (BR56_TS17_TC3), TC-034525 (BR56_TS17_TC4), TC-034527 (BR56_TS18_TC2), TC-034528 (BR56_TS18_TC3), TC-034529 (BR56_TS18_TC4), TC-034531 (BR56_TS19_TC1), TC-034532 (BR56_TS19_TC2), TC-034534 (BR56_TS20_TC1), TC-034535 (BR56_TS20_TC2), TC-034537 (BR56_TS21_TC1), TC-034538 (BR56_TS21_TC2), TC-034540 (BR56_TS22_TC1), TC-034541 (BR56_TS22_TC2), TC-034543 (BR56_TS23_TC1), TC-034544 (BR56_TS23_TC2), TC-034546 (BR56_TS24_TC1), TC-034547 (BR56_TS24_TC2), TC-034549 (BR56_TS25_TC1), TC-034550 (BR56_TS25_TC2), TC-034551 (BR56_TS25_TC3), TC-034553 (BR56_TS26_TC3), TC-034554 (BR56_TS26_TC4), TC-034555 (BR56_TS26_TC5), TC-034557 (BR56_TS27_TC1), TC-034558 (BR56_TS27_TC2), TC-034560 (BR56_TS28_TC1), TC-034561 (BR56_TS28_TC2), TC-034563 (BR56_TS29_TC1), TC-034564 (BR56_TS29_TC2), TC-034566 (BR56_TS30_TC1), TC-034567 (BR56_TS30_TC2), TC-034569 (BR56_TS31_TC1), TC-034570 (BR56_TS31_TC2), TC-034572 (BR56_TS32_TC1), TC-034573 (BR56_TS32_TC2), TC-034575 (BR56_TS33_TC1), TC-034576 (BR56_TS33_TC2), TC-034580 (BR56_TS34_TC1), TC-034581 (BR56_TS34_TC2), TC-034583 (BR56_TS35_TC1), TC-034584 (BR56_TS35_TC2), TC-034586 (BR56_TS36_TC1), TC-034587 (BR56_TS36_TC2), TC-034589 (BR56_TS37_TC1), TC-034590 (BR56_TS37_TC2), TC-034592 (BR56_TS38_TC1), TC-034593 (BR56_TS38_TC2), TC-034595 (BR56_TS39_TC1), TC-034596 (BR56_TS39_TC2), TC-034600 (BR56_TS40_TC1), TC-034601 (BR56_TS40_TC2), TC-034603 (BR56_TS41_TC1), TC-034604 (BR56_TS41_TC2), TC-034606 (BR56_TS42_TC1), TC-034607 (BR56_TS42_TC2), TC-034609 (BR56_TS43_TC1), TC-034610 (BR56_TS43_TC2), TC-034612 (BR56_TS44_TC1), TC-034613 (BR56_TS44_TC2), TC-034615 (BR56_TS45_TC1), TC-034616 (BR56_TS45_TC2), TC-034620 (BR56_TS46_TC1), TC-034621 (BR56_TS46_TC2), TC-034623 (BR56_TS47_TC1), TC-034624 (BR56_TS47_TC2), TC-034626 (BR56_TS48_TC1), TC-034627 (BR56_TS48_TC2), TC-034629 (BR56_TS49_TC1), TC-034630 (BR56_TS49_TC2), TC-034632 (BR56_TS50_TC1), TC-034633 (BR56_TS50_TC2), TC-034635 (BR56_TS51_TC1), TC-034636 (BR56_TS51_TC2), TC-034640 (BR56_TS52_TC1), TC-034641 (BR56_TS52_TC2), TC-034643 (BR56_TS53_TC1), TC-034644 (BR56_TS53_TC2), TC-034646 (BR56_TS54_TC1), TC-034647 (BR56_TS54_TC2), TC-034649 (BR56_TS55_TC1), TC-034650 (BR56_TS55_TC2), TC-034652 (BR56_TS56_TC2), TC-034653 (BR56_TS56_TC3), TC-034655 (BR56_TS57_TC1), TC-034656 (BR56_TS57_TC2), TC-034660 (BR56_TS58_TC1), TC-034661 (BR56_TS58_TC2), TC-034663 (BR56_TS59_TC1), TC-034664 (BR56_TS59_TC2), TC-034666 (BR56_TS60_TC1), TC-034667 (BR56_TS60_TC2), TC-034669 (BR56_TS61_TC2), TC-034670 (BR56_TS61_TC3), TC-034672 (BR56_TS62_TC1), TC-034673 (BR56_TS62_TC2), TC-034675 (BR56_TS63_TC1), TC-034676 (BR56_TS64_TC1), TC-034677 (BR56_TS65_TC1), TC-034678 (BR56_TS66_TC1), TC-034679 (BR56_TS67_TC1), TC-034680 (BR56_TS68_TC1), TC-034681 (BR56_TS69_TC1), TC-034682 (BR56_TS70_TC1), TC-034683 (BR56_TS71_TC1), TC-034684 (BR56_TS72_TC1), TC-034685 (BR56_TS73_TC1), TC-034686 (BR56_TS74_TC1), TC-034687 (BR56_TS75_TC1), TC-034688 (BR56_TS76_TC1), TC-034689 (BR56_TS236_TC1), TC-034691 (BR56_TS237_TC2), TC-034693 (BR56_TS238_TC1), TC-034695 (BR56_TS239_TC1), TC-034697 (BR56_TS240_TC1), TC-034699 (BR56_TS241_TC1), TC-034701 (BR56_TS242_TC1), TC-034703 (BR56_TS243_TC1), TC-034704 (BR56_TS243_TC2), TC-034706 (BR56_TS244_TC2), TC-034707 (BR56_TS244_TC3), TC-034709 (BR56_TS245_TC1), TC-034711 (BR56_TS246_TC1), TC-034713 (BR56_TS247_TC1), TC-034715 (BR56_TS248_TC1), TC-034717 (BR56_TS249_TC1), TC-034719 (BR56_TS250_TC1), TC-034720 (BR56_TS251_TC1), TC-034721 (BR56_TS252_TC1), TC-034722 (BR56_TS253_TC1), TC-034723 (BR56_TS254_TC1), TC-034724 (BR56_TS255_TC1), TC-034725 (BR56_TS256_TC1), TC-034726 (BR56_TS257_TC1), TC-034727 (BR56_TS258_TC1), TC-034728 (BR56_TS259_TC1), TC-034729 (BR56_TS260_TC1), TC-034730 (BR56_TS261_TC1), TC-034731 (BR56_TS262_TC1), TC-034732 (BR56_TS263_TC1), TC-034745 (BR56_TS2_TC1)

</details>

<a id="p10"></a>

### 10. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 44 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 6](HRS_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-034214** (BR56_TS7_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved ([test case line 99](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L99)) |
| **Test data** | **step 1: [TD-TC-034214.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034214.json)** |
| **Where is the issue** | step 1, [TD-TC-034214.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034214.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 082` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-034214.json`):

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

**Note:** the AI review checked this same validator finding on TC-034209 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-034209.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a HRS Stored Value test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 43 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034215](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L100) | BR56_TS7_TC7 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-034216](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L101) | BR56_TS7_TC8 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-034219](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L104) | BR56_TS7_TC11 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-034220](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L105) | BR56_TS7_TC12 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-034221](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L106) | BR56_TS7_TC13 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-034222](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L107) | BR56_TS7_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-034223](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L108) | BR56_TS7_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034457](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L318) | BR56_TS15_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-034459](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L319) | BR56_TS15_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with Currency Code Information → approved |
| [TC-034460](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L320) | BR56_TS15_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with Market-Specific Data Indicator Information → approved |
| [TC-034461](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L321) | BR56_TS15_TC4 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with User Data Information → approved |
| [TC-034462](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L322) | BR56_TS15_TC5 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with Card Acceptor Terminal Identifier Information → approved |
| [TC-034464](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L323) | BR56_TS15_TC6 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with Country Subdivision → approved |
| [TC-034465](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L324) | BR56_TS15_TC7 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with Cardholder Language → approved |
| [TC-034466](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L325) | BR56_TS15_TC8 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with Experience Provider Value → approved |
| [TC-034467](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L326) | BR56_TS15_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with Real Time Account Updater Request Data → approved |
| [TC-034472](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L331) | BR56_TS15_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with avs = true → approved |
| [TC-034473](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L332) | BR56_TS15_TC15 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-034474](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L333) | BR56_TS15_TC16 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-034475](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L334) | BR56_TS15_TC17 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-034476](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L335) | BR56_TS15_TC18 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-034477](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L336) | BR56_TS15_TC19 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-034478](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L337) | BR56_TS15_TC20 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-034480](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L339) | BR56_TS15_TC22 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-034481](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L340) | BR56_TS15_TC23 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-034482](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L341) | BR56_TS15_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034484](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L343) | BR56_TS15_TC26 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only (Real Time Account Updater Response Segment returned) → approved |
| [TC-034485](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L344) | BR56_TS15_TC27 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-034489](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L345) | BR56_TS15_TC28 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with CVV Information (match), result returned → approved |
| [TC-034543](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L388) | BR56_TS23_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-034544](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L389) | BR56_TS23_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-034569](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L406) | BR56_TS31_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Balance Inquiry → approved |
| [TC-034570](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L407) | BR56_TS31_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-034589](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L420) | BR56_TS37_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Activate → approved |
| [TC-034590](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L421) | BR56_TS37_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Activate, then Totals Request (totals include it) → approved |
| [TC-034609](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L434) | BR56_TS43_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Deactivate → approved |
| [TC-034610](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L435) | BR56_TS43_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Deactivate, then Totals Request (totals include it) → approved |
| [TC-034629](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L448) | BR56_TS49_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Balance Merge → approved |
| [TC-034630](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L449) | BR56_TS49_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Balance Merge, then Totals Request (totals include it) → approved |
| [TC-034649](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L462) | BR56_TS55_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Replace Card → approved |
| [TC-034650](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L463) | BR56_TS55_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Replace Card, then Totals Request (totals include it) → approved |
| [TC-034669](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L476) | BR56_TS61_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Recharge Card → approved |
| [TC-034670](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L477) | BR56_TS61_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Recharge Card, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 6](HRS_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-034310** (BR56_TS10_TC31) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved ([test case line 192](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L192)) |
| **Test data** | step 1: [TD-TC-034310.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034310.step1.auth-only.json) · **step 2: [TD-TC-034310.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034310.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-034310.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034310.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `AO  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'AO  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-034310.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-034270 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-034270.step1.auth-only.json, TD-TC-034270.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 6 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034346](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L224) | BR56_TS11_TC26 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034384](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L257) | BR56_TS12_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034417](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L285) | BR56_TS13_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034450](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L313) | BR56_TS14_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034482](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L341) | BR56_TS15_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-034516](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L369) | BR56_TS16_TC24 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p12"></a>

### 12. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 208 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 12](HRS_Stored_Value_Defect_Demo_Sheet.md#d12)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-034116** (BR56_TS1_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved ([test case line 7](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L7)) |
| **Test data** | step 1: [TD-TC-034116.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034116.step1.purchase.json) · step 2: [TD-TC-034116.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034116.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 7](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L7)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-034123 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-034123.step1.purchase.json, TD-TC-034123.step2.reversal.json, TD-TC-034123.step3.totals.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 207 test cases with the same defect (ids only - click to open)</summary>

TC-034117 (BR56_TS1_TC9), TC-034118 (BR56_TS1_TC10), TC-034120 (BR56_TS1_TC12), TC-034121 (BR56_TS1_TC13), TC-034122 (BR56_TS1_TC14), TC-034133 (BR56_TS2_TC9), TC-034134 (BR56_TS2_TC10), TC-034135 (BR56_TS2_TC11), TC-034137 (BR56_TS2_TC13), TC-034138 (BR56_TS2_TC14), TC-034139 (BR56_TS2_TC15), TC-034140 (BR56_TS2_TC16), TC-034144 (BR56_TS3_TC1), TC-034151 (BR56_TS3_TC8), TC-034152 (BR56_TS3_TC9), TC-034153 (BR56_TS3_TC10), TC-034155 (BR56_TS3_TC12), TC-034156 (BR56_TS3_TC13), TC-034157 (BR56_TS3_TC14), TC-034158 (BR56_TS3_TC15), TC-034167 (BR56_TS4_TC7), TC-034168 (BR56_TS4_TC8), TC-034169 (BR56_TS4_TC9), TC-034171 (BR56_TS4_TC11), TC-034172 (BR56_TS4_TC12), TC-034173 (BR56_TS4_TC13), TC-034174 (BR56_TS4_TC14), TC-034183 (BR56_TS5_TC7), TC-034184 (BR56_TS5_TC8), TC-034185 (BR56_TS5_TC9), TC-034187 (BR56_TS5_TC11), TC-034188 (BR56_TS5_TC12), TC-034189 (BR56_TS5_TC13), TC-034190 (BR56_TS5_TC14), TC-034199 (BR56_TS6_TC7), TC-034200 (BR56_TS6_TC8), TC-034201 (BR56_TS6_TC9), TC-034203 (BR56_TS6_TC11), TC-034204 (BR56_TS6_TC12), TC-034205 (BR56_TS6_TC13), TC-034206 (BR56_TS6_TC14), TC-034215 (BR56_TS7_TC7), TC-034216 (BR56_TS7_TC8), TC-034217 (BR56_TS7_TC9), TC-034219 (BR56_TS7_TC11), TC-034220 (BR56_TS7_TC12), TC-034221 (BR56_TS7_TC13), TC-034222 (BR56_TS7_TC14), TC-034231 (BR56_TS8_TC7), TC-034232 (BR56_TS8_TC8), TC-034233 (BR56_TS8_TC9), TC-034235 (BR56_TS8_TC11), TC-034236 (BR56_TS8_TC12), TC-034237 (BR56_TS8_TC13), TC-034238 (BR56_TS8_TC14), TC-034259 (BR56_TS9_TC20), TC-034261 (BR56_TS9_TC22), TC-034262 (BR56_TS9_TC23), TC-034267 (BR56_TS9_TC28), TC-034268 (BR56_TS9_TC29), TC-034299 (BR56_TS10_TC20), TC-034301 (BR56_TS10_TC22), TC-034302 (BR56_TS10_TC23), TC-034307 (BR56_TS10_TC28), TC-034308 (BR56_TS10_TC29), TC-034318 (BR56_TS11_TC1), TC-034337 (BR56_TS11_TC17), TC-034339 (BR56_TS11_TC19), TC-034340 (BR56_TS11_TC20), TC-034343 (BR56_TS11_TC23), TC-034344 (BR56_TS11_TC24), TC-034357 (BR56_TS11_TC35), TC-034375 (BR56_TS12_TC15), TC-034377 (BR56_TS12_TC17), TC-034378 (BR56_TS12_TC18), TC-034381 (BR56_TS12_TC21), TC-034382 (BR56_TS12_TC22), TC-034408 (BR56_TS13_TC15), TC-034410 (BR56_TS13_TC17), TC-034411 (BR56_TS13_TC18), TC-034414 (BR56_TS13_TC21), TC-034415 (BR56_TS13_TC22), TC-034441 (BR56_TS14_TC15), TC-034443 (BR56_TS14_TC17), TC-034444 (BR56_TS14_TC18), TC-034447 (BR56_TS14_TC21), TC-034448 (BR56_TS14_TC22), TC-034473 (BR56_TS15_TC15), TC-034475 (BR56_TS15_TC17), TC-034476 (BR56_TS15_TC18), TC-034479 (BR56_TS15_TC21), TC-034480 (BR56_TS15_TC22), TC-034507 (BR56_TS16_TC15), TC-034509 (BR56_TS16_TC17), TC-034510 (BR56_TS16_TC18), TC-034513 (BR56_TS16_TC21), TC-034514 (BR56_TS16_TC22), TC-034523 (BR56_TS17_TC2), TC-034524 (BR56_TS17_TC3), TC-034525 (BR56_TS17_TC4), TC-034527 (BR56_TS18_TC2), TC-034528 (BR56_TS18_TC3), TC-034529 (BR56_TS18_TC4), TC-034531 (BR56_TS19_TC1), TC-034532 (BR56_TS19_TC2), TC-034534 (BR56_TS20_TC1), TC-034535 (BR56_TS20_TC2), TC-034537 (BR56_TS21_TC1), TC-034538 (BR56_TS21_TC2), TC-034540 (BR56_TS22_TC1), TC-034541 (BR56_TS22_TC2), TC-034543 (BR56_TS23_TC1), TC-034544 (BR56_TS23_TC2), TC-034546 (BR56_TS24_TC1), TC-034547 (BR56_TS24_TC2), TC-034549 (BR56_TS25_TC1), TC-034550 (BR56_TS25_TC2), TC-034551 (BR56_TS25_TC3), TC-034553 (BR56_TS26_TC3), TC-034554 (BR56_TS26_TC4), TC-034555 (BR56_TS26_TC5), TC-034557 (BR56_TS27_TC1), TC-034558 (BR56_TS27_TC2), TC-034560 (BR56_TS28_TC1), TC-034561 (BR56_TS28_TC2), TC-034563 (BR56_TS29_TC1), TC-034564 (BR56_TS29_TC2), TC-034566 (BR56_TS30_TC1), TC-034567 (BR56_TS30_TC2), TC-034569 (BR56_TS31_TC1), TC-034570 (BR56_TS31_TC2), TC-034572 (BR56_TS32_TC1), TC-034573 (BR56_TS32_TC2), TC-034575 (BR56_TS33_TC1), TC-034576 (BR56_TS33_TC2), TC-034580 (BR56_TS34_TC1), TC-034581 (BR56_TS34_TC2), TC-034583 (BR56_TS35_TC1), TC-034584 (BR56_TS35_TC2), TC-034586 (BR56_TS36_TC1), TC-034587 (BR56_TS36_TC2), TC-034589 (BR56_TS37_TC1), TC-034590 (BR56_TS37_TC2), TC-034592 (BR56_TS38_TC1), TC-034593 (BR56_TS38_TC2), TC-034595 (BR56_TS39_TC1), TC-034596 (BR56_TS39_TC2), TC-034600 (BR56_TS40_TC1), TC-034601 (BR56_TS40_TC2), TC-034603 (BR56_TS41_TC1), TC-034604 (BR56_TS41_TC2), TC-034606 (BR56_TS42_TC1), TC-034607 (BR56_TS42_TC2), TC-034609 (BR56_TS43_TC1), TC-034610 (BR56_TS43_TC2), TC-034612 (BR56_TS44_TC1), TC-034613 (BR56_TS44_TC2), TC-034615 (BR56_TS45_TC1), TC-034616 (BR56_TS45_TC2), TC-034620 (BR56_TS46_TC1), TC-034621 (BR56_TS46_TC2), TC-034623 (BR56_TS47_TC1), TC-034624 (BR56_TS47_TC2), TC-034626 (BR56_TS48_TC1), TC-034627 (BR56_TS48_TC2), TC-034629 (BR56_TS49_TC1), TC-034630 (BR56_TS49_TC2), TC-034632 (BR56_TS50_TC1), TC-034633 (BR56_TS50_TC2), TC-034635 (BR56_TS51_TC1), TC-034636 (BR56_TS51_TC2), TC-034640 (BR56_TS52_TC1), TC-034641 (BR56_TS52_TC2), TC-034643 (BR56_TS53_TC1), TC-034644 (BR56_TS53_TC2), TC-034646 (BR56_TS54_TC1), TC-034647 (BR56_TS54_TC2), TC-034649 (BR56_TS55_TC1), TC-034650 (BR56_TS55_TC2), TC-034652 (BR56_TS56_TC2), TC-034653 (BR56_TS56_TC3), TC-034655 (BR56_TS57_TC1), TC-034656 (BR56_TS57_TC2), TC-034660 (BR56_TS58_TC1), TC-034661 (BR56_TS58_TC2), TC-034663 (BR56_TS59_TC1), TC-034664 (BR56_TS59_TC2), TC-034666 (BR56_TS60_TC1), TC-034667 (BR56_TS60_TC2), TC-034669 (BR56_TS61_TC2), TC-034670 (BR56_TS61_TC3), TC-034672 (BR56_TS62_TC1), TC-034673 (BR56_TS62_TC2), TC-034690 (BR56_TS236_TC2), TC-034692 (BR56_TS237_TC3), TC-034694 (BR56_TS238_TC2), TC-034696 (BR56_TS239_TC2), TC-034698 (BR56_TS240_TC2), TC-034700 (BR56_TS241_TC2), TC-034702 (BR56_TS242_TC2), TC-034719 (BR56_TS250_TC1), TC-034720 (BR56_TS251_TC1), TC-034721 (BR56_TS252_TC1), TC-034722 (BR56_TS253_TC1), TC-034723 (BR56_TS254_TC1), TC-034724 (BR56_TS255_TC1), TC-034725 (BR56_TS256_TC1)

</details>

<a id="p13"></a>

### 13. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 36 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 17](HRS_Stored_Value_Defect_Demo_Sheet.md#d17)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-034242** (BR56_TS9_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L125)) |
| **Test data** | step 1: [TD-TC-034242.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034242.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L125)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 35 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-034248](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L131) | BR56_TS9_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Final Amount Indicator → approved |
| [TC-034249](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L132) | BR56_TS9_TC10 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Country Subdivision → approved |
| [TC-034257](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L140) | BR56_TS9_TC18 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved |
| [TC-034281](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L163) | BR56_TS10_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Point-of-Service Entry Mode Information → approved |
| [TC-034287](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L169) | BR56_TS10_TC8 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Final Amount Indicator → approved |
| [TC-034288](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L170) | BR56_TS10_TC9 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Country Subdivision → approved |
| [TC-034296](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L178) | BR56_TS10_TC17 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved |
| [TC-034320](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L201) | BR56_TS11_TC3 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved |
| [TC-034327](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L206) | BR56_TS11_TC8 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-034335](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L214) | BR56_TS11_TC16 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-034358](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L234) | BR56_TS12_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved |
| [TC-034365](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L239) | BR56_TS12_TC6 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-034373](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L247) | BR56_TS12_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-034391](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L262) | BR56_TS13_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved |
| [TC-034398](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L267) | BR56_TS13_TC6 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Country Subdivision → approved |
| [TC-034406](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L275) | BR56_TS13_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved |
| [TC-034424](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L290) | BR56_TS14_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only → approved |
| [TC-034431](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L295) | BR56_TS14_TC6 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only with Country Subdivision → approved |
| [TC-034439](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L303) | BR56_TS14_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved |
| [TC-034457](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L318) | BR56_TS15_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-034464](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L323) | BR56_TS15_TC6 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with Country Subdivision → approved |
| [TC-034472](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L331) | BR56_TS15_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Authorization Only with avs = true → approved |
| [TC-034490](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L346) | BR56_TS16_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved |
| [TC-034497](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L351) | BR56_TS16_TC6 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Country Subdivision → approved |
| [TC-034505](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L359) | BR56_TS16_TC14 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved |
| [TC-034733](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L531) | BR56_TS56_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card Required field Sequence Number omitted → declined |
| [TC-034734](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L532) | BR56_TS26_TC2 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-034735](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L533) | BR56_TS61_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |
| [TC-034736](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L534) | BR56_TS18_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-034737](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L535) | BR56_TS9_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-034738](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L536) | BR56_TS17_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-034740](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L537) | BR56_TS244_TC1 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-034741](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L538) | BR56_TS237_TC1 | BUYPASS ATL105 HRS Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-034744](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L541) | BR56_TS26_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |
| [TC-034745](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L542) | BR56_TS2_TC1 | BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved |

</details>

<a id="p14"></a>

### 14. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [HRS_Stored_Value_Defect_Demo_Sheet.md - Defect 17](HRS_Stored_Value_Defect_Demo_Sheet.md#d17)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-034743** (BR56_TS1_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 540](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L540)) |
| **Test data** | step 1: [TD-TC-034743.json](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_data/TD-TC-034743.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 540](../../../../../../../Downloads/65_BR_dump_27_11/hrs_stored_value/test_cases/test_cases.jsonl#L540)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `hrs_stored_value:main:20261130-170615-62141d` (validated 2026-11-30T17:06, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (121 test cases), 6 kinds of value awaited from the client or at run time (541 test cases), 7 findings the AI review checked and rejected (7 test cases), 416 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [HRS_Stored_Value_Defect_Demo_Sheet.md](HRS_Stored_Value_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key hrs_stored_value:main:20261130-170615-62141d`
