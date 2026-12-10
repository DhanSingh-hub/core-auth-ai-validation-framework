# InComm Stored Value run 65BR-27-11 - defects explained simply

This is the easy-read version of [InComm_Stored_Value_Defect_Demo_Sheet.md](InComm_Stored_Value_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `incomm_stored_value`, main part, 555 test cases · run key `incomm_stored_value:main:20261130-165656-7924e3` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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

**13 defects** in 552 test cases of the 555 test cases of this part · priority High 10 · Medium 1 · Low 2

| # | Defect | Priority | Example test case | Test cases | AI review |
|---:|---|---|---|---:|---|
| 1 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p1) | High | TC-018245 | 59 | confirmed |
| 2 | [Totals Request does not match the transactions of the flow](#p2) | High | TC-018190 | 32 | confirmed |
| 3 | [Positive boundary test: the value is not at the documented limit or is not a valid value](#p3) | High | TC-018831 | 1 | confirmed |
| 4 | [CardLabel - new defect found by the AI review](#p4) | High | TC-018190 | - | found by the AI review |
| 5 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p5) | High | TC-018179 | 126 | not reviewed - the same finding was rejected on TC-018178 |
| 6 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-018278 | 11 | not reviewed - the same finding was rejected on TC-018277 |
| 7 | [The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)](#p7) | High | TC-018830 | 1 | not reviewed |
| 8 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p8) | High | TC-018182 | 426 | not reviewed - the same finding was rejected on TC-018177 |
| 9 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-018281 | 46 | not reviewed - the same finding was rejected on TC-018276 |
| 10 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-018377 | 7 | not reviewed - the same finding was rejected on TC-018337 |
| 11 | [Expected Response Code not stated for a step, or several codes accepted](#p11) | Medium | TC-018183 | 219 | not reviewed - the same finding was sent to BUYPASS / SME on TC-018190 |
| 12 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p12) | Low | TC-018309 | 36 | not reviewed |
| 13 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p13) | Low | TC-018829 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 59 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 1](InComm_Stored_Value_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-018245** (BR17_TS5_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) ([test case line 65](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65)) |
| **Test data** | step 1: [TD-TC-018245.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step1.purchase.json) · **step 2: [TD-TC-018245.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-018245.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0431` |
| **Expected** | `CardDiscretionaryBlockData` = `3104` - the expiry as YYMM (the original's MMYY `0431` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Note: test_data_meta/TD-TC-018245.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month. |
| **AI review** | **CONFIRMED** (medium): Worklist main E3: Opened TD-TC-018245.step1.purchase.json and TD-TC-018245.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0431) and repeats 0431, which read in the storage format YYMM is month 31 - not a valid month. The stored value card track support requirements give follow-on card data as Track 2 with the expiry in YYMM; the sidecar itself asks for the expiry as YYMM, and a declared stand-in must still be format-valid. |

**The test data lines - actual, then expected** (`TD-TC-018245.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0431",
// expected
"CardDiscretionaryBlockData": "3104",  // INFO: the wire message sends AccountNumber '=' this value: 5567342158741041=0431; D-16: expiry as YYMM - the original's MMYY 0431 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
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
| [TC-018246](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L66) | BR17_TS5_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018247](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L67) | BR17_TS5_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018248](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L68) | BR17_TS5_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018250](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L70) | BR17_TS5_TC7 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-018251](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L71) | BR17_TS5_TC8 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-018252](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L72) | BR17_TS5_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018253](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L73) | BR17_TS5_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018254](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L74) | BR17_TS5_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-018255](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L75) | BR17_TS5_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-018256](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L76) | BR17_TS5_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-018257](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L77) | BR17_TS5_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018261](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L80) | BR17_TS6_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018262](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L81) | BR17_TS6_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018263](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L82) | BR17_TS6_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018264](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L83) | BR17_TS6_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018266](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L85) | BR17_TS6_TC7 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-018267](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L86) | BR17_TS6_TC8 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-018268](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L87) | BR17_TS6_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018269](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L88) | BR17_TS6_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018270](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L89) | BR17_TS6_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-018271](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L90) | BR17_TS6_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-018272](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L91) | BR17_TS6_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-018273](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L92) | BR17_TS6_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018277](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L95) | BR17_TS7_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018278](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L96) | BR17_TS7_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018279](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L97) | BR17_TS7_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018280](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L98) | BR17_TS7_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018282](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L100) | BR17_TS7_TC7 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-018283](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L101) | BR17_TS7_TC8 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-018284](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L102) | BR17_TS7_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018285](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L103) | BR17_TS7_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018286](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L104) | BR17_TS7_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-018287](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L105) | BR17_TS7_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-018288](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L106) | BR17_TS7_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107) | BR17_TS7_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018468](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L270) | BR17_TS13_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018469](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L271) | BR17_TS13_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018474](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L275) | BR17_TS13_TC16 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved |
| [TC-018476](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L277) | BR17_TS13_TC18 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018477](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L278) | BR17_TS13_TC19 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018480](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L281) | BR17_TS13_TC22 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018481](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L282) | BR17_TS13_TC23 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-018501](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L298) | BR17_TS14_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018502](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L299) | BR17_TS14_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018507](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L303) | BR17_TS14_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-018509](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L305) | BR17_TS14_TC17 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018510](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L306) | BR17_TS14_TC18 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018513](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L309) | BR17_TS14_TC21 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018514](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L310) | BR17_TS14_TC22 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-018534](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L326) | BR17_TS15_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018535](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L327) | BR17_TS15_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018539](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L331) | BR17_TS15_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-018541](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L333) | BR17_TS15_TC17 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018542](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L334) | BR17_TS15_TC18 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018545](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L337) | BR17_TS15_TC21 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018546](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L338) | BR17_TS15_TC22 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-018784](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L516) | BR17_TS261_TC2 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018786](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L518) | BR17_TS262_TC2 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p2"></a>

### 2. Totals Request does not match the transactions of the flow

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 32 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 3](InComm_Stored_Value_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-018190** (BR17_TS1_TC15) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-018190.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json) · step 2: [TD-TC-018190.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json) · **step 3: [TD-TC-018190.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-018190.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Leave out the CC bucket and send Grand Total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-018190.step3.totals.json`):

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
| [TC-018191](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L15) | BR17_TS1_TC16 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018207](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L30) | BR17_TS2_TC16 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018208](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L31) | BR17_TS2_TC17 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018225](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L47) | BR17_TS3_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018226](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L48) | BR17_TS3_TC16 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018241](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L62) | BR17_TS4_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018242](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L63) | BR17_TS4_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018257](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L77) | BR17_TS5_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018258](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L78) | BR17_TS5_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018273](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L92) | BR17_TS6_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018274](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L93) | BR17_TS6_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107) | BR17_TS7_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018290](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L108) | BR17_TS7_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018305](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L122) | BR17_TS8_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018306](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L123) | BR17_TS8_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018336](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L152) | BR17_TS9_TC30 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018337](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L153) | BR17_TS9_TC31 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018376](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L191) | BR17_TS10_TC30 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018377](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L192) | BR17_TS10_TC31 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018412](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L223) | BR17_TS11_TC25 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018413](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L224) | BR17_TS11_TC26 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018449](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L255) | BR17_TS12_TC23 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018450](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L256) | BR17_TS12_TC24 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018482](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L283) | BR17_TS13_TC24 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018483](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L284) | BR17_TS13_TC25 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018515](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L311) | BR17_TS14_TC23 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018516](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L312) | BR17_TS14_TC24 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018547](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L339) | BR17_TS15_TC23 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018548](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L340) | BR17_TS15_TC24 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018581](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L367) | BR17_TS16_TC23 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018582](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L368) | BR17_TS16_TC24 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p3"></a>

### 3. Positive boundary test: the value is not at the documented limit or is not a valid value

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / X_BOUNDARY_NOT_AT_LIMIT · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 7](InComm_Stored_Value_Defect_Demo_Sheet.md#d7)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-018831** (BR17_TS2_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved ([test case line 555](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555)) |
| **Test data** | **step 1: [TD-TC-018831.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json)** |
| **Where is the issue** | step 1, [TD-TC-018831.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018831.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105 |
| **Actual** | `5561053414691104` |
| **Expected** | A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved. |
| **What is the issue** | Note: test_data_meta/TD-TC-018831.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5561053414691104' has 16, so the boundary is not tested. |
| **AI review** | **CONFIRMED** (high): Worklist main E4: Opened TD-TC-018831.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. |

**The test data lines - actual, then expected** (`TD-TC-018831.json`):

```jsonc
// line 14 - actual
"AccountNumber": "5561053414691104",
// expected
"AccountNumber": "5561053414691104",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
```

**Check it by hand:**

- **ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357)
- **ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356)
- **Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=56)

Only this test case has this defect.

<a id="p4"></a>

### 4. CardLabel - new defect found by the AI review

**Result:** ❌ Defect - fix needed - found by the AI review (not by the validator) · **Test cases with this defect:** see below · **Priority:** High · **Defect id:** NEW

| Example | |
|---|---|
| **Test case** | **TC-018190** (BR17_TS1_TC15) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-018190.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step1.purchase.json) · step 2: [TD-TC-018190.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step2.reversal.json) · step 3: [TD-TC-018190.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json) |
| **Where is the issue** | Step 3 Segment 105 -> CardLabel |
| **Actual** | 'CC  ' |
| **Expected** | 'SV2 ' for the InComm Stored Value transactions of this flow |
| **What is the issue** | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-018190.step1.purchase.json, TD-TC-018190.step2.reversal.json, TD-TC-018190.step3.totals.json. The financial steps are InComm Stored Value transactions (Prompt Code card type 078), but the totals request (line 20) puts them in the 'CC' category; Section 9.2 lists the 'SV2' category for them. The validator checks the arithmetic of the bucket only, not its label. |
| **AI review** | **NEW_DEFECT** (high) - recorded by copilot |

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.69** [AI review]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

The other test cases with this defect are named in 'What is the issue'.

<a id="p5"></a>

### 5. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 126 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 2](InComm_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-018179** (BR17_TS1_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 3](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L3)) |
| **Test data** | **step 1: [TD-TC-018179.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json)** · **step 2: [TD-TC-018179.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-018179.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0078` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| **What is the issue** | '0078' has Card Type '078', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-018179.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-018178 and rejected it (high confidence): Worklist main C2: Opened TD-TC-018178.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a InComm Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 125 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-018180](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L4) | BR17_TS1_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018181](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L5) | BR17_TS1_TC6 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018185](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L9) | BR17_TS1_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018186](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L10) | BR17_TS1_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018195](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L18) | BR17_TS2_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018196](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L19) | BR17_TS2_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018197](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L20) | BR17_TS2_TC6 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018198](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L21) | BR17_TS2_TC7 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018202](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L25) | BR17_TS2_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018203](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L26) | BR17_TS2_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018213](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L35) | BR17_TS3_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018214](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L36) | BR17_TS3_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018215](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L37) | BR17_TS3_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018216](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L38) | BR17_TS3_TC6 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018220](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L42) | BR17_TS3_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018221](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L43) | BR17_TS3_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018229](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L50) | BR17_TS4_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018230](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L51) | BR17_TS4_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018231](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L52) | BR17_TS4_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018232](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L53) | BR17_TS4_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018236](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L57) | BR17_TS4_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018237](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L58) | BR17_TS4_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018245](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L65) | BR17_TS5_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018246](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L66) | BR17_TS5_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018247](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L67) | BR17_TS5_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018248](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L68) | BR17_TS5_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018252](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L72) | BR17_TS5_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018253](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L73) | BR17_TS5_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018261](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L80) | BR17_TS6_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018262](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L81) | BR17_TS6_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018263](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L82) | BR17_TS6_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018264](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L83) | BR17_TS6_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018268](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L87) | BR17_TS6_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018269](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L88) | BR17_TS6_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018277](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L95) | BR17_TS7_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018278](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L96) | BR17_TS7_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018279](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L97) | BR17_TS7_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018280](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L98) | BR17_TS7_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018284](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L102) | BR17_TS7_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018285](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L103) | BR17_TS7_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018293](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L110) | BR17_TS8_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018294](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L111) | BR17_TS8_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018295](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L112) | BR17_TS8_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018296](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L113) | BR17_TS8_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018300](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L117) | BR17_TS8_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018301](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L118) | BR17_TS8_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018320](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L136) | BR17_TS9_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018321](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L137) | BR17_TS9_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018322](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L138) | BR17_TS9_TC16 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018323](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L139) | BR17_TS9_TC17 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018334](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L150) | BR17_TS9_TC28 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018342](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L158) | BR17_TS9_TC36 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018359](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L174) | BR17_TS10_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018360](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L175) | BR17_TS10_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018361](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L176) | BR17_TS10_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018362](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L177) | BR17_TS10_TC16 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018374](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L189) | BR17_TS10_TC28 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018380](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L195) | BR17_TS10_TC34 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018398](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L210) | BR17_TS11_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018399](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L211) | BR17_TS11_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018400](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L212) | BR17_TS11_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018401](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L213) | BR17_TS11_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018410](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L221) | BR17_TS11_TC23 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018415](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L226) | BR17_TS11_TC28 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018422](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L231) | BR17_TS11_TC33 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-018423](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L232) | BR17_TS11_TC34 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-018435](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L242) | BR17_TS12_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018436](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L243) | BR17_TS12_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018437](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L244) | BR17_TS12_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018438](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L245) | BR17_TS12_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018447](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L253) | BR17_TS12_TC21 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018452](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L258) | BR17_TS12_TC26 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018468](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L270) | BR17_TS13_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018469](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L271) | BR17_TS13_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018470](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L272) | BR17_TS13_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018471](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L273) | BR17_TS13_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018480](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L281) | BR17_TS13_TC22 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018485](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L286) | BR17_TS13_TC27 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018501](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L298) | BR17_TS14_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018502](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L299) | BR17_TS14_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018503](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L300) | BR17_TS14_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018504](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L301) | BR17_TS14_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018513](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L309) | BR17_TS14_TC21 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018518](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L314) | BR17_TS14_TC26 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018534](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L326) | BR17_TS15_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018535](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L327) | BR17_TS15_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018536](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L328) | BR17_TS15_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018537](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L329) | BR17_TS15_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018545](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L337) | BR17_TS15_TC21 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018549](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L341) | BR17_TS15_TC25 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018567](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L354) | BR17_TS16_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018568](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L355) | BR17_TS16_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018569](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L356) | BR17_TS16_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018570](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L357) | BR17_TS16_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018579](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L365) | BR17_TS16_TC21 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018584](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L370) | BR17_TS16_TC26 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-018644](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L411) | BR17_TS33_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-018645](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L412) | BR17_TS33_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-018664](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L425) | BR17_TS39_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Activate sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-018665](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L426) | BR17_TS39_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Activate sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-018684](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L439) | BR17_TS45_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-018685](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L440) | BR17_TS45_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-018704](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L453) | BR17_TS51_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-018705](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L454) | BR17_TS51_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-018724](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L467) | BR17_TS57_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-018725](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L468) | BR17_TS57_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-018744](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L481) | BR17_TS63_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-018745](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L482) | BR17_TS63_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-018776](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L508) | BR17_TS257_TC2 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018778](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L510) | BR17_TS258_TC3 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018780](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L512) | BR17_TS259_TC2 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018782](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L514) | BR17_TS260_TC2 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018784](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L516) | BR17_TS261_TC2 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018786](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L518) | BR17_TS262_TC2 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018788](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L520) | BR17_TS263_TC2 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018819](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L544) | BR17_TS13_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only Required field Sequence Number omitted → declined |
| [TC-018820](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L545) | BR17_TS26_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-018821](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L546) | BR17_TS18_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-018822](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L547) | BR17_TS9_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-018823](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L548) | BR17_TS17_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-018825](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L549) | BR17_TS265_TC1 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-018826](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L550) | BR17_TS258_TC1 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-018827](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L551) | BR17_TS18_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return EMV Chip Data one byte over its documented maximum length → declined |
| [TC-018829](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L553) | BR17_TS1_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |
| [TC-018830](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554) | BR17_TS26_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |

</details>

<a id="p6"></a>

### 6. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 11 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 2](InComm_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-018278** (BR17_TS7_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 96](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L96)) |
| **Test data** | **step 1: [TD-TC-018278.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018278.step1.purchase.json)** · **step 2: [TD-TC-018278.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018278.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-018278.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018278.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-018278.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-018277 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-018277.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a InComm Stored Value test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 10 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-018279](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L97) | BR17_TS7_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018280](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L98) | BR17_TS7_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018284](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L102) | BR17_TS7_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018285](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L103) | BR17_TS7_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018534](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L326) | BR17_TS15_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018535](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L327) | BR17_TS15_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018536](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L328) | BR17_TS15_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018537](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L329) | BR17_TS15_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018545](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L337) | BR17_TS15_TC21 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018549](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L341) | BR17_TS15_TC25 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |

</details>

<a id="p7"></a>

### 7. The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / CARD_DATA_MISSING · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 2](InComm_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-018830** (BR17_TS26_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined ([test case line 554](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554)) |
| **Test data** | **step 1: [TD-TC-018830.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json)** |
| **Where is the issue** | step 1, [TD-TC-018830.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018830.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| **What is the issue** | This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. |

**The test data lines - actual, then expected** (`TD-TC-018830.json`):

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

<a id="p8"></a>

### 8. Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 426 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 6](InComm_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-018182** (BR17_TS1_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved ([test case line 6](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L6)) |
| **Test data** | **step 1: [TD-TC-018182.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018182.json)** |
| **Where is the issue** | step 1, [TD-TC-018182.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018182.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0078` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| **What is the issue** | '0078' has Card Type '078', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-018182.json`):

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

**Note:** the AI review checked this same validator finding on TC-018177 and rejected it (high confidence): Worklist main C5: Opened TD-TC-018177.json. The validator expects card type 020 (Credit) on every request, but this is a InComm Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 425 test cases with the same defect (ids only - click to open)</summary>

TC-018183 (BR17_TS1_TC8), TC-018184 (BR17_TS1_TC9), TC-018187 (BR17_TS1_TC12), TC-018188 (BR17_TS1_TC13), TC-018189 (BR17_TS1_TC14), TC-018190 (BR17_TS1_TC15), TC-018191 (BR17_TS1_TC16), TC-018192 (BR17_TS1_TC17), TC-018194 (BR17_TS2_TC3), TC-018199 (BR17_TS2_TC8), TC-018200 (BR17_TS2_TC9), TC-018201 (BR17_TS2_TC10), TC-018204 (BR17_TS2_TC13), TC-018205 (BR17_TS2_TC14), TC-018206 (BR17_TS2_TC15), TC-018207 (BR17_TS2_TC16), TC-018208 (BR17_TS2_TC17), TC-018209 (BR17_TS2_TC18), TC-018211 (BR17_TS3_TC1), TC-018212 (BR17_TS3_TC2), TC-018217 (BR17_TS3_TC7), TC-018218 (BR17_TS3_TC8), TC-018219 (BR17_TS3_TC9), TC-018222 (BR17_TS3_TC12), TC-018223 (BR17_TS3_TC13), TC-018224 (BR17_TS3_TC14), TC-018225 (BR17_TS3_TC15), TC-018226 (BR17_TS3_TC16), TC-018228 (BR17_TS4_TC1), TC-018233 (BR17_TS4_TC6), TC-018234 (BR17_TS4_TC7), TC-018235 (BR17_TS4_TC8), TC-018238 (BR17_TS4_TC11), TC-018239 (BR17_TS4_TC12), TC-018240 (BR17_TS4_TC13), TC-018241 (BR17_TS4_TC14), TC-018242 (BR17_TS4_TC15), TC-018244 (BR17_TS5_TC1), TC-018249 (BR17_TS5_TC6), TC-018250 (BR17_TS5_TC7), TC-018251 (BR17_TS5_TC8), TC-018254 (BR17_TS5_TC11), TC-018255 (BR17_TS5_TC12), TC-018256 (BR17_TS5_TC13), TC-018257 (BR17_TS5_TC14), TC-018258 (BR17_TS5_TC15), TC-018260 (BR17_TS6_TC1), TC-018265 (BR17_TS6_TC6), TC-018266 (BR17_TS6_TC7), TC-018267 (BR17_TS6_TC8), TC-018270 (BR17_TS6_TC11), TC-018271 (BR17_TS6_TC12), TC-018272 (BR17_TS6_TC13), TC-018273 (BR17_TS6_TC14), TC-018274 (BR17_TS6_TC15), TC-018276 (BR17_TS7_TC1), TC-018281 (BR17_TS7_TC6), TC-018282 (BR17_TS7_TC7), TC-018283 (BR17_TS7_TC8), TC-018286 (BR17_TS7_TC11), TC-018287 (BR17_TS7_TC12), TC-018288 (BR17_TS7_TC13), TC-018289 (BR17_TS7_TC14), TC-018290 (BR17_TS7_TC15), TC-018292 (BR17_TS8_TC1), TC-018297 (BR17_TS8_TC6), TC-018298 (BR17_TS8_TC7), TC-018299 (BR17_TS8_TC8), TC-018302 (BR17_TS8_TC11), TC-018303 (BR17_TS8_TC12), TC-018304 (BR17_TS8_TC13), TC-018305 (BR17_TS8_TC14), TC-018306 (BR17_TS8_TC15), TC-018308 (BR17_TS9_TC2), TC-018309 (BR17_TS9_TC3), TC-018310 (BR17_TS9_TC4), TC-018311 (BR17_TS9_TC5), TC-018312 (BR17_TS9_TC6), TC-018313 (BR17_TS9_TC7), TC-018314 (BR17_TS9_TC8), TC-018315 (BR17_TS9_TC9), TC-018316 (BR17_TS9_TC10), TC-018317 (BR17_TS9_TC11), TC-018318 (BR17_TS9_TC12), TC-018319 (BR17_TS9_TC13), TC-018324 (BR17_TS9_TC18), TC-018325 (BR17_TS9_TC19), TC-018326 (BR17_TS9_TC20), TC-018327 (BR17_TS9_TC21), TC-018328 (BR17_TS9_TC22), TC-018329 (BR17_TS9_TC23), TC-018330 (BR17_TS9_TC24), TC-018331 (BR17_TS9_TC25), TC-018332 (BR17_TS9_TC26), TC-018333 (BR17_TS9_TC27), TC-018335 (BR17_TS9_TC29), TC-018336 (BR17_TS9_TC30), TC-018337 (BR17_TS9_TC31), TC-018338 (BR17_TS9_TC32), TC-018339 (BR17_TS9_TC33), TC-018340 (BR17_TS9_TC34), TC-018341 (BR17_TS9_TC35), TC-018343 (BR17_TS9_TC37), TC-018344 (BR17_TS9_TC38), TC-018346 (BR17_TS9_TC39), TC-018347 (BR17_TS10_TC1), TC-018348 (BR17_TS10_TC2), TC-018349 (BR17_TS10_TC3), TC-018350 (BR17_TS10_TC4), TC-018351 (BR17_TS10_TC5), TC-018352 (BR17_TS10_TC6), TC-018353 (BR17_TS10_TC7), TC-018354 (BR17_TS10_TC8), TC-018355 (BR17_TS10_TC9), TC-018356 (BR17_TS10_TC10), TC-018357 (BR17_TS10_TC11), TC-018358 (BR17_TS10_TC12), TC-018363 (BR17_TS10_TC17), TC-018364 (BR17_TS10_TC18), TC-018365 (BR17_TS10_TC19), TC-018366 (BR17_TS10_TC20), TC-018367 (BR17_TS10_TC21), TC-018368 (BR17_TS10_TC22), TC-018369 (BR17_TS10_TC23), TC-018370 (BR17_TS10_TC24), TC-018371 (BR17_TS10_TC25), TC-018372 (BR17_TS10_TC26), TC-018373 (BR17_TS10_TC27), TC-018375 (BR17_TS10_TC29), TC-018376 (BR17_TS10_TC30), TC-018377 (BR17_TS10_TC31), TC-018378 (BR17_TS10_TC32), TC-018379 (BR17_TS10_TC33), TC-018381 (BR17_TS10_TC35), TC-018382 (BR17_TS10_TC36), TC-018384 (BR17_TS10_TC37), TC-018385 (BR17_TS11_TC1), TC-018386 (BR17_TS11_TC2), TC-018387 (BR17_TS11_TC3), TC-018389 (BR17_TS11_TC4), TC-018390 (BR17_TS11_TC5), TC-018391 (BR17_TS11_TC6), TC-018392 (BR17_TS11_TC7), TC-018394 (BR17_TS11_TC8), TC-018395 (BR17_TS11_TC9), TC-018396 (BR17_TS11_TC10), TC-018397 (BR17_TS11_TC11), TC-018402 (BR17_TS11_TC16), TC-018404 (BR17_TS11_TC17), TC-018405 (BR17_TS11_TC18), TC-018406 (BR17_TS11_TC19), TC-018407 (BR17_TS11_TC20), TC-018408 (BR17_TS11_TC21), TC-018409 (BR17_TS11_TC22), TC-018411 (BR17_TS11_TC24), TC-018412 (BR17_TS11_TC25), TC-018413 (BR17_TS11_TC26), TC-018414 (BR17_TS11_TC27), TC-018416 (BR17_TS11_TC29), TC-018417 (BR17_TS11_TC30), TC-018420 (BR17_TS11_TC31), TC-018421 (BR17_TS11_TC32), TC-018424 (BR17_TS12_TC1), TC-018426 (BR17_TS12_TC2), TC-018427 (BR17_TS12_TC3), TC-018428 (BR17_TS12_TC4), TC-018429 (BR17_TS12_TC5), TC-018431 (BR17_TS12_TC6), TC-018432 (BR17_TS12_TC7), TC-018433 (BR17_TS12_TC8), TC-018434 (BR17_TS12_TC9), TC-018439 (BR17_TS12_TC14), TC-018441 (BR17_TS12_TC15), TC-018442 (BR17_TS12_TC16), TC-018443 (BR17_TS12_TC17), TC-018444 (BR17_TS12_TC18), TC-018445 (BR17_TS12_TC19), TC-018446 (BR17_TS12_TC20), TC-018448 (BR17_TS12_TC22), TC-018449 (BR17_TS12_TC23), TC-018450 (BR17_TS12_TC24), TC-018451 (BR17_TS12_TC25), TC-018453 (BR17_TS12_TC27), TC-018454 (BR17_TS12_TC28), TC-018457 (BR17_TS13_TC2), TC-018459 (BR17_TS13_TC3), TC-018460 (BR17_TS13_TC4), TC-018461 (BR17_TS13_TC5), TC-018462 (BR17_TS13_TC6), TC-018464 (BR17_TS13_TC7), TC-018465 (BR17_TS13_TC8), TC-018466 (BR17_TS13_TC9), TC-018467 (BR17_TS13_TC10), TC-018472 (BR17_TS13_TC15), TC-018474 (BR17_TS13_TC16), TC-018475 (BR17_TS13_TC17), TC-018476 (BR17_TS13_TC18), TC-018477 (BR17_TS13_TC19), TC-018478 (BR17_TS13_TC20), TC-018479 (BR17_TS13_TC21), TC-018481 (BR17_TS13_TC23), TC-018482 (BR17_TS13_TC24), TC-018483 (BR17_TS13_TC25), TC-018484 (BR17_TS13_TC26), TC-018486 (BR17_TS13_TC28), TC-018487 (BR17_TS13_TC29), TC-018490 (BR17_TS14_TC1), TC-018492 (BR17_TS14_TC2), TC-018493 (BR17_TS14_TC3), TC-018494 (BR17_TS14_TC4), TC-018495 (BR17_TS14_TC5), TC-018497 (BR17_TS14_TC6), TC-018498 (BR17_TS14_TC7), TC-018499 (BR17_TS14_TC8), TC-018500 (BR17_TS14_TC9), TC-018505 (BR17_TS14_TC14), TC-018507 (BR17_TS14_TC15), TC-018508 (BR17_TS14_TC16), TC-018509 (BR17_TS14_TC17), TC-018510 (BR17_TS14_TC18), TC-018511 (BR17_TS14_TC19), TC-018512 (BR17_TS14_TC20), TC-018514 (BR17_TS14_TC22), TC-018515 (BR17_TS14_TC23), TC-018516 (BR17_TS14_TC24), TC-018517 (BR17_TS14_TC25), TC-018519 (BR17_TS14_TC27), TC-018520 (BR17_TS14_TC28), TC-018523 (BR17_TS15_TC1), TC-018525 (BR17_TS15_TC2), TC-018526 (BR17_TS15_TC3), TC-018527 (BR17_TS15_TC4), TC-018528 (BR17_TS15_TC5), TC-018530 (BR17_TS15_TC6), TC-018531 (BR17_TS15_TC7), TC-018532 (BR17_TS15_TC8), TC-018533 (BR17_TS15_TC9), TC-018538 (BR17_TS15_TC14), TC-018539 (BR17_TS15_TC15), TC-018540 (BR17_TS15_TC16), TC-018541 (BR17_TS15_TC17), TC-018542 (BR17_TS15_TC18), TC-018543 (BR17_TS15_TC19), TC-018544 (BR17_TS15_TC20), TC-018546 (BR17_TS15_TC22), TC-018547 (BR17_TS15_TC23), TC-018548 (BR17_TS15_TC24), TC-018550 (BR17_TS15_TC26), TC-018551 (BR17_TS15_TC27), TC-018555 (BR17_TS15_TC28), TC-018556 (BR17_TS16_TC1), TC-018558 (BR17_TS16_TC2), TC-018559 (BR17_TS16_TC3), TC-018560 (BR17_TS16_TC4), TC-018561 (BR17_TS16_TC5), TC-018563 (BR17_TS16_TC6), TC-018564 (BR17_TS16_TC7), TC-018565 (BR17_TS16_TC8), TC-018566 (BR17_TS16_TC9), TC-018571 (BR17_TS16_TC14), TC-018573 (BR17_TS16_TC15), TC-018574 (BR17_TS16_TC16), TC-018575 (BR17_TS16_TC17), TC-018576 (BR17_TS16_TC18), TC-018577 (BR17_TS16_TC19), TC-018578 (BR17_TS16_TC20), TC-018580 (BR17_TS16_TC22), TC-018581 (BR17_TS16_TC23), TC-018582 (BR17_TS16_TC24), TC-018583 (BR17_TS16_TC25), TC-018585 (BR17_TS16_TC27), TC-018586 (BR17_TS16_TC28), TC-018589 (BR17_TS17_TC2), TC-018590 (BR17_TS17_TC3), TC-018591 (BR17_TS17_TC4), TC-018593 (BR17_TS18_TC3), TC-018594 (BR17_TS18_TC4), TC-018595 (BR17_TS18_TC5), TC-018597 (BR17_TS19_TC1), TC-018598 (BR17_TS19_TC2), TC-018600 (BR17_TS20_TC1), TC-018601 (BR17_TS20_TC2), TC-018603 (BR17_TS21_TC1), TC-018604 (BR17_TS21_TC2), TC-018606 (BR17_TS22_TC1), TC-018607 (BR17_TS22_TC2), TC-018609 (BR17_TS23_TC1), TC-018610 (BR17_TS23_TC2), TC-018612 (BR17_TS24_TC1), TC-018613 (BR17_TS24_TC2), TC-018615 (BR17_TS25_TC1), TC-018616 (BR17_TS25_TC2), TC-018617 (BR17_TS25_TC3), TC-018619 (BR17_TS26_TC3), TC-018620 (BR17_TS26_TC4), TC-018621 (BR17_TS26_TC5), TC-018623 (BR17_TS27_TC1), TC-018624 (BR17_TS27_TC2), TC-018626 (BR17_TS28_TC1), TC-018627 (BR17_TS28_TC2), TC-018629 (BR17_TS29_TC1), TC-018630 (BR17_TS29_TC2), TC-018632 (BR17_TS30_TC1), TC-018633 (BR17_TS30_TC2), TC-018635 (BR17_TS31_TC1), TC-018636 (BR17_TS31_TC2), TC-018638 (BR17_TS32_TC1), TC-018639 (BR17_TS32_TC2), TC-018641 (BR17_TS33_TC1), TC-018642 (BR17_TS33_TC2), TC-018646 (BR17_TS34_TC1), TC-018647 (BR17_TS34_TC2), TC-018649 (BR17_TS35_TC1), TC-018650 (BR17_TS35_TC2), TC-018652 (BR17_TS36_TC1), TC-018653 (BR17_TS36_TC2), TC-018655 (BR17_TS37_TC1), TC-018656 (BR17_TS37_TC2), TC-018658 (BR17_TS38_TC1), TC-018659 (BR17_TS38_TC2), TC-018661 (BR17_TS39_TC1), TC-018662 (BR17_TS39_TC2), TC-018666 (BR17_TS40_TC1), TC-018667 (BR17_TS40_TC2), TC-018669 (BR17_TS41_TC1), TC-018670 (BR17_TS41_TC2), TC-018672 (BR17_TS42_TC1), TC-018673 (BR17_TS42_TC2), TC-018675 (BR17_TS43_TC1), TC-018676 (BR17_TS43_TC2), TC-018678 (BR17_TS44_TC1), TC-018679 (BR17_TS44_TC2), TC-018681 (BR17_TS45_TC1), TC-018682 (BR17_TS45_TC2), TC-018686 (BR17_TS46_TC1), TC-018687 (BR17_TS46_TC2), TC-018689 (BR17_TS47_TC1), TC-018690 (BR17_TS47_TC2), TC-018692 (BR17_TS48_TC1), TC-018693 (BR17_TS48_TC2), TC-018695 (BR17_TS49_TC1), TC-018696 (BR17_TS49_TC2), TC-018698 (BR17_TS50_TC1), TC-018699 (BR17_TS50_TC2), TC-018701 (BR17_TS51_TC1), TC-018702 (BR17_TS51_TC2), TC-018706 (BR17_TS52_TC1), TC-018707 (BR17_TS52_TC2), TC-018709 (BR17_TS53_TC1), TC-018710 (BR17_TS53_TC2), TC-018712 (BR17_TS54_TC1), TC-018713 (BR17_TS54_TC2), TC-018715 (BR17_TS55_TC1), TC-018716 (BR17_TS55_TC2), TC-018718 (BR17_TS56_TC1), TC-018719 (BR17_TS56_TC2), TC-018721 (BR17_TS57_TC1), TC-018722 (BR17_TS57_TC2), TC-018726 (BR17_TS58_TC1), TC-018727 (BR17_TS58_TC2), TC-018729 (BR17_TS59_TC1), TC-018730 (BR17_TS59_TC2), TC-018732 (BR17_TS60_TC1), TC-018733 (BR17_TS60_TC2), TC-018735 (BR17_TS61_TC1), TC-018736 (BR17_TS61_TC2), TC-018738 (BR17_TS62_TC1), TC-018739 (BR17_TS62_TC2), TC-018741 (BR17_TS63_TC1), TC-018742 (BR17_TS63_TC2), TC-018746 (BR17_TS64_TC1), TC-018747 (BR17_TS64_TC2), TC-018749 (BR17_TS65_TC1), TC-018750 (BR17_TS65_TC2), TC-018752 (BR17_TS66_TC1), TC-018753 (BR17_TS66_TC2), TC-018755 (BR17_TS67_TC1), TC-018756 (BR17_TS67_TC2), TC-018758 (BR17_TS68_TC1), TC-018759 (BR17_TS68_TC2), TC-018761 (BR17_TS69_TC1), TC-018762 (BR17_TS70_TC1), TC-018763 (BR17_TS71_TC1), TC-018764 (BR17_TS72_TC1), TC-018765 (BR17_TS73_TC1), TC-018766 (BR17_TS74_TC1), TC-018767 (BR17_TS75_TC1), TC-018768 (BR17_TS76_TC1), TC-018769 (BR17_TS77_TC1), TC-018770 (BR17_TS78_TC1), TC-018771 (BR17_TS79_TC1), TC-018772 (BR17_TS80_TC1), TC-018773 (BR17_TS81_TC1), TC-018774 (BR17_TS82_TC1), TC-018775 (BR17_TS257_TC1), TC-018777 (BR17_TS258_TC2), TC-018779 (BR17_TS259_TC1), TC-018781 (BR17_TS260_TC1), TC-018783 (BR17_TS261_TC1), TC-018785 (BR17_TS262_TC1), TC-018787 (BR17_TS263_TC1), TC-018789 (BR17_TS264_TC1), TC-018790 (BR17_TS264_TC2), TC-018792 (BR17_TS265_TC2), TC-018793 (BR17_TS265_TC3), TC-018795 (BR17_TS266_TC1), TC-018797 (BR17_TS267_TC1), TC-018799 (BR17_TS268_TC1), TC-018801 (BR17_TS269_TC1), TC-018803 (BR17_TS270_TC1), TC-018805 (BR17_TS271_TC1), TC-018806 (BR17_TS272_TC1), TC-018807 (BR17_TS273_TC1), TC-018808 (BR17_TS274_TC1), TC-018809 (BR17_TS275_TC1), TC-018810 (BR17_TS276_TC1), TC-018811 (BR17_TS277_TC1), TC-018812 (BR17_TS278_TC1), TC-018813 (BR17_TS279_TC1), TC-018814 (BR17_TS280_TC1), TC-018815 (BR17_TS281_TC1), TC-018816 (BR17_TS282_TC1), TC-018817 (BR17_TS283_TC1), TC-018818 (BR17_TS284_TC1), TC-018831 (BR17_TS2_TC1)

</details>

<a id="p9"></a>

### 9. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 46 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 6](InComm_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-018281** (BR17_TS7_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved ([test case line 99](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L99)) |
| **Test data** | **step 1: [TD-TC-018281.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018281.json)** |
| **Where is the issue** | step 1, [TD-TC-018281.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018281.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 082` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-018281.json`):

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

**Note:** the AI review checked this same validator finding on TC-018276 and rejected it (high confidence): Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-018276.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a InComm Stored Value test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 45 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-018282](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L100) | BR17_TS7_TC7 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-018283](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L101) | BR17_TS7_TC8 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-018286](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L104) | BR17_TS7_TC11 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-018287](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L105) | BR17_TS7_TC12 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-018288](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L106) | BR17_TS7_TC13 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-018289](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L107) | BR17_TS7_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018290](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L108) | BR17_TS7_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018523](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L317) | BR17_TS15_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-018525](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L318) | BR17_TS15_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with Currency Code Information → approved |
| [TC-018526](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L319) | BR17_TS15_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with Market-Specific Data Indicator Information → approved |
| [TC-018527](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L320) | BR17_TS15_TC4 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with User Data Information → approved |
| [TC-018528](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L321) | BR17_TS15_TC5 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with Card Acceptor Terminal Identifier Information → approved |
| [TC-018530](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L322) | BR17_TS15_TC6 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with Country Subdivision → approved |
| [TC-018531](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L323) | BR17_TS15_TC7 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with Cardholder Language → approved |
| [TC-018532](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L324) | BR17_TS15_TC8 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with Experience Provider Value → approved |
| [TC-018533](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L325) | BR17_TS15_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with Real Time Account Updater Request Data → approved |
| [TC-018538](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L330) | BR17_TS15_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with avs = true → approved |
| [TC-018539](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L331) | BR17_TS15_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-018540](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L332) | BR17_TS15_TC16 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-018541](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L333) | BR17_TS15_TC17 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018542](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L334) | BR17_TS15_TC18 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-018543](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L335) | BR17_TS15_TC19 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-018544](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L336) | BR17_TS15_TC20 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-018546](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L338) | BR17_TS15_TC22 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-018547](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L339) | BR17_TS15_TC23 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018548](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L340) | BR17_TS15_TC24 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018550](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L342) | BR17_TS15_TC26 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only (Real Time Account Updater Response Segment returned) → approved |
| [TC-018551](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L343) | BR17_TS15_TC27 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-018555](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L344) | BR17_TS15_TC28 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with CVV Information (match), result returned → approved |
| [TC-018609](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L387) | BR17_TS23_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-018610](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L388) | BR17_TS23_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-018635](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L405) | BR17_TS31_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Balance Inquiry → approved |
| [TC-018636](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L406) | BR17_TS31_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-018655](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L419) | BR17_TS37_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Account Verification → approved |
| [TC-018656](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L420) | BR17_TS37_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Account Verification, then Totals Request (totals include it) → approved |
| [TC-018675](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L433) | BR17_TS43_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Activate → approved |
| [TC-018676](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L434) | BR17_TS43_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Activate, then Totals Request (totals include it) → approved |
| [TC-018695](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L447) | BR17_TS49_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Deactivate → approved |
| [TC-018696](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L448) | BR17_TS49_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Deactivate, then Totals Request (totals include it) → approved |
| [TC-018715](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L461) | BR17_TS55_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Balance Merge → approved |
| [TC-018716](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L462) | BR17_TS55_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Balance Merge, then Totals Request (totals include it) → approved |
| [TC-018735](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L475) | BR17_TS61_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Replace Card → approved |
| [TC-018736](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L476) | BR17_TS61_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Replace Card, then Totals Request (totals include it) → approved |
| [TC-018755](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L489) | BR17_TS67_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Recharge Card → approved |
| [TC-018756](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L490) | BR17_TS67_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Recharge Card, then Totals Request (totals include it) → approved |

</details>

<a id="p10"></a>

### 10. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 6](InComm_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-018377** (BR17_TS10_TC31) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved ([test case line 192](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L192)) |
| **Test data** | step 1: [TD-TC-018377.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018377.step1.auth-only.json) · **step 2: [TD-TC-018377.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018377.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-018377.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018377.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `AO  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'AO  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-018377.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-018337 and rejected it (high confidence): Additional review of easy-read card P9 (FIELD_105_13, not in the worklist): opened TD-TC-018337.step1.auth-only.json, TD-TC-018337.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 6 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-018413](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L224) | BR17_TS11_TC26 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018450](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L256) | BR17_TS12_TC24 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018483](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L284) | BR17_TS13_TC25 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018516](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L312) | BR17_TS14_TC24 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018548](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L340) | BR17_TS15_TC24 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-018582](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L368) | BR17_TS16_TC24 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 219 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 12](InComm_Stored_Value_Defect_Demo_Sheet.md#d12)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-018183** (BR17_TS1_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved ([test case line 7](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L7)) |
| **Test data** | step 1: [TD-TC-018183.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018183.step1.purchase.json) · step 2: [TD-TC-018183.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018183.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 7](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L7)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-018190 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-018190.step1.purchase.json, TD-TC-018190.step2.reversal.json, TD-TC-018190.step3.totals.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 218 test cases with the same defect (ids only - click to open)</summary>

TC-018184 (BR17_TS1_TC9), TC-018185 (BR17_TS1_TC10), TC-018187 (BR17_TS1_TC12), TC-018188 (BR17_TS1_TC13), TC-018189 (BR17_TS1_TC14), TC-018200 (BR17_TS2_TC9), TC-018201 (BR17_TS2_TC10), TC-018202 (BR17_TS2_TC11), TC-018204 (BR17_TS2_TC13), TC-018205 (BR17_TS2_TC14), TC-018206 (BR17_TS2_TC15), TC-018207 (BR17_TS2_TC16), TC-018211 (BR17_TS3_TC1), TC-018218 (BR17_TS3_TC8), TC-018219 (BR17_TS3_TC9), TC-018220 (BR17_TS3_TC10), TC-018222 (BR17_TS3_TC12), TC-018223 (BR17_TS3_TC13), TC-018224 (BR17_TS3_TC14), TC-018225 (BR17_TS3_TC15), TC-018234 (BR17_TS4_TC7), TC-018235 (BR17_TS4_TC8), TC-018236 (BR17_TS4_TC9), TC-018238 (BR17_TS4_TC11), TC-018239 (BR17_TS4_TC12), TC-018240 (BR17_TS4_TC13), TC-018241 (BR17_TS4_TC14), TC-018250 (BR17_TS5_TC7), TC-018251 (BR17_TS5_TC8), TC-018252 (BR17_TS5_TC9), TC-018254 (BR17_TS5_TC11), TC-018255 (BR17_TS5_TC12), TC-018256 (BR17_TS5_TC13), TC-018257 (BR17_TS5_TC14), TC-018266 (BR17_TS6_TC7), TC-018267 (BR17_TS6_TC8), TC-018268 (BR17_TS6_TC9), TC-018270 (BR17_TS6_TC11), TC-018271 (BR17_TS6_TC12), TC-018272 (BR17_TS6_TC13), TC-018273 (BR17_TS6_TC14), TC-018282 (BR17_TS7_TC7), TC-018283 (BR17_TS7_TC8), TC-018284 (BR17_TS7_TC9), TC-018286 (BR17_TS7_TC11), TC-018287 (BR17_TS7_TC12), TC-018288 (BR17_TS7_TC13), TC-018289 (BR17_TS7_TC14), TC-018298 (BR17_TS8_TC7), TC-018299 (BR17_TS8_TC8), TC-018300 (BR17_TS8_TC9), TC-018302 (BR17_TS8_TC11), TC-018303 (BR17_TS8_TC12), TC-018304 (BR17_TS8_TC13), TC-018305 (BR17_TS8_TC14), TC-018326 (BR17_TS9_TC20), TC-018328 (BR17_TS9_TC22), TC-018329 (BR17_TS9_TC23), TC-018334 (BR17_TS9_TC28), TC-018335 (BR17_TS9_TC29), TC-018366 (BR17_TS10_TC20), TC-018368 (BR17_TS10_TC22), TC-018369 (BR17_TS10_TC23), TC-018374 (BR17_TS10_TC28), TC-018375 (BR17_TS10_TC29), TC-018385 (BR17_TS11_TC1), TC-018404 (BR17_TS11_TC17), TC-018406 (BR17_TS11_TC19), TC-018407 (BR17_TS11_TC20), TC-018410 (BR17_TS11_TC23), TC-018411 (BR17_TS11_TC24), TC-018441 (BR17_TS12_TC15), TC-018443 (BR17_TS12_TC17), TC-018444 (BR17_TS12_TC18), TC-018447 (BR17_TS12_TC21), TC-018448 (BR17_TS12_TC22), TC-018474 (BR17_TS13_TC16), TC-018476 (BR17_TS13_TC18), TC-018477 (BR17_TS13_TC19), TC-018480 (BR17_TS13_TC22), TC-018481 (BR17_TS13_TC23), TC-018507 (BR17_TS14_TC15), TC-018509 (BR17_TS14_TC17), TC-018510 (BR17_TS14_TC18), TC-018513 (BR17_TS14_TC21), TC-018514 (BR17_TS14_TC22), TC-018539 (BR17_TS15_TC15), TC-018541 (BR17_TS15_TC17), TC-018542 (BR17_TS15_TC18), TC-018545 (BR17_TS15_TC21), TC-018546 (BR17_TS15_TC22), TC-018573 (BR17_TS16_TC15), TC-018575 (BR17_TS16_TC17), TC-018576 (BR17_TS16_TC18), TC-018579 (BR17_TS16_TC21), TC-018580 (BR17_TS16_TC22), TC-018589 (BR17_TS17_TC2), TC-018590 (BR17_TS17_TC3), TC-018591 (BR17_TS17_TC4), TC-018593 (BR17_TS18_TC3), TC-018594 (BR17_TS18_TC4), TC-018595 (BR17_TS18_TC5), TC-018597 (BR17_TS19_TC1), TC-018598 (BR17_TS19_TC2), TC-018600 (BR17_TS20_TC1), TC-018601 (BR17_TS20_TC2), TC-018603 (BR17_TS21_TC1), TC-018604 (BR17_TS21_TC2), TC-018606 (BR17_TS22_TC1), TC-018607 (BR17_TS22_TC2), TC-018609 (BR17_TS23_TC1), TC-018610 (BR17_TS23_TC2), TC-018612 (BR17_TS24_TC1), TC-018613 (BR17_TS24_TC2), TC-018615 (BR17_TS25_TC1), TC-018616 (BR17_TS25_TC2), TC-018617 (BR17_TS25_TC3), TC-018619 (BR17_TS26_TC3), TC-018620 (BR17_TS26_TC4), TC-018621 (BR17_TS26_TC5), TC-018623 (BR17_TS27_TC1), TC-018624 (BR17_TS27_TC2), TC-018626 (BR17_TS28_TC1), TC-018627 (BR17_TS28_TC2), TC-018629 (BR17_TS29_TC1), TC-018630 (BR17_TS29_TC2), TC-018632 (BR17_TS30_TC1), TC-018633 (BR17_TS30_TC2), TC-018635 (BR17_TS31_TC1), TC-018636 (BR17_TS31_TC2), TC-018638 (BR17_TS32_TC1), TC-018639 (BR17_TS32_TC2), TC-018641 (BR17_TS33_TC1), TC-018642 (BR17_TS33_TC2), TC-018646 (BR17_TS34_TC1), TC-018647 (BR17_TS34_TC2), TC-018649 (BR17_TS35_TC1), TC-018650 (BR17_TS35_TC2), TC-018652 (BR17_TS36_TC1), TC-018653 (BR17_TS36_TC2), TC-018655 (BR17_TS37_TC1), TC-018656 (BR17_TS37_TC2), TC-018658 (BR17_TS38_TC1), TC-018659 (BR17_TS38_TC2), TC-018661 (BR17_TS39_TC1), TC-018662 (BR17_TS39_TC2), TC-018666 (BR17_TS40_TC1), TC-018667 (BR17_TS40_TC2), TC-018669 (BR17_TS41_TC1), TC-018670 (BR17_TS41_TC2), TC-018672 (BR17_TS42_TC1), TC-018673 (BR17_TS42_TC2), TC-018675 (BR17_TS43_TC1), TC-018676 (BR17_TS43_TC2), TC-018678 (BR17_TS44_TC1), TC-018679 (BR17_TS44_TC2), TC-018681 (BR17_TS45_TC1), TC-018682 (BR17_TS45_TC2), TC-018686 (BR17_TS46_TC1), TC-018687 (BR17_TS46_TC2), TC-018689 (BR17_TS47_TC1), TC-018690 (BR17_TS47_TC2), TC-018692 (BR17_TS48_TC1), TC-018693 (BR17_TS48_TC2), TC-018695 (BR17_TS49_TC1), TC-018696 (BR17_TS49_TC2), TC-018698 (BR17_TS50_TC1), TC-018699 (BR17_TS50_TC2), TC-018701 (BR17_TS51_TC1), TC-018702 (BR17_TS51_TC2), TC-018706 (BR17_TS52_TC1), TC-018707 (BR17_TS52_TC2), TC-018709 (BR17_TS53_TC1), TC-018710 (BR17_TS53_TC2), TC-018712 (BR17_TS54_TC1), TC-018713 (BR17_TS54_TC2), TC-018715 (BR17_TS55_TC1), TC-018716 (BR17_TS55_TC2), TC-018718 (BR17_TS56_TC1), TC-018719 (BR17_TS56_TC2), TC-018721 (BR17_TS57_TC1), TC-018722 (BR17_TS57_TC2), TC-018726 (BR17_TS58_TC1), TC-018727 (BR17_TS58_TC2), TC-018729 (BR17_TS59_TC1), TC-018730 (BR17_TS59_TC2), TC-018732 (BR17_TS60_TC1), TC-018733 (BR17_TS60_TC2), TC-018735 (BR17_TS61_TC1), TC-018736 (BR17_TS61_TC2), TC-018738 (BR17_TS62_TC1), TC-018739 (BR17_TS62_TC2), TC-018741 (BR17_TS63_TC1), TC-018742 (BR17_TS63_TC2), TC-018746 (BR17_TS64_TC1), TC-018747 (BR17_TS64_TC2), TC-018749 (BR17_TS65_TC1), TC-018750 (BR17_TS65_TC2), TC-018752 (BR17_TS66_TC1), TC-018753 (BR17_TS66_TC2), TC-018755 (BR17_TS67_TC1), TC-018756 (BR17_TS67_TC2), TC-018758 (BR17_TS68_TC1), TC-018759 (BR17_TS68_TC2), TC-018776 (BR17_TS257_TC2), TC-018778 (BR17_TS258_TC3), TC-018780 (BR17_TS259_TC2), TC-018782 (BR17_TS260_TC2), TC-018784 (BR17_TS261_TC2), TC-018786 (BR17_TS262_TC2), TC-018788 (BR17_TS263_TC2), TC-018805 (BR17_TS271_TC1), TC-018806 (BR17_TS272_TC1), TC-018807 (BR17_TS273_TC1), TC-018808 (BR17_TS274_TC1), TC-018809 (BR17_TS275_TC1), TC-018810 (BR17_TS276_TC1), TC-018811 (BR17_TS277_TC1)

</details>

<a id="p12"></a>

### 12. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 36 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 17](InComm_Stored_Value_Defect_Demo_Sheet.md#d17)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-018309** (BR17_TS9_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L125)) |
| **Test data** | step 1: [TD-TC-018309.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018309.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L125)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 35 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-018315](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L131) | BR17_TS9_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Final Amount Indicator → approved |
| [TC-018316](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L132) | BR17_TS9_TC10 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Country Subdivision → approved |
| [TC-018324](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L140) | BR17_TS9_TC18 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved |
| [TC-018348](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L163) | BR17_TS10_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Point-of-Service Entry Mode Information → approved |
| [TC-018354](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L169) | BR17_TS10_TC8 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Final Amount Indicator → approved |
| [TC-018355](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L170) | BR17_TS10_TC9 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Country Subdivision → approved |
| [TC-018363](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L178) | BR17_TS10_TC17 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved |
| [TC-018387](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L201) | BR17_TS11_TC3 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved |
| [TC-018394](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L206) | BR17_TS11_TC8 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-018402](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L214) | BR17_TS11_TC16 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-018424](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L233) | BR17_TS12_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved |
| [TC-018431](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L238) | BR17_TS12_TC6 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-018439](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L246) | BR17_TS12_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-018457](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L261) | BR17_TS13_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved |
| [TC-018464](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L266) | BR17_TS13_TC7 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Country Subdivision → approved |
| [TC-018472](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L274) | BR17_TS13_TC15 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved |
| [TC-018490](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L289) | BR17_TS14_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only → approved |
| [TC-018497](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L294) | BR17_TS14_TC6 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only with Country Subdivision → approved |
| [TC-018505](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L302) | BR17_TS14_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved |
| [TC-018523](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L317) | BR17_TS15_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-018530](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L322) | BR17_TS15_TC6 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with Country Subdivision → approved |
| [TC-018538](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L330) | BR17_TS15_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Authorization Only with avs = true → approved |
| [TC-018556](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L345) | BR17_TS16_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved |
| [TC-018563](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L350) | BR17_TS16_TC6 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Country Subdivision → approved |
| [TC-018571](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L358) | BR17_TS16_TC14 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved |
| [TC-018819](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L544) | BR17_TS13_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only Required field Sequence Number omitted → declined |
| [TC-018820](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L545) | BR17_TS26_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-018821](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L546) | BR17_TS18_TC2 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-018822](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L547) | BR17_TS9_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-018823](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L548) | BR17_TS17_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-018825](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L549) | BR17_TS265_TC1 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-018826](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L550) | BR17_TS258_TC1 | BUYPASS ATL105 InComm Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-018827](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L551) | BR17_TS18_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return EMV Chip Data one byte over its documented maximum length → declined |
| [TC-018830](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L554) | BR17_TS26_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |
| [TC-018831](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L555) | BR17_TS2_TC1 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved |

</details>

<a id="p13"></a>

### 13. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [InComm_Stored_Value_Defect_Demo_Sheet.md - Defect 17](InComm_Stored_Value_Defect_Demo_Sheet.md#d17)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-018829** (BR17_TS1_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 553](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L553)) |
| **Test data** | step 1: [TD-TC-018829.json](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_data/TD-TC-018829.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 553](../../../../../../../Downloads/65_BR_dump_27_11/incomm_stored_value/test_cases/test_cases.jsonl#L553)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `incomm_stored_value:main:20261130-165656-7924e3` (validated 2026-11-30T16:57, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (121 test cases), 6 kinds of value awaited from the client or at run time (554 test cases), 7 findings the AI review checked and rejected (7 test cases), 421 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [InComm_Stored_Value_Defect_Demo_Sheet.md](InComm_Stored_Value_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key incomm_stored_value:main:20261130-165656-7924e3`
