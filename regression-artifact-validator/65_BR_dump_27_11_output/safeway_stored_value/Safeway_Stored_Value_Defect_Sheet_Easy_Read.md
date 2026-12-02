# Safeway Stored Value run 65BR-27-11 - defects explained simply

This is the easy-read version of [Safeway_Stored_Value_Defect_Demo_Sheet.md](Safeway_Stored_Value_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `safeway_stored_value`, main part, 542 test cases · run key `safeway_stored_value:main:20261130-170610-049ac3` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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
| 1 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p1) | High | TC-018900 | 59 | confirmed |
| 2 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p2) | High | TC-019457 | 1 | confirmed |
| 3 | [Totals Request does not match the transactions of the flow](#p3) | High | TC-018845 | 32 | confirmed |
| 4 | [Positive boundary test: the value is not at the documented limit or is not a valid value](#p4) | High | TC-019467 | 1 | confirmed |
| 5 | [CardLabel - new defect found by the AI review](#p5) | High | TC-018845 | - | found by the AI review |
| 6 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-018834 | 124 | not reviewed - the same finding was rejected on TC-018833 |
| 7 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p7) | High | TC-018933 | 12 | not reviewed - the same finding was rejected on TC-018932 |
| 8 | [The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)](#p8) | High | TC-019466 | 1 | not reviewed |
| 9 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-018837 | 415 | not reviewed - the same finding was rejected on TC-018832 |
| 10 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-018936 | 44 | not reviewed - the same finding was rejected on TC-018931 |
| 11 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-019032 | 7 | not reviewed - the same finding was rejected on TC-018992 |
| 12 | [Expected Response Code not stated for a step, or several codes accepted](#p12) | Medium | TC-018838 | 208 | not reviewed - the same finding was sent to BUYPASS / SME on TC-018845 |
| 13 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p13) | Low | TC-018964 | 36 | not reviewed |
| 14 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p14) | Low | TC-019465 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 59 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 1](Safeway_Stored_Value_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-018900** (BR18_TS5_TC2) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) ([test case line 65](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65)) |
| **Test data** | step 1: [TD-TC-018900.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json) · **step 2: [TD-TC-018900.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-018900.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `1031` |
| **Expected** | `CardDiscretionaryBlockData` = `3110` - the expiry as YYMM (the original's MMYY `1031` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Note: test_data_meta/TD-TC-018900.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1031' (October 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3110'; the file repeats '1031', which read as YYMM is month '31' - not a valid month. |
| **AI review** | **CONFIRMED** (medium): Worklist main E3: Opened TD-TC-018900.step1.purchase.json and TD-TC-018900.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1031) and repeats 1031, which read in the storage format YYMM is month 31 - not a valid month. The stored value card track support requirements give follow-on card data as Track 2 with the expiry in YYMM; the sidecar itself asks for the expiry as YYMM, and a declared stand-in must still be format-valid. |

**The test data lines - actual, then expected** (`TD-TC-018900.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "1031",
// expected
"CardDiscretionaryBlockData": "3110",  // INFO: the wire message sends AccountNumber '=' this value: 5560917117356465=1031; D-16: expiry as YYMM - the original's MMYY 1031 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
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
| [TC-018901](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L66) | BR18_TS5_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018902](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L67) | BR18_TS5_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018903](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L68) | BR18_TS5_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018905](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L70) | BR18_TS5_TC7 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-018906](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L71) | BR18_TS5_TC8 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-018907](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L72) | BR18_TS5_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018908](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L73) | BR18_TS5_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018909](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L74) | BR18_TS5_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-018910](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L75) | BR18_TS5_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-018911](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L76) | BR18_TS5_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-018912](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L77) | BR18_TS5_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018916](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L80) | BR18_TS6_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018917](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L81) | BR18_TS6_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018918](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L82) | BR18_TS6_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018919](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L83) | BR18_TS6_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018921](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L85) | BR18_TS6_TC7 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-018922](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L86) | BR18_TS6_TC8 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-018923](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L87) | BR18_TS6_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018924](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L88) | BR18_TS6_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018925](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L89) | BR18_TS6_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-018926](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L90) | BR18_TS6_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-018927](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L91) | BR18_TS6_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-018928](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L92) | BR18_TS6_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018932](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L95) | BR18_TS7_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018933](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L96) | BR18_TS7_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018934](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L97) | BR18_TS7_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018935](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L98) | BR18_TS7_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018937](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L100) | BR18_TS7_TC7 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-018938](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L101) | BR18_TS7_TC8 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-018939](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L102) | BR18_TS7_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018940](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L103) | BR18_TS7_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018941](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L104) | BR18_TS7_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-018942](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L105) | BR18_TS7_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-018943](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L106) | BR18_TS7_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107) | BR18_TS7_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-019124](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L271) | BR18_TS13_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019125](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L272) | BR18_TS13_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019130](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L276) | BR18_TS13_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved |
| [TC-019132](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L278) | BR18_TS13_TC17 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-019133](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L279) | BR18_TS13_TC18 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-019136](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L282) | BR18_TS13_TC21 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019137](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L283) | BR18_TS13_TC22 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-019157](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L299) | BR18_TS14_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019158](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L300) | BR18_TS14_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019163](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L304) | BR18_TS14_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-019165](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L306) | BR18_TS14_TC17 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-019166](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L307) | BR18_TS14_TC18 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-019169](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L310) | BR18_TS14_TC21 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019170](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L311) | BR18_TS14_TC22 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-019190](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L327) | BR18_TS15_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019191](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L328) | BR18_TS15_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019195](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L332) | BR18_TS15_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-019197](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L334) | BR18_TS15_TC17 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-019198](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L335) | BR18_TS15_TC18 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-019201](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L338) | BR18_TS15_TC21 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019202](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L339) | BR18_TS15_TC22 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-019420](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L503) | BR18_TS240_TC2 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019422](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L505) | BR18_TS241_TC2 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p2"></a>

### 2. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 2](Safeway_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-019457** (BR18_TS61_TC1) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined ([test case line 533](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533)) |
| **Test data** | **step 1: [TD-TC-019457.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json)** |
| **Where is the issue** | step 1, [TD-TC-019457.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-019457.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Terminal Identifier omitted') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-019457.json`):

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

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 32 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 3](Safeway_Stored_Value_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-018845** (BR18_TS1_TC15) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-018845.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json) · step 2: [TD-TC-018845.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json) · **step 3: [TD-TC-018845.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-018845.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Leave out the CC bucket and send Grand Total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-018845.step3.totals.json`):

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
| [TC-018846](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L15) | BR18_TS1_TC16 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018862](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30) | BR18_TS2_TC16 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018863](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L31) | BR18_TS2_TC17 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018880](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L47) | BR18_TS3_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018881](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L48) | BR18_TS3_TC16 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018896](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L62) | BR18_TS4_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018897](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L63) | BR18_TS4_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018912](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L77) | BR18_TS5_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018913](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L78) | BR18_TS5_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018928](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L92) | BR18_TS6_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018929](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L93) | BR18_TS6_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107) | BR18_TS7_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018945](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L108) | BR18_TS7_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018960](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L122) | BR18_TS8_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018961](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L123) | BR18_TS8_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018991](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L152) | BR18_TS9_TC30 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-018992](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L153) | BR18_TS9_TC31 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019031](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L191) | BR18_TS10_TC30 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019032](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L192) | BR18_TS10_TC31 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019067](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L223) | BR18_TS11_TC25 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019068](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L224) | BR18_TS11_TC26 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019105](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L256) | BR18_TS12_TC23 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019106](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L257) | BR18_TS12_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019138](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L284) | BR18_TS13_TC23 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019139](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L285) | BR18_TS13_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019171](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L312) | BR18_TS14_TC23 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019172](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L313) | BR18_TS14_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019203](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L340) | BR18_TS15_TC23 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019204](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L341) | BR18_TS15_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019237](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L368) | BR18_TS16_TC23 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019238](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L369) | BR18_TS16_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p4"></a>

### 4. Positive boundary test: the value is not at the documented limit or is not a valid value

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / X_BOUNDARY_NOT_AT_LIMIT · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 7](Safeway_Stored_Value_Defect_Demo_Sheet.md#d7)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-019467** (BR18_TS2_TC1) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved ([test case line 542](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542)) |
| **Test data** | **step 1: [TD-TC-019467.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json)** |
| **Where is the issue** | step 1, [TD-TC-019467.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105 |
| **Actual** | `5562784312368143` |
| **Expected** | A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved. |
| **What is the issue** | Note: test_data_meta/TD-TC-019467.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5562784312368143' has 16, so the boundary is not tested. |
| **AI review** | **CONFIRMED** (high): Worklist main E4: Opened TD-TC-019467.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. |

**The test data lines - actual, then expected** (`TD-TC-019467.json`):

```jsonc
// line 14 - actual
"AccountNumber": "5562784312368143",
// expected
"AccountNumber": "5562784312368143",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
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
| **Test case** | **TC-018845** (BR18_TS1_TC15) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-018845.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json) · step 2: [TD-TC-018845.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json) · step 3: [TD-TC-018845.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json) |
| **Where is the issue** | Step 3 Segment 105 -> CardLabel |
| **Actual** | 'CC  ' |
| **Expected** | 'SV2 ' for the Safeway Stored Value transactions of this flow |
| **What is the issue** | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-018845.step1.purchase.json, TD-TC-018845.step2.reversal.json, TD-TC-018845.step3.totals.json. The financial steps are Safeway Stored Value transactions (Prompt Code card type 078), but the totals request (line 20) puts them in the 'CC' category; Section 9.2 lists the 'SV2' category for them. The validator checks the arithmetic of the bucket only, not its label. |
| **AI review** | **NEW_DEFECT** (high) - recorded by copilot |

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.69** [AI review]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

The other test cases with this defect are named in 'What is the issue'.

<a id="p6"></a>

### 6. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 124 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 2](Safeway_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-018834** (BR18_TS1_TC4) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 3](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L3)) |
| **Test data** | **step 1: [TD-TC-018834.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018834.step1.purchase.json)** · **step 2: [TD-TC-018834.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018834.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-018834.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018834.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0078` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| **What is the issue** | '0078' has Card Type '078', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-018834.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-018833 and rejected it (high confidence): Worklist main C2: Opened TD-TC-018833.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Safeway Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 123 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-018835](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L4) | BR18_TS1_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018836](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L5) | BR18_TS1_TC6 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018840](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L9) | BR18_TS1_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018841](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L10) | BR18_TS1_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018850](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L18) | BR18_TS2_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018851](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L19) | BR18_TS2_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018852](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L20) | BR18_TS2_TC6 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018853](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L21) | BR18_TS2_TC7 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018857](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L25) | BR18_TS2_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018858](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L26) | BR18_TS2_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018868](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L35) | BR18_TS3_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018869](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L36) | BR18_TS3_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018870](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L37) | BR18_TS3_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018871](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L38) | BR18_TS3_TC6 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018875](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L42) | BR18_TS3_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018876](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L43) | BR18_TS3_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018884](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L50) | BR18_TS4_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018885](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L51) | BR18_TS4_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018886](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L52) | BR18_TS4_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018887](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L53) | BR18_TS4_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018891](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L57) | BR18_TS4_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018892](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L58) | BR18_TS4_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018900](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65) | BR18_TS5_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018901](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L66) | BR18_TS5_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018902](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L67) | BR18_TS5_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018903](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L68) | BR18_TS5_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018907](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L72) | BR18_TS5_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018908](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L73) | BR18_TS5_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018916](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L80) | BR18_TS6_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018917](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L81) | BR18_TS6_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018918](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L82) | BR18_TS6_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018919](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L83) | BR18_TS6_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018923](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L87) | BR18_TS6_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018924](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L88) | BR18_TS6_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018932](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L95) | BR18_TS7_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018933](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L96) | BR18_TS7_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018934](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L97) | BR18_TS7_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018935](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L98) | BR18_TS7_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018939](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L102) | BR18_TS7_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018940](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L103) | BR18_TS7_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018948](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L110) | BR18_TS8_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018949](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L111) | BR18_TS8_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018950](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L112) | BR18_TS8_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018951](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L113) | BR18_TS8_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018955](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L117) | BR18_TS8_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018956](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L118) | BR18_TS8_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-018975](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L136) | BR18_TS9_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-018976](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L137) | BR18_TS9_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018977](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L138) | BR18_TS9_TC16 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-018978](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L139) | BR18_TS9_TC17 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018989](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L150) | BR18_TS9_TC28 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018997](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L158) | BR18_TS9_TC36 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019014](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L174) | BR18_TS10_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019015](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L175) | BR18_TS10_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019016](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L176) | BR18_TS10_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019017](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L177) | BR18_TS10_TC16 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019029](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L189) | BR18_TS10_TC28 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019035](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L195) | BR18_TS10_TC34 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019053](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L210) | BR18_TS11_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019054](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L211) | BR18_TS11_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019055](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L212) | BR18_TS11_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019056](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L213) | BR18_TS11_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019065](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L221) | BR18_TS11_TC23 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019070](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L226) | BR18_TS11_TC28 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019077](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L231) | BR18_TS11_TC33 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-019078](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L232) | BR18_TS11_TC34 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-019091](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L243) | BR18_TS12_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019092](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L244) | BR18_TS12_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019093](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L245) | BR18_TS12_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019094](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L246) | BR18_TS12_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019103](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L254) | BR18_TS12_TC21 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019108](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L259) | BR18_TS12_TC26 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019124](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L271) | BR18_TS13_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019125](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L272) | BR18_TS13_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019126](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L273) | BR18_TS13_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019127](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L274) | BR18_TS13_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019136](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L282) | BR18_TS13_TC21 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019141](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L287) | BR18_TS13_TC26 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019157](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L299) | BR18_TS14_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019158](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L300) | BR18_TS14_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019159](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L301) | BR18_TS14_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019160](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L302) | BR18_TS14_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019169](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L310) | BR18_TS14_TC21 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019174](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L315) | BR18_TS14_TC26 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019190](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L327) | BR18_TS15_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019191](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L328) | BR18_TS15_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019192](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L329) | BR18_TS15_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019193](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L330) | BR18_TS15_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019201](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L338) | BR18_TS15_TC21 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019205](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L342) | BR18_TS15_TC25 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019223](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L355) | BR18_TS16_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019224](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L356) | BR18_TS16_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019225](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L357) | BR18_TS16_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019226](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L358) | BR18_TS16_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019235](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L366) | BR18_TS16_TC21 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019240](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L371) | BR18_TS16_TC26 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019300](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L412) | BR18_TS33_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Activate sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-019301](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L413) | BR18_TS33_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Activate sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-019320](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L426) | BR18_TS39_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-019321](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L427) | BR18_TS39_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-019340](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L440) | BR18_TS45_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-019341](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L441) | BR18_TS45_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-019360](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L454) | BR18_TS51_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-019361](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L455) | BR18_TS51_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-019380](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L468) | BR18_TS57_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-019381](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L469) | BR18_TS57_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-019412](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L495) | BR18_TS236_TC2 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019414](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L497) | BR18_TS237_TC3 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019416](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L499) | BR18_TS238_TC2 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019418](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L501) | BR18_TS239_TC2 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019420](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L503) | BR18_TS240_TC2 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019422](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L505) | BR18_TS241_TC2 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019424](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L507) | BR18_TS242_TC2 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019455](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L531) | BR18_TS56_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card Required field Sequence Number omitted → declined |
| [TC-019456](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L532) | BR18_TS26_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-019457](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) | BR18_TS61_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |
| [TC-019458](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L534) | BR18_TS18_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-019459](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L535) | BR18_TS9_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-019460](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L536) | BR18_TS17_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-019462](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L537) | BR18_TS244_TC1 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-019463](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L538) | BR18_TS237_TC1 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-019465](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L540) | BR18_TS1_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |
| [TC-019466](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L541) | BR18_TS26_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |

</details>

<a id="p7"></a>

### 7. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 12 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 2](Safeway_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-018933** (BR18_TS7_TC3) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 96](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L96)) |
| **Test data** | **step 1: [TD-TC-018933.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018933.step1.purchase.json)** · **step 2: [TD-TC-018933.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018933.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-018933.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018933.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-018933.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-018932 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-018932.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Safeway Stored Value test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 11 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-018934](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L97) | BR18_TS7_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-018935](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L98) | BR18_TS7_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-018939](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L102) | BR18_TS7_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-018940](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L103) | BR18_TS7_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-019190](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L327) | BR18_TS15_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-019191](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L328) | BR18_TS15_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019192](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L329) | BR18_TS15_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-019193](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L330) | BR18_TS15_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-019201](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L338) | BR18_TS15_TC21 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-019205](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L342) | BR18_TS15_TC25 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-019457](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) | BR18_TS61_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |

</details>

<a id="p8"></a>

### 8. The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / CARD_DATA_MISSING · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 2](Safeway_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-019466** (BR18_TS26_TC1) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined ([test case line 541](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L541)) |
| **Test data** | **step 1: [TD-TC-019466.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json)** |
| **Where is the issue** | step 1, [TD-TC-019466.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| **What is the issue** | This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. |

**The test data lines - actual, then expected** (`TD-TC-019466.json`):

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

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 415 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 6](Safeway_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-018837** (BR18_TS1_TC7) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved ([test case line 6](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L6)) |
| **Test data** | **step 1: [TD-TC-018837.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018837.json)** |
| **Where is the issue** | step 1, [TD-TC-018837.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018837.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0078` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| **What is the issue** | '0078' has Card Type '078', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-018837.json`):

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

**Note:** the AI review checked this same validator finding on TC-018832 and rejected it (high confidence): Worklist main C5: Opened TD-TC-018832.json. The validator expects card type 020 (Credit) on every request, but this is a Safeway Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 414 test cases with the same defect (ids only - click to open)</summary>

TC-018838 (BR18_TS1_TC8), TC-018839 (BR18_TS1_TC9), TC-018842 (BR18_TS1_TC12), TC-018843 (BR18_TS1_TC13), TC-018844 (BR18_TS1_TC14), TC-018845 (BR18_TS1_TC15), TC-018846 (BR18_TS1_TC16), TC-018847 (BR18_TS1_TC17), TC-018849 (BR18_TS2_TC3), TC-018854 (BR18_TS2_TC8), TC-018855 (BR18_TS2_TC9), TC-018856 (BR18_TS2_TC10), TC-018859 (BR18_TS2_TC13), TC-018860 (BR18_TS2_TC14), TC-018861 (BR18_TS2_TC15), TC-018862 (BR18_TS2_TC16), TC-018863 (BR18_TS2_TC17), TC-018864 (BR18_TS2_TC18), TC-018866 (BR18_TS3_TC1), TC-018867 (BR18_TS3_TC2), TC-018872 (BR18_TS3_TC7), TC-018873 (BR18_TS3_TC8), TC-018874 (BR18_TS3_TC9), TC-018877 (BR18_TS3_TC12), TC-018878 (BR18_TS3_TC13), TC-018879 (BR18_TS3_TC14), TC-018880 (BR18_TS3_TC15), TC-018881 (BR18_TS3_TC16), TC-018883 (BR18_TS4_TC1), TC-018888 (BR18_TS4_TC6), TC-018889 (BR18_TS4_TC7), TC-018890 (BR18_TS4_TC8), TC-018893 (BR18_TS4_TC11), TC-018894 (BR18_TS4_TC12), TC-018895 (BR18_TS4_TC13), TC-018896 (BR18_TS4_TC14), TC-018897 (BR18_TS4_TC15), TC-018899 (BR18_TS5_TC1), TC-018904 (BR18_TS5_TC6), TC-018905 (BR18_TS5_TC7), TC-018906 (BR18_TS5_TC8), TC-018909 (BR18_TS5_TC11), TC-018910 (BR18_TS5_TC12), TC-018911 (BR18_TS5_TC13), TC-018912 (BR18_TS5_TC14), TC-018913 (BR18_TS5_TC15), TC-018915 (BR18_TS6_TC1), TC-018920 (BR18_TS6_TC6), TC-018921 (BR18_TS6_TC7), TC-018922 (BR18_TS6_TC8), TC-018925 (BR18_TS6_TC11), TC-018926 (BR18_TS6_TC12), TC-018927 (BR18_TS6_TC13), TC-018928 (BR18_TS6_TC14), TC-018929 (BR18_TS6_TC15), TC-018931 (BR18_TS7_TC1), TC-018936 (BR18_TS7_TC6), TC-018937 (BR18_TS7_TC7), TC-018938 (BR18_TS7_TC8), TC-018941 (BR18_TS7_TC11), TC-018942 (BR18_TS7_TC12), TC-018943 (BR18_TS7_TC13), TC-018944 (BR18_TS7_TC14), TC-018945 (BR18_TS7_TC15), TC-018947 (BR18_TS8_TC1), TC-018952 (BR18_TS8_TC6), TC-018953 (BR18_TS8_TC7), TC-018954 (BR18_TS8_TC8), TC-018957 (BR18_TS8_TC11), TC-018958 (BR18_TS8_TC12), TC-018959 (BR18_TS8_TC13), TC-018960 (BR18_TS8_TC14), TC-018961 (BR18_TS8_TC15), TC-018963 (BR18_TS9_TC2), TC-018964 (BR18_TS9_TC3), TC-018965 (BR18_TS9_TC4), TC-018966 (BR18_TS9_TC5), TC-018967 (BR18_TS9_TC6), TC-018968 (BR18_TS9_TC7), TC-018969 (BR18_TS9_TC8), TC-018970 (BR18_TS9_TC9), TC-018971 (BR18_TS9_TC10), TC-018972 (BR18_TS9_TC11), TC-018973 (BR18_TS9_TC12), TC-018974 (BR18_TS9_TC13), TC-018979 (BR18_TS9_TC18), TC-018980 (BR18_TS9_TC19), TC-018981 (BR18_TS9_TC20), TC-018982 (BR18_TS9_TC21), TC-018983 (BR18_TS9_TC22), TC-018984 (BR18_TS9_TC23), TC-018985 (BR18_TS9_TC24), TC-018986 (BR18_TS9_TC25), TC-018987 (BR18_TS9_TC26), TC-018988 (BR18_TS9_TC27), TC-018990 (BR18_TS9_TC29), TC-018991 (BR18_TS9_TC30), TC-018992 (BR18_TS9_TC31), TC-018993 (BR18_TS9_TC32), TC-018994 (BR18_TS9_TC33), TC-018995 (BR18_TS9_TC34), TC-018996 (BR18_TS9_TC35), TC-018998 (BR18_TS9_TC37), TC-018999 (BR18_TS9_TC38), TC-019001 (BR18_TS9_TC39), TC-019002 (BR18_TS10_TC1), TC-019003 (BR18_TS10_TC2), TC-019004 (BR18_TS10_TC3), TC-019005 (BR18_TS10_TC4), TC-019006 (BR18_TS10_TC5), TC-019007 (BR18_TS10_TC6), TC-019008 (BR18_TS10_TC7), TC-019009 (BR18_TS10_TC8), TC-019010 (BR18_TS10_TC9), TC-019011 (BR18_TS10_TC10), TC-019012 (BR18_TS10_TC11), TC-019013 (BR18_TS10_TC12), TC-019018 (BR18_TS10_TC17), TC-019019 (BR18_TS10_TC18), TC-019020 (BR18_TS10_TC19), TC-019021 (BR18_TS10_TC20), TC-019022 (BR18_TS10_TC21), TC-019023 (BR18_TS10_TC22), TC-019024 (BR18_TS10_TC23), TC-019025 (BR18_TS10_TC24), TC-019026 (BR18_TS10_TC25), TC-019027 (BR18_TS10_TC26), TC-019028 (BR18_TS10_TC27), TC-019030 (BR18_TS10_TC29), TC-019031 (BR18_TS10_TC30), TC-019032 (BR18_TS10_TC31), TC-019033 (BR18_TS10_TC32), TC-019034 (BR18_TS10_TC33), TC-019036 (BR18_TS10_TC35), TC-019037 (BR18_TS10_TC36), TC-019039 (BR18_TS10_TC37), TC-019040 (BR18_TS11_TC1), TC-019041 (BR18_TS11_TC2), TC-019042 (BR18_TS11_TC3), TC-019044 (BR18_TS11_TC4), TC-019045 (BR18_TS11_TC5), TC-019046 (BR18_TS11_TC6), TC-019047 (BR18_TS11_TC7), TC-019049 (BR18_TS11_TC8), TC-019050 (BR18_TS11_TC9), TC-019051 (BR18_TS11_TC10), TC-019052 (BR18_TS11_TC11), TC-019057 (BR18_TS11_TC16), TC-019059 (BR18_TS11_TC17), TC-019060 (BR18_TS11_TC18), TC-019061 (BR18_TS11_TC19), TC-019062 (BR18_TS11_TC20), TC-019063 (BR18_TS11_TC21), TC-019064 (BR18_TS11_TC22), TC-019066 (BR18_TS11_TC24), TC-019067 (BR18_TS11_TC25), TC-019068 (BR18_TS11_TC26), TC-019069 (BR18_TS11_TC27), TC-019071 (BR18_TS11_TC29), TC-019072 (BR18_TS11_TC30), TC-019075 (BR18_TS11_TC31), TC-019076 (BR18_TS11_TC32), TC-019079 (BR18_TS11_TC35), TC-019080 (BR18_TS12_TC1), TC-019082 (BR18_TS12_TC2), TC-019083 (BR18_TS12_TC3), TC-019084 (BR18_TS12_TC4), TC-019085 (BR18_TS12_TC5), TC-019087 (BR18_TS12_TC6), TC-019088 (BR18_TS12_TC7), TC-019089 (BR18_TS12_TC8), TC-019090 (BR18_TS12_TC9), TC-019095 (BR18_TS12_TC14), TC-019097 (BR18_TS12_TC15), TC-019098 (BR18_TS12_TC16), TC-019099 (BR18_TS12_TC17), TC-019100 (BR18_TS12_TC18), TC-019101 (BR18_TS12_TC19), TC-019102 (BR18_TS12_TC20), TC-019104 (BR18_TS12_TC22), TC-019105 (BR18_TS12_TC23), TC-019106 (BR18_TS12_TC24), TC-019107 (BR18_TS12_TC25), TC-019109 (BR18_TS12_TC27), TC-019110 (BR18_TS12_TC28), TC-019113 (BR18_TS13_TC1), TC-019115 (BR18_TS13_TC2), TC-019116 (BR18_TS13_TC3), TC-019117 (BR18_TS13_TC4), TC-019118 (BR18_TS13_TC5), TC-019120 (BR18_TS13_TC6), TC-019121 (BR18_TS13_TC7), TC-019122 (BR18_TS13_TC8), TC-019123 (BR18_TS13_TC9), TC-019128 (BR18_TS13_TC14), TC-019130 (BR18_TS13_TC15), TC-019131 (BR18_TS13_TC16), TC-019132 (BR18_TS13_TC17), TC-019133 (BR18_TS13_TC18), TC-019134 (BR18_TS13_TC19), TC-019135 (BR18_TS13_TC20), TC-019137 (BR18_TS13_TC22), TC-019138 (BR18_TS13_TC23), TC-019139 (BR18_TS13_TC24), TC-019140 (BR18_TS13_TC25), TC-019142 (BR18_TS13_TC27), TC-019143 (BR18_TS13_TC28), TC-019146 (BR18_TS14_TC1), TC-019148 (BR18_TS14_TC2), TC-019149 (BR18_TS14_TC3), TC-019150 (BR18_TS14_TC4), TC-019151 (BR18_TS14_TC5), TC-019153 (BR18_TS14_TC6), TC-019154 (BR18_TS14_TC7), TC-019155 (BR18_TS14_TC8), TC-019156 (BR18_TS14_TC9), TC-019161 (BR18_TS14_TC14), TC-019163 (BR18_TS14_TC15), TC-019164 (BR18_TS14_TC16), TC-019165 (BR18_TS14_TC17), TC-019166 (BR18_TS14_TC18), TC-019167 (BR18_TS14_TC19), TC-019168 (BR18_TS14_TC20), TC-019170 (BR18_TS14_TC22), TC-019171 (BR18_TS14_TC23), TC-019172 (BR18_TS14_TC24), TC-019173 (BR18_TS14_TC25), TC-019175 (BR18_TS14_TC27), TC-019176 (BR18_TS14_TC28), TC-019179 (BR18_TS15_TC1), TC-019181 (BR18_TS15_TC2), TC-019182 (BR18_TS15_TC3), TC-019183 (BR18_TS15_TC4), TC-019184 (BR18_TS15_TC5), TC-019186 (BR18_TS15_TC6), TC-019187 (BR18_TS15_TC7), TC-019188 (BR18_TS15_TC8), TC-019189 (BR18_TS15_TC9), TC-019194 (BR18_TS15_TC14), TC-019195 (BR18_TS15_TC15), TC-019196 (BR18_TS15_TC16), TC-019197 (BR18_TS15_TC17), TC-019198 (BR18_TS15_TC18), TC-019199 (BR18_TS15_TC19), TC-019200 (BR18_TS15_TC20), TC-019202 (BR18_TS15_TC22), TC-019203 (BR18_TS15_TC23), TC-019204 (BR18_TS15_TC24), TC-019206 (BR18_TS15_TC26), TC-019207 (BR18_TS15_TC27), TC-019211 (BR18_TS15_TC28), TC-019212 (BR18_TS16_TC1), TC-019214 (BR18_TS16_TC2), TC-019215 (BR18_TS16_TC3), TC-019216 (BR18_TS16_TC4), TC-019217 (BR18_TS16_TC5), TC-019219 (BR18_TS16_TC6), TC-019220 (BR18_TS16_TC7), TC-019221 (BR18_TS16_TC8), TC-019222 (BR18_TS16_TC9), TC-019227 (BR18_TS16_TC14), TC-019229 (BR18_TS16_TC15), TC-019230 (BR18_TS16_TC16), TC-019231 (BR18_TS16_TC17), TC-019232 (BR18_TS16_TC18), TC-019233 (BR18_TS16_TC19), TC-019234 (BR18_TS16_TC20), TC-019236 (BR18_TS16_TC22), TC-019237 (BR18_TS16_TC23), TC-019238 (BR18_TS16_TC24), TC-019239 (BR18_TS16_TC25), TC-019241 (BR18_TS16_TC27), TC-019242 (BR18_TS16_TC28), TC-019245 (BR18_TS17_TC2), TC-019246 (BR18_TS17_TC3), TC-019247 (BR18_TS17_TC4), TC-019249 (BR18_TS18_TC2), TC-019250 (BR18_TS18_TC3), TC-019251 (BR18_TS18_TC4), TC-019253 (BR18_TS19_TC1), TC-019254 (BR18_TS19_TC2), TC-019256 (BR18_TS20_TC1), TC-019257 (BR18_TS20_TC2), TC-019259 (BR18_TS21_TC1), TC-019260 (BR18_TS21_TC2), TC-019262 (BR18_TS22_TC1), TC-019263 (BR18_TS22_TC2), TC-019265 (BR18_TS23_TC1), TC-019266 (BR18_TS23_TC2), TC-019268 (BR18_TS24_TC1), TC-019269 (BR18_TS24_TC2), TC-019271 (BR18_TS25_TC1), TC-019272 (BR18_TS25_TC2), TC-019273 (BR18_TS25_TC3), TC-019275 (BR18_TS26_TC3), TC-019276 (BR18_TS26_TC4), TC-019277 (BR18_TS26_TC5), TC-019279 (BR18_TS27_TC1), TC-019280 (BR18_TS27_TC2), TC-019282 (BR18_TS28_TC1), TC-019283 (BR18_TS28_TC2), TC-019285 (BR18_TS29_TC1), TC-019286 (BR18_TS29_TC2), TC-019288 (BR18_TS30_TC1), TC-019289 (BR18_TS30_TC2), TC-019291 (BR18_TS31_TC1), TC-019292 (BR18_TS31_TC2), TC-019294 (BR18_TS32_TC1), TC-019295 (BR18_TS32_TC2), TC-019297 (BR18_TS33_TC1), TC-019298 (BR18_TS33_TC2), TC-019302 (BR18_TS34_TC1), TC-019303 (BR18_TS34_TC2), TC-019305 (BR18_TS35_TC1), TC-019306 (BR18_TS35_TC2), TC-019308 (BR18_TS36_TC1), TC-019309 (BR18_TS36_TC2), TC-019311 (BR18_TS37_TC1), TC-019312 (BR18_TS37_TC2), TC-019314 (BR18_TS38_TC1), TC-019315 (BR18_TS38_TC2), TC-019317 (BR18_TS39_TC1), TC-019318 (BR18_TS39_TC2), TC-019322 (BR18_TS40_TC1), TC-019323 (BR18_TS40_TC2), TC-019325 (BR18_TS41_TC1), TC-019326 (BR18_TS41_TC2), TC-019328 (BR18_TS42_TC1), TC-019329 (BR18_TS42_TC2), TC-019331 (BR18_TS43_TC1), TC-019332 (BR18_TS43_TC2), TC-019334 (BR18_TS44_TC1), TC-019335 (BR18_TS44_TC2), TC-019337 (BR18_TS45_TC1), TC-019338 (BR18_TS45_TC2), TC-019342 (BR18_TS46_TC1), TC-019343 (BR18_TS46_TC2), TC-019345 (BR18_TS47_TC1), TC-019346 (BR18_TS47_TC2), TC-019348 (BR18_TS48_TC1), TC-019349 (BR18_TS48_TC2), TC-019351 (BR18_TS49_TC1), TC-019352 (BR18_TS49_TC2), TC-019354 (BR18_TS50_TC1), TC-019355 (BR18_TS50_TC2), TC-019357 (BR18_TS51_TC1), TC-019358 (BR18_TS51_TC2), TC-019362 (BR18_TS52_TC1), TC-019363 (BR18_TS52_TC2), TC-019365 (BR18_TS53_TC1), TC-019366 (BR18_TS53_TC2), TC-019368 (BR18_TS54_TC1), TC-019369 (BR18_TS54_TC2), TC-019371 (BR18_TS55_TC1), TC-019372 (BR18_TS55_TC2), TC-019374 (BR18_TS56_TC2), TC-019375 (BR18_TS56_TC3), TC-019377 (BR18_TS57_TC1), TC-019378 (BR18_TS57_TC2), TC-019382 (BR18_TS58_TC1), TC-019383 (BR18_TS58_TC2), TC-019385 (BR18_TS59_TC1), TC-019386 (BR18_TS59_TC2), TC-019388 (BR18_TS60_TC1), TC-019389 (BR18_TS60_TC2), TC-019391 (BR18_TS61_TC2), TC-019392 (BR18_TS61_TC3), TC-019394 (BR18_TS62_TC1), TC-019395 (BR18_TS62_TC2), TC-019397 (BR18_TS63_TC1), TC-019398 (BR18_TS64_TC1), TC-019399 (BR18_TS65_TC1), TC-019400 (BR18_TS66_TC1), TC-019401 (BR18_TS67_TC1), TC-019402 (BR18_TS68_TC1), TC-019403 (BR18_TS69_TC1), TC-019404 (BR18_TS70_TC1), TC-019405 (BR18_TS71_TC1), TC-019406 (BR18_TS72_TC1), TC-019407 (BR18_TS73_TC1), TC-019408 (BR18_TS74_TC1), TC-019409 (BR18_TS75_TC1), TC-019410 (BR18_TS76_TC1), TC-019411 (BR18_TS236_TC1), TC-019413 (BR18_TS237_TC2), TC-019415 (BR18_TS238_TC1), TC-019417 (BR18_TS239_TC1), TC-019419 (BR18_TS240_TC1), TC-019421 (BR18_TS241_TC1), TC-019423 (BR18_TS242_TC1), TC-019425 (BR18_TS243_TC1), TC-019426 (BR18_TS243_TC2), TC-019428 (BR18_TS244_TC2), TC-019429 (BR18_TS244_TC3), TC-019431 (BR18_TS245_TC1), TC-019433 (BR18_TS246_TC1), TC-019435 (BR18_TS247_TC1), TC-019437 (BR18_TS248_TC1), TC-019439 (BR18_TS249_TC1), TC-019441 (BR18_TS250_TC1), TC-019442 (BR18_TS251_TC1), TC-019443 (BR18_TS252_TC1), TC-019444 (BR18_TS253_TC1), TC-019445 (BR18_TS254_TC1), TC-019446 (BR18_TS255_TC1), TC-019447 (BR18_TS256_TC1), TC-019448 (BR18_TS257_TC1), TC-019449 (BR18_TS258_TC1), TC-019450 (BR18_TS259_TC1), TC-019451 (BR18_TS260_TC1), TC-019452 (BR18_TS261_TC1), TC-019453 (BR18_TS262_TC1), TC-019454 (BR18_TS263_TC1), TC-019467 (BR18_TS2_TC1)

</details>

<a id="p10"></a>

### 10. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 44 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 6](Safeway_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-018936** (BR18_TS7_TC6) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved ([test case line 99](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L99)) |
| **Test data** | **step 1: [TD-TC-018936.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018936.json)** |
| **Where is the issue** | step 1, [TD-TC-018936.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018936.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 082` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-018936.json`):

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

**Note:** the AI review checked this same validator finding on TC-018931 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-018931.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a Safeway Stored Value test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 43 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-018937](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L100) | BR18_TS7_TC7 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-018938](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L101) | BR18_TS7_TC8 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-018941](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L104) | BR18_TS7_TC11 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-018942](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L105) | BR18_TS7_TC12 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-018943](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L106) | BR18_TS7_TC13 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107) | BR18_TS7_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-018945](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L108) | BR18_TS7_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019179](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L318) | BR18_TS15_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-019181](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L319) | BR18_TS15_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with Currency Code Information → approved |
| [TC-019182](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L320) | BR18_TS15_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with Market-Specific Data Indicator Information → approved |
| [TC-019183](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L321) | BR18_TS15_TC4 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with User Data Information → approved |
| [TC-019184](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L322) | BR18_TS15_TC5 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with Card Acceptor Terminal Identifier Information → approved |
| [TC-019186](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L323) | BR18_TS15_TC6 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with Country Subdivision → approved |
| [TC-019187](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L324) | BR18_TS15_TC7 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with Cardholder Language → approved |
| [TC-019188](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L325) | BR18_TS15_TC8 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with Experience Provider Value → approved |
| [TC-019189](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L326) | BR18_TS15_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with Real Time Account Updater Request Data → approved |
| [TC-019194](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L331) | BR18_TS15_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with avs = true → approved |
| [TC-019195](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L332) | BR18_TS15_TC15 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-019196](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L333) | BR18_TS15_TC16 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-019197](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L334) | BR18_TS15_TC17 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-019198](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L335) | BR18_TS15_TC18 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-019199](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L336) | BR18_TS15_TC19 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-019200](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L337) | BR18_TS15_TC20 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-019202](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L339) | BR18_TS15_TC22 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-019203](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L340) | BR18_TS15_TC23 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-019204](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L341) | BR18_TS15_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019206](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L343) | BR18_TS15_TC26 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only (Real Time Account Updater Response Segment returned) → approved |
| [TC-019207](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L344) | BR18_TS15_TC27 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-019211](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L345) | BR18_TS15_TC28 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with CVV Information (match), result returned → approved |
| [TC-019265](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L388) | BR18_TS23_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-019266](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L389) | BR18_TS23_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-019291](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L406) | BR18_TS31_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Balance Inquiry → approved |
| [TC-019292](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L407) | BR18_TS31_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-019311](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L420) | BR18_TS37_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Activate → approved |
| [TC-019312](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L421) | BR18_TS37_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Activate, then Totals Request (totals include it) → approved |
| [TC-019331](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L434) | BR18_TS43_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Deactivate → approved |
| [TC-019332](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L435) | BR18_TS43_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Deactivate, then Totals Request (totals include it) → approved |
| [TC-019351](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L448) | BR18_TS49_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Balance Merge → approved |
| [TC-019352](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L449) | BR18_TS49_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Balance Merge, then Totals Request (totals include it) → approved |
| [TC-019371](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L462) | BR18_TS55_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Replace Card → approved |
| [TC-019372](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L463) | BR18_TS55_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Replace Card, then Totals Request (totals include it) → approved |
| [TC-019391](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L476) | BR18_TS61_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card → approved |
| [TC-019392](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L477) | BR18_TS61_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 6](Safeway_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-019032** (BR18_TS10_TC31) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved ([test case line 192](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L192)) |
| **Test data** | step 1: [TD-TC-019032.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019032.step1.auth-only.json) · **step 2: [TD-TC-019032.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019032.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-019032.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019032.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `AO  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'AO  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-019032.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-018992 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-018992.step1.auth-only.json, TD-TC-018992.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 6 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-019068](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L224) | BR18_TS11_TC26 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019106](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L257) | BR18_TS12_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019139](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L285) | BR18_TS13_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019172](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L313) | BR18_TS14_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019204](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L341) | BR18_TS15_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-019238](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L369) | BR18_TS16_TC24 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p12"></a>

### 12. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 208 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 12](Safeway_Stored_Value_Defect_Demo_Sheet.md#d12)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-018838** (BR18_TS1_TC8) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved ([test case line 7](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L7)) |
| **Test data** | step 1: [TD-TC-018838.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018838.step1.purchase.json) · step 2: [TD-TC-018838.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018838.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 7](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L7)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-018845 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-018845.step1.purchase.json, TD-TC-018845.step2.reversal.json, TD-TC-018845.step3.totals.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 207 test cases with the same defect (ids only - click to open)</summary>

TC-018839 (BR18_TS1_TC9), TC-018840 (BR18_TS1_TC10), TC-018842 (BR18_TS1_TC12), TC-018843 (BR18_TS1_TC13), TC-018844 (BR18_TS1_TC14), TC-018855 (BR18_TS2_TC9), TC-018856 (BR18_TS2_TC10), TC-018857 (BR18_TS2_TC11), TC-018859 (BR18_TS2_TC13), TC-018860 (BR18_TS2_TC14), TC-018861 (BR18_TS2_TC15), TC-018862 (BR18_TS2_TC16), TC-018866 (BR18_TS3_TC1), TC-018873 (BR18_TS3_TC8), TC-018874 (BR18_TS3_TC9), TC-018875 (BR18_TS3_TC10), TC-018877 (BR18_TS3_TC12), TC-018878 (BR18_TS3_TC13), TC-018879 (BR18_TS3_TC14), TC-018880 (BR18_TS3_TC15), TC-018889 (BR18_TS4_TC7), TC-018890 (BR18_TS4_TC8), TC-018891 (BR18_TS4_TC9), TC-018893 (BR18_TS4_TC11), TC-018894 (BR18_TS4_TC12), TC-018895 (BR18_TS4_TC13), TC-018896 (BR18_TS4_TC14), TC-018905 (BR18_TS5_TC7), TC-018906 (BR18_TS5_TC8), TC-018907 (BR18_TS5_TC9), TC-018909 (BR18_TS5_TC11), TC-018910 (BR18_TS5_TC12), TC-018911 (BR18_TS5_TC13), TC-018912 (BR18_TS5_TC14), TC-018921 (BR18_TS6_TC7), TC-018922 (BR18_TS6_TC8), TC-018923 (BR18_TS6_TC9), TC-018925 (BR18_TS6_TC11), TC-018926 (BR18_TS6_TC12), TC-018927 (BR18_TS6_TC13), TC-018928 (BR18_TS6_TC14), TC-018937 (BR18_TS7_TC7), TC-018938 (BR18_TS7_TC8), TC-018939 (BR18_TS7_TC9), TC-018941 (BR18_TS7_TC11), TC-018942 (BR18_TS7_TC12), TC-018943 (BR18_TS7_TC13), TC-018944 (BR18_TS7_TC14), TC-018953 (BR18_TS8_TC7), TC-018954 (BR18_TS8_TC8), TC-018955 (BR18_TS8_TC9), TC-018957 (BR18_TS8_TC11), TC-018958 (BR18_TS8_TC12), TC-018959 (BR18_TS8_TC13), TC-018960 (BR18_TS8_TC14), TC-018981 (BR18_TS9_TC20), TC-018983 (BR18_TS9_TC22), TC-018984 (BR18_TS9_TC23), TC-018989 (BR18_TS9_TC28), TC-018990 (BR18_TS9_TC29), TC-019021 (BR18_TS10_TC20), TC-019023 (BR18_TS10_TC22), TC-019024 (BR18_TS10_TC23), TC-019029 (BR18_TS10_TC28), TC-019030 (BR18_TS10_TC29), TC-019040 (BR18_TS11_TC1), TC-019059 (BR18_TS11_TC17), TC-019061 (BR18_TS11_TC19), TC-019062 (BR18_TS11_TC20), TC-019065 (BR18_TS11_TC23), TC-019066 (BR18_TS11_TC24), TC-019079 (BR18_TS11_TC35), TC-019097 (BR18_TS12_TC15), TC-019099 (BR18_TS12_TC17), TC-019100 (BR18_TS12_TC18), TC-019103 (BR18_TS12_TC21), TC-019104 (BR18_TS12_TC22), TC-019130 (BR18_TS13_TC15), TC-019132 (BR18_TS13_TC17), TC-019133 (BR18_TS13_TC18), TC-019136 (BR18_TS13_TC21), TC-019137 (BR18_TS13_TC22), TC-019163 (BR18_TS14_TC15), TC-019165 (BR18_TS14_TC17), TC-019166 (BR18_TS14_TC18), TC-019169 (BR18_TS14_TC21), TC-019170 (BR18_TS14_TC22), TC-019195 (BR18_TS15_TC15), TC-019197 (BR18_TS15_TC17), TC-019198 (BR18_TS15_TC18), TC-019201 (BR18_TS15_TC21), TC-019202 (BR18_TS15_TC22), TC-019229 (BR18_TS16_TC15), TC-019231 (BR18_TS16_TC17), TC-019232 (BR18_TS16_TC18), TC-019235 (BR18_TS16_TC21), TC-019236 (BR18_TS16_TC22), TC-019245 (BR18_TS17_TC2), TC-019246 (BR18_TS17_TC3), TC-019247 (BR18_TS17_TC4), TC-019249 (BR18_TS18_TC2), TC-019250 (BR18_TS18_TC3), TC-019251 (BR18_TS18_TC4), TC-019253 (BR18_TS19_TC1), TC-019254 (BR18_TS19_TC2), TC-019256 (BR18_TS20_TC1), TC-019257 (BR18_TS20_TC2), TC-019259 (BR18_TS21_TC1), TC-019260 (BR18_TS21_TC2), TC-019262 (BR18_TS22_TC1), TC-019263 (BR18_TS22_TC2), TC-019265 (BR18_TS23_TC1), TC-019266 (BR18_TS23_TC2), TC-019268 (BR18_TS24_TC1), TC-019269 (BR18_TS24_TC2), TC-019271 (BR18_TS25_TC1), TC-019272 (BR18_TS25_TC2), TC-019273 (BR18_TS25_TC3), TC-019275 (BR18_TS26_TC3), TC-019276 (BR18_TS26_TC4), TC-019277 (BR18_TS26_TC5), TC-019279 (BR18_TS27_TC1), TC-019280 (BR18_TS27_TC2), TC-019282 (BR18_TS28_TC1), TC-019283 (BR18_TS28_TC2), TC-019285 (BR18_TS29_TC1), TC-019286 (BR18_TS29_TC2), TC-019288 (BR18_TS30_TC1), TC-019289 (BR18_TS30_TC2), TC-019291 (BR18_TS31_TC1), TC-019292 (BR18_TS31_TC2), TC-019294 (BR18_TS32_TC1), TC-019295 (BR18_TS32_TC2), TC-019297 (BR18_TS33_TC1), TC-019298 (BR18_TS33_TC2), TC-019302 (BR18_TS34_TC1), TC-019303 (BR18_TS34_TC2), TC-019305 (BR18_TS35_TC1), TC-019306 (BR18_TS35_TC2), TC-019308 (BR18_TS36_TC1), TC-019309 (BR18_TS36_TC2), TC-019311 (BR18_TS37_TC1), TC-019312 (BR18_TS37_TC2), TC-019314 (BR18_TS38_TC1), TC-019315 (BR18_TS38_TC2), TC-019317 (BR18_TS39_TC1), TC-019318 (BR18_TS39_TC2), TC-019322 (BR18_TS40_TC1), TC-019323 (BR18_TS40_TC2), TC-019325 (BR18_TS41_TC1), TC-019326 (BR18_TS41_TC2), TC-019328 (BR18_TS42_TC1), TC-019329 (BR18_TS42_TC2), TC-019331 (BR18_TS43_TC1), TC-019332 (BR18_TS43_TC2), TC-019334 (BR18_TS44_TC1), TC-019335 (BR18_TS44_TC2), TC-019337 (BR18_TS45_TC1), TC-019338 (BR18_TS45_TC2), TC-019342 (BR18_TS46_TC1), TC-019343 (BR18_TS46_TC2), TC-019345 (BR18_TS47_TC1), TC-019346 (BR18_TS47_TC2), TC-019348 (BR18_TS48_TC1), TC-019349 (BR18_TS48_TC2), TC-019351 (BR18_TS49_TC1), TC-019352 (BR18_TS49_TC2), TC-019354 (BR18_TS50_TC1), TC-019355 (BR18_TS50_TC2), TC-019357 (BR18_TS51_TC1), TC-019358 (BR18_TS51_TC2), TC-019362 (BR18_TS52_TC1), TC-019363 (BR18_TS52_TC2), TC-019365 (BR18_TS53_TC1), TC-019366 (BR18_TS53_TC2), TC-019368 (BR18_TS54_TC1), TC-019369 (BR18_TS54_TC2), TC-019371 (BR18_TS55_TC1), TC-019372 (BR18_TS55_TC2), TC-019374 (BR18_TS56_TC2), TC-019375 (BR18_TS56_TC3), TC-019377 (BR18_TS57_TC1), TC-019378 (BR18_TS57_TC2), TC-019382 (BR18_TS58_TC1), TC-019383 (BR18_TS58_TC2), TC-019385 (BR18_TS59_TC1), TC-019386 (BR18_TS59_TC2), TC-019388 (BR18_TS60_TC1), TC-019389 (BR18_TS60_TC2), TC-019391 (BR18_TS61_TC2), TC-019392 (BR18_TS61_TC3), TC-019394 (BR18_TS62_TC1), TC-019395 (BR18_TS62_TC2), TC-019412 (BR18_TS236_TC2), TC-019414 (BR18_TS237_TC3), TC-019416 (BR18_TS238_TC2), TC-019418 (BR18_TS239_TC2), TC-019420 (BR18_TS240_TC2), TC-019422 (BR18_TS241_TC2), TC-019424 (BR18_TS242_TC2), TC-019441 (BR18_TS250_TC1), TC-019442 (BR18_TS251_TC1), TC-019443 (BR18_TS252_TC1), TC-019444 (BR18_TS253_TC1), TC-019445 (BR18_TS254_TC1), TC-019446 (BR18_TS255_TC1), TC-019447 (BR18_TS256_TC1)

</details>

<a id="p13"></a>

### 13. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 36 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 17](Safeway_Stored_Value_Defect_Demo_Sheet.md#d17)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-018964** (BR18_TS9_TC3) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L125)) |
| **Test data** | step 1: [TD-TC-018964.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018964.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L125)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 35 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-018970](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L131) | BR18_TS9_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Final Amount Indicator → approved |
| [TC-018971](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L132) | BR18_TS9_TC10 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Country Subdivision → approved |
| [TC-018979](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L140) | BR18_TS9_TC18 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved |
| [TC-019003](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L163) | BR18_TS10_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Point-of-Service Entry Mode Information → approved |
| [TC-019009](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L169) | BR18_TS10_TC8 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Final Amount Indicator → approved |
| [TC-019010](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L170) | BR18_TS10_TC9 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Country Subdivision → approved |
| [TC-019018](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L178) | BR18_TS10_TC17 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved |
| [TC-019042](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L201) | BR18_TS11_TC3 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved |
| [TC-019049](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L206) | BR18_TS11_TC8 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-019057](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L214) | BR18_TS11_TC16 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-019080](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L234) | BR18_TS12_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved |
| [TC-019087](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L239) | BR18_TS12_TC6 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-019095](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L247) | BR18_TS12_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-019113](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L262) | BR18_TS13_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved |
| [TC-019120](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L267) | BR18_TS13_TC6 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Country Subdivision → approved |
| [TC-019128](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L275) | BR18_TS13_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved |
| [TC-019146](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L290) | BR18_TS14_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only → approved |
| [TC-019153](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L295) | BR18_TS14_TC6 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only with Country Subdivision → approved |
| [TC-019161](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L303) | BR18_TS14_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved |
| [TC-019179](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L318) | BR18_TS15_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-019186](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L323) | BR18_TS15_TC6 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with Country Subdivision → approved |
| [TC-019194](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L331) | BR18_TS15_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Authorization Only with avs = true → approved |
| [TC-019212](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L346) | BR18_TS16_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved |
| [TC-019219](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L351) | BR18_TS16_TC6 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Country Subdivision → approved |
| [TC-019227](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L359) | BR18_TS16_TC14 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved |
| [TC-019455](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L531) | BR18_TS56_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card Required field Sequence Number omitted → declined |
| [TC-019456](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L532) | BR18_TS26_TC2 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-019457](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) | BR18_TS61_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |
| [TC-019458](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L534) | BR18_TS18_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-019459](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L535) | BR18_TS9_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-019460](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L536) | BR18_TS17_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-019462](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L537) | BR18_TS244_TC1 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-019463](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L538) | BR18_TS237_TC1 | BUYPASS ATL105 Safeway Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-019466](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L541) | BR18_TS26_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |
| [TC-019467](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542) | BR18_TS2_TC1 | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved |

</details>

<a id="p14"></a>

### 14. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [Safeway_Stored_Value_Defect_Demo_Sheet.md - Defect 17](Safeway_Stored_Value_Defect_Demo_Sheet.md#d17)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-019465** (BR18_TS1_TC1) - BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 540](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L540)) |
| **Test data** | step 1: [TD-TC-019465.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019465.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 540](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L540)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `safeway_stored_value:main:20261130-170610-049ac3` (validated 2026-11-30T17:06, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (121 test cases), 6 kinds of value awaited from the client or at run time (541 test cases), 7 findings the AI review checked and rejected (7 test cases), 416 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [Safeway_Stored_Value_Defect_Demo_Sheet.md](Safeway_Stored_Value_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key safeway_stored_value:main:20261130-170610-049ac3`
