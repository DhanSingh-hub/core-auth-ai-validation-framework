# NetSpend Stored Value run 65BR-27-11 - defects explained simply

This is the easy-read version of [NetSpend_Stored_Value_Defect_Demo_Sheet.md](NetSpend_Stored_Value_Defect_Demo_Sheet.md) for manual validation. It lists only the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and **where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same defect are listed by name only.

Run `netspend_stored_value`, main part, 542 test cases · run key `netspend_stored_value:main:20261130-170612-b5bff0` · generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.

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
| 1 | [Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#p1) | High | TC-021152 | 59 | confirmed |
| 2 | [Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)](#p2) | High | TC-021709 | 1 | confirmed |
| 3 | [Totals Request does not match the transactions of the flow](#p3) | High | TC-021097 | 32 | confirmed |
| 4 | [Positive boundary test: the value is not at the documented limit or is not a valid value](#p4) | High | TC-021719 | 1 | confirmed |
| 5 | [CardLabel - new defect found by the AI review](#p5) | High | TC-021097 | - | found by the AI review |
| 6 | [Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)](#p6) | High | TC-021086 | 124 | not reviewed - the same finding was rejected on TC-021085 |
| 7 | [The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)](#p7) | High | TC-021185 | 12 | not reviewed - the same finding was rejected on TC-021184 |
| 8 | [The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)](#p8) | High | TC-021718 | 1 | not reviewed |
| 9 | [Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p9) | High | TC-021089 | 415 | not reviewed - the same finding was rejected on TC-021084 |
| 10 | [The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p10) | High | TC-021188 | 44 | not reviewed - the same finding was rejected on TC-021183 |
| 11 | [Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))](#p11) | High | TC-021284 | 7 | not reviewed - the same finding was rejected on TC-021244 |
| 12 | [Expected Response Code not stated for a step, or several codes accepted](#p12) | Medium | TC-021090 | 208 | not reviewed - the same finding was sent to BUYPASS / SME on TC-021097 |
| 13 | [The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p13) | Low | TC-021216 | 36 | not reviewed |
| 14 | [The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)](#p14) | Low | TC-021717 | 1 | not reviewed |

## Defects

The test case or its test data breaks ATL105 and must be corrected by the AI team.

<a id="p1"></a>

### 1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (medium confidence) · **Test cases with this defect:** 59 · **Priority:** High · **Defect id:** D-16 / FIELD_12 · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 1](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d1)

**In simple words:** A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend.

| Example | |
|---|---|
| **Test case** | **TC-021152** (BR23_TS5_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) ([test case line 65](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L65)) |
| **Test data** | step 1: [TD-TC-021152.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021152.step1.purchase.json) · **step 2: [TD-TC-021152.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021152.step2.reversal.json)** |
| **Where is the issue** | step 2, [TD-TC-021152.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021152.step2.reversal.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `0331` |
| **Expected** | `CardDiscretionaryBlockData` = `3103` - the expiry as YYMM (the original's MMYY `0331` with month and year swapped), as every follow-on transaction sends it. |
| **What is the issue** | Note: test_data_meta/TD-TC-021152.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0331' (March 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3103'; the file repeats '0331', which read as YYMM is month '31' - not a valid month. |
| **AI review** | **CONFIRMED** (medium): Worklist main E3: Opened TD-TC-021152.step1.purchase.json and TD-TC-021152.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0331) and repeats 0331, which read in the storage format YYMM is month 31 - not a valid month. The stored value card track support requirements give follow-on card data as Track 2 with the expiry in YYMM; the sidecar itself asks for the expiry as YYMM, and a declared stand-in must still be format-valid. |

**The test data lines - actual, then expected** (`TD-TC-021152.step2.reversal.json`):

```jsonc
// line 15 - actual
"CardDiscretionaryBlockData": "0331",
// expected
"CardDiscretionaryBlockData": "3103",  // INFO: the wire message sends AccountNumber '=' this value: 5561063288317512=0331; D-16: expiry as YYMM - the original's MMYY 0331 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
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
| [TC-021153](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L66) | BR23_TS5_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021154](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L67) | BR23_TS5_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021155](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L68) | BR23_TS5_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021157](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L70) | BR23_TS5_TC7 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved |
| [TC-021158](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L71) | BR23_TS5_TC8 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-021159](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L72) | BR23_TS5_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021160](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L73) | BR23_TS5_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021161](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L74) | BR23_TS5_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-021162](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L75) | BR23_TS5_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-021163](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L76) | BR23_TS5_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-021164](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L77) | BR23_TS5_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021168](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L80) | BR23_TS6_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021169](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L81) | BR23_TS6_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021170](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L82) | BR23_TS6_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021171](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L83) | BR23_TS6_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021173](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L85) | BR23_TS6_TC7 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved |
| [TC-021174](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L86) | BR23_TS6_TC8 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-021175](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L87) | BR23_TS6_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021176](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L88) | BR23_TS6_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021177](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L89) | BR23_TS6_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-021178](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L90) | BR23_TS6_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-021179](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L91) | BR23_TS6_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-021180](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L92) | BR23_TS6_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021184](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L95) | BR23_TS7_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021185](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L96) | BR23_TS7_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021186](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L97) | BR23_TS7_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021187](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L98) | BR23_TS7_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021189](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L100) | BR23_TS7_TC7 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-021190](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L101) | BR23_TS7_TC8 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-021191](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L102) | BR23_TS7_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021192](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L103) | BR23_TS7_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021193](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L104) | BR23_TS7_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-021194](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L105) | BR23_TS7_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-021195](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L106) | BR23_TS7_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-021196](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L107) | BR23_TS7_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021376](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L271) | BR23_TS13_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021377](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L272) | BR23_TS13_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021382](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L276) | BR23_TS13_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved |
| [TC-021384](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L278) | BR23_TS13_TC17 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021385](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L279) | BR23_TS13_TC18 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021388](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L282) | BR23_TS13_TC21 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021389](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L283) | BR23_TS13_TC22 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-021409](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L299) | BR23_TS14_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021410](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L300) | BR23_TS14_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021415](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L304) | BR23_TS14_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved |
| [TC-021417](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L306) | BR23_TS14_TC17 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021418](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L307) | BR23_TS14_TC18 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021421](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L310) | BR23_TS14_TC21 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021422](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L311) | BR23_TS14_TC22 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-021442](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L327) | BR23_TS15_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021443](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L328) | BR23_TS15_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021447](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L332) | BR23_TS15_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-021449](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L334) | BR23_TS15_TC17 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021450](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L335) | BR23_TS15_TC18 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021453](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L338) | BR23_TS15_TC21 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021454](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L339) | BR23_TS15_TC22 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-021672](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L503) | BR23_TS240_TC2 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021674](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L505) | BR23_TS241_TC2 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |

</details>

<a id="p2"></a>

### 2. Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / TABLE_030_MISSING · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 2](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-021709** (BR23_TS61_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined ([test case line 533](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L533)) |
| **Test data** | **step 1: [TD-TC-021709.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021709.json)** |
| **Where is the issue** | step 1, [TD-TC-021709.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021709.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031` |
| **Expected** | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| **What is the issue** | This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. |
| **AI review** | **CONFIRMED** (high): Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-021709.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Terminal Identifier omitted') targets another rule, so the missing table is a second violation. |

**The test data lines - actual, then expected** (`TD-TC-021709.json`):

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

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 32 · **Priority:** High · **Defect id:** D-01 / TOTALS_FLOW_MISMATCH · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 3](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d3)

**In simple words:** The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-021097** (BR23_TS1_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-021097.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021097.step1.purchase.json) · step 2: [TD-TC-021097.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021097.step2.reversal.json) · **step 3: [TD-TC-021097.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021097.step3.totals.json)** |
| **Where is the issue** | step 3, [TD-TC-021097.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021097.step3.totals.json#L5) → Totals Data Segment (Segment 105) |
| **Actual** | `count 00001, amount 00000000, grand total 00000000` |
| **Expected** | Leave out the CC bucket and send Grand Total 00000000 |
| **What is the issue** | Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. |
| **AI review** | **CONFIRMED** (high): Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, grand total 00000000. Declaring the totals awaited does not remove an arithmetic content violation. |

**The test data lines - actual, then expected** (`TD-TC-021097.step3.totals.json`):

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
| [TC-021098](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L15) | BR23_TS1_TC16 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021114](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L30) | BR23_TS2_TC16 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021115](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L31) | BR23_TS2_TC17 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021132](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L47) | BR23_TS3_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021133](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L48) | BR23_TS3_TC16 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021148](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L62) | BR23_TS4_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021149](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L63) | BR23_TS4_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021164](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L77) | BR23_TS5_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021165](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L78) | BR23_TS5_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021180](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L92) | BR23_TS6_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021181](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L93) | BR23_TS6_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021196](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L107) | BR23_TS7_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021197](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L108) | BR23_TS7_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021212](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L122) | BR23_TS8_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021213](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L123) | BR23_TS8_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021243](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L152) | BR23_TS9_TC30 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021244](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L153) | BR23_TS9_TC31 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021283](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L191) | BR23_TS10_TC30 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021284](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L192) | BR23_TS10_TC31 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021319](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L223) | BR23_TS11_TC25 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021320](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L224) | BR23_TS11_TC26 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021357](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L256) | BR23_TS12_TC23 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021358](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L257) | BR23_TS12_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021390](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L284) | BR23_TS13_TC23 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021391](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L285) | BR23_TS13_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021423](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L312) | BR23_TS14_TC23 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021424](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L313) | BR23_TS14_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021455](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L340) | BR23_TS15_TC23 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021456](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L341) | BR23_TS15_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021489](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L368) | BR23_TS16_TC23 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021490](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L369) | BR23_TS16_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p4"></a>

### 4. Positive boundary test: the value is not at the documented limit or is not a valid value

**Result:** ❌ Defect - fix needed - AI review: CONFIRMED (high confidence) · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-15 / X_BOUNDARY_NOT_AT_LIMIT · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 7](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d7)

**In simple words:** A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.

| Example | |
|---|---|
| **Test case** | **TC-021719** (BR23_TS2_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved ([test case line 542](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L542)) |
| **Test data** | **step 1: [TD-TC-021719.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021719.json)** |
| **Where is the issue** | step 1, [TD-TC-021719.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021719.json#L14) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105 |
| **Actual** | `5562302134716280` |
| **Expected** | A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved. |
| **What is the issue** | Note: test_data_meta/TD-TC-021719.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5562302134716280' has 16, so the boundary is not tested. |
| **AI review** | **CONFIRMED** (high): Worklist main E4: Opened TD-TC-021719.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. |

**The test data lines - actual, then expected** (`TD-TC-021719.json`):

```jsonc
// line 14 - actual
"AccountNumber": "5562302134716280",
// expected
"AccountNumber": "5562302134716280",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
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
| **Test case** | **TC-021097** (BR23_TS1_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved ([test case line 14](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L14)) |
| **Test data** | step 1: [TD-TC-021097.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021097.step1.purchase.json) · step 2: [TD-TC-021097.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021097.step2.reversal.json) · step 3: [TD-TC-021097.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021097.step3.totals.json) |
| **Where is the issue** | Step 3 Segment 105 -> CardLabel |
| **Actual** | 'CC  ' |
| **Expected** | 'SV2 ' for the NetSpend Stored Value transactions of this flow |
| **What is the issue** | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-021097.step1.purchase.json, TD-TC-021097.step2.reversal.json, TD-TC-021097.step3.totals.json. The financial steps are NetSpend Stored Value transactions (Prompt Code card type 078), but the totals request (line 20) puts them in the 'CC' category; Section 9.2 lists the 'SV2' category for them. The validator checks the arithmetic of the bucket only, not its label. |
| **AI review** | **NEW_DEFECT** (high) - recorded by copilot |

**Check it by hand:**

- **ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365)
- **ATL105 2026-3, PDF p.69** [AI review]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=69)
- **Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](../../ATL105_Reference_Compendium.pdf#page=60)

The other test cases with this defect are named in 'What is the issue'.

<a id="p6"></a>

### 6. Prompt Code is not valid (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 124 · **Priority:** High · **Defect id:** D-09 / FIELD_78 · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 2](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-021086** (BR23_TS1_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 3](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L3)) |
| **Test data** | **step 1: [TD-TC-021086.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021086.step1.purchase.json)** · **step 2: [TD-TC-021086.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021086.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-021086.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021086.step1.purchase.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0078` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| **What is the issue** | '0078' has Card Type '078', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-021086.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-021085 and rejected it (high confidence): Worklist main C2: Opened TD-TC-021085.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a NetSpend Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 123 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-021087](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L4) | BR23_TS1_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021088](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L5) | BR23_TS1_TC6 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021092](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L9) | BR23_TS1_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021093](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L10) | BR23_TS1_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021102](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L18) | BR23_TS2_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021103](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L19) | BR23_TS2_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021104](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L20) | BR23_TS2_TC6 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021105](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L21) | BR23_TS2_TC7 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021109](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L25) | BR23_TS2_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021110](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L26) | BR23_TS2_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021120](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L35) | BR23_TS3_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021121](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L36) | BR23_TS3_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021122](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L37) | BR23_TS3_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021123](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L38) | BR23_TS3_TC6 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021127](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L42) | BR23_TS3_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021128](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L43) | BR23_TS3_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021136](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L50) | BR23_TS4_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021137](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L51) | BR23_TS4_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021138](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L52) | BR23_TS4_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021139](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L53) | BR23_TS4_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021143](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L57) | BR23_TS4_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021144](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L58) | BR23_TS4_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021152](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L65) | BR23_TS5_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021153](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L66) | BR23_TS5_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021154](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L67) | BR23_TS5_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021155](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L68) | BR23_TS5_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021159](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L72) | BR23_TS5_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021160](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L73) | BR23_TS5_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021168](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L80) | BR23_TS6_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021169](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L81) | BR23_TS6_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021170](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L82) | BR23_TS6_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021171](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L83) | BR23_TS6_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021175](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L87) | BR23_TS6_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021176](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L88) | BR23_TS6_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021184](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L95) | BR23_TS7_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021185](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L96) | BR23_TS7_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021186](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L97) | BR23_TS7_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021187](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L98) | BR23_TS7_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021191](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L102) | BR23_TS7_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021192](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L103) | BR23_TS7_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021200](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L110) | BR23_TS8_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021201](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L111) | BR23_TS8_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021202](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L112) | BR23_TS8_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021203](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L113) | BR23_TS8_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021207](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L117) | BR23_TS8_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021208](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L118) | BR23_TS8_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021227](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L136) | BR23_TS9_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021228](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L137) | BR23_TS9_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021229](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L138) | BR23_TS9_TC16 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-021230](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L139) | BR23_TS9_TC17 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021241](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L150) | BR23_TS9_TC28 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021249](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L158) | BR23_TS9_TC36 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-021266](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L174) | BR23_TS10_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021267](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L175) | BR23_TS10_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021268](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L176) | BR23_TS10_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-021269](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L177) | BR23_TS10_TC16 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021281](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L189) | BR23_TS10_TC28 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021287](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L195) | BR23_TS10_TC34 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-021305](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L210) | BR23_TS11_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021306](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L211) | BR23_TS11_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021307](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L212) | BR23_TS11_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-021308](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L213) | BR23_TS11_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021317](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L221) | BR23_TS11_TC23 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021322](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L226) | BR23_TS11_TC28 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-021329](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L231) | BR23_TS11_TC33 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm) |
| [TC-021330](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L232) | BR23_TS11_TC34 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) |
| [TC-021343](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L243) | BR23_TS12_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021344](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L244) | BR23_TS12_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021345](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L245) | BR23_TS12_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-021346](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L246) | BR23_TS12_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021355](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L254) | BR23_TS12_TC21 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021360](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L259) | BR23_TS12_TC26 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-021376](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L271) | BR23_TS13_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021377](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L272) | BR23_TS13_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021378](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L273) | BR23_TS13_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-021379](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L274) | BR23_TS13_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021388](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L282) | BR23_TS13_TC21 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021393](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L287) | BR23_TS13_TC26 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-021409](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L299) | BR23_TS14_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021410](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L300) | BR23_TS14_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021411](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L301) | BR23_TS14_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-021412](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L302) | BR23_TS14_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021421](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L310) | BR23_TS14_TC21 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021426](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L315) | BR23_TS14_TC26 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-021442](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L327) | BR23_TS15_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021443](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L328) | BR23_TS15_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021444](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L329) | BR23_TS15_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-021445](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L330) | BR23_TS15_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021453](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L338) | BR23_TS15_TC21 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021457](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L342) | BR23_TS15_TC25 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-021475](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L355) | BR23_TS16_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021476](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L356) | BR23_TS16_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021477](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L357) | BR23_TS16_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-021478](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L358) | BR23_TS16_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021487](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L366) | BR23_TS16_TC21 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021492](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L371) | BR23_TS16_TC26 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-021552](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L412) | BR23_TS33_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Activate sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-021553](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L413) | BR23_TS33_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Activate sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-021572](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L426) | BR23_TS39_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-021573](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L427) | BR23_TS39_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-021592](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L440) | BR23_TS45_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-021593](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L441) | BR23_TS45_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-021612](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L454) | BR23_TS51_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-021613](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L455) | BR23_TS51_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-021632](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L468) | BR23_TS57_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) |
| [TC-021633](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L469) | BR23_TS57_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) |
| [TC-021664](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L495) | BR23_TS236_TC2 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021666](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L497) | BR23_TS237_TC3 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021668](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L499) | BR23_TS238_TC2 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021670](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L501) | BR23_TS239_TC2 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021672](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L503) | BR23_TS240_TC2 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021674](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L505) | BR23_TS241_TC2 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021676](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L507) | BR23_TS242_TC2 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021707](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L531) | BR23_TS56_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card Required field Sequence Number omitted → declined |
| [TC-021708](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L532) | BR23_TS26_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-021709](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L533) | BR23_TS61_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |
| [TC-021710](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L534) | BR23_TS18_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-021711](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L535) | BR23_TS9_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-021712](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L536) | BR23_TS17_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-021714](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L537) | BR23_TS244_TC1 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-021715](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L538) | BR23_TS237_TC1 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-021717](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L540) | BR23_TS1_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined |
| [TC-021718](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L541) | BR23_TS26_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |

</details>

<a id="p7"></a>

### 7. The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 12 · **Priority:** High · **Defect id:** D-09 / COF_INDICATORS_MISSING · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 2](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-021185** (BR23_TS7_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) ([test case line 96](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L96)) |
| **Test data** | **step 1: [TD-TC-021185.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021185.step1.purchase.json)** · **step 2: [TD-TC-021185.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021185.step2.reversal.json)** |
| **Where is the issue** | step 1, [TD-TC-021185.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021185.step1.purchase.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-021185.step1.purchase.json`):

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

**Note:** the AI review checked this same validator finding on TC-021184 and rejected it (high confidence): Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-021184.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a NetSpend Stored Value test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 11 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-021186](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L97) | BR23_TS7_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) |
| [TC-021187](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L98) | BR23_TS7_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021191](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L102) | BR23_TS7_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021192](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L103) | BR23_TS7_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) |
| [TC-021442](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L327) | BR23_TS15_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) |
| [TC-021443](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L328) | BR23_TS15_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021444](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L329) | BR23_TS15_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) |
| [TC-021445](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L330) | BR23_TS15_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) |
| [TC-021453](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L338) | BR23_TS15_TC21 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) |
| [TC-021457](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L342) | BR23_TS15_TC25 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined |
| [TC-021709](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L533) | BR23_TS61_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |

</details>

<a id="p8"></a>

### 8. The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** High · **Defect id:** D-09 / CARD_DATA_MISSING · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 2](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d2)

**In simple words:** A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told.

| Example | |
|---|---|
| **Test case** | **TC-021718** (BR23_TS26_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined ([test case line 541](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L541)) |
| **Test data** | **step 1: [TD-TC-021718.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021718.json)** |
| **Where is the issue** | step 1, [TD-TC-021718.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021718.json#L15) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105 |
| **Actual** | `(empty)` |
| **Expected** | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| **What is the issue** | This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. |

**The test data lines - actual, then expected** (`TD-TC-021718.json`):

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

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 415 · **Priority:** High · **Defect id:** D-11 / FIELD_78 · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 6](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-021089** (BR23_TS1_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved ([test case line 6](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L6)) |
| **Test data** | **step 1: [TD-TC-021089.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021089.json)** |
| **Where is the issue** | step 1, [TD-TC-021089.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021089.json#L10) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105 |
| **Actual** | `0078` |
| **Expected** | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| **What is the issue** | '0078' has Card Type '078', not 020 (Credit). |

**The test data lines - actual, then expected** (`TD-TC-021089.json`):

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

**Note:** the AI review checked this same validator finding on TC-021084 and rejected it (high confidence): Worklist main C5: Opened TD-TC-021084.json. The validator expects card type 020 (Credit) on every request, but this is a NetSpend Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positive for this network. Whether this network should use its own brand code instead is reviewed separately. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 414 test cases with the same defect (ids only - click to open)</summary>

TC-021090 (BR23_TS1_TC8), TC-021091 (BR23_TS1_TC9), TC-021094 (BR23_TS1_TC12), TC-021095 (BR23_TS1_TC13), TC-021096 (BR23_TS1_TC14), TC-021097 (BR23_TS1_TC15), TC-021098 (BR23_TS1_TC16), TC-021099 (BR23_TS1_TC17), TC-021101 (BR23_TS2_TC3), TC-021106 (BR23_TS2_TC8), TC-021107 (BR23_TS2_TC9), TC-021108 (BR23_TS2_TC10), TC-021111 (BR23_TS2_TC13), TC-021112 (BR23_TS2_TC14), TC-021113 (BR23_TS2_TC15), TC-021114 (BR23_TS2_TC16), TC-021115 (BR23_TS2_TC17), TC-021116 (BR23_TS2_TC18), TC-021118 (BR23_TS3_TC1), TC-021119 (BR23_TS3_TC2), TC-021124 (BR23_TS3_TC7), TC-021125 (BR23_TS3_TC8), TC-021126 (BR23_TS3_TC9), TC-021129 (BR23_TS3_TC12), TC-021130 (BR23_TS3_TC13), TC-021131 (BR23_TS3_TC14), TC-021132 (BR23_TS3_TC15), TC-021133 (BR23_TS3_TC16), TC-021135 (BR23_TS4_TC1), TC-021140 (BR23_TS4_TC6), TC-021141 (BR23_TS4_TC7), TC-021142 (BR23_TS4_TC8), TC-021145 (BR23_TS4_TC11), TC-021146 (BR23_TS4_TC12), TC-021147 (BR23_TS4_TC13), TC-021148 (BR23_TS4_TC14), TC-021149 (BR23_TS4_TC15), TC-021151 (BR23_TS5_TC1), TC-021156 (BR23_TS5_TC6), TC-021157 (BR23_TS5_TC7), TC-021158 (BR23_TS5_TC8), TC-021161 (BR23_TS5_TC11), TC-021162 (BR23_TS5_TC12), TC-021163 (BR23_TS5_TC13), TC-021164 (BR23_TS5_TC14), TC-021165 (BR23_TS5_TC15), TC-021167 (BR23_TS6_TC1), TC-021172 (BR23_TS6_TC6), TC-021173 (BR23_TS6_TC7), TC-021174 (BR23_TS6_TC8), TC-021177 (BR23_TS6_TC11), TC-021178 (BR23_TS6_TC12), TC-021179 (BR23_TS6_TC13), TC-021180 (BR23_TS6_TC14), TC-021181 (BR23_TS6_TC15), TC-021183 (BR23_TS7_TC1), TC-021188 (BR23_TS7_TC6), TC-021189 (BR23_TS7_TC7), TC-021190 (BR23_TS7_TC8), TC-021193 (BR23_TS7_TC11), TC-021194 (BR23_TS7_TC12), TC-021195 (BR23_TS7_TC13), TC-021196 (BR23_TS7_TC14), TC-021197 (BR23_TS7_TC15), TC-021199 (BR23_TS8_TC1), TC-021204 (BR23_TS8_TC6), TC-021205 (BR23_TS8_TC7), TC-021206 (BR23_TS8_TC8), TC-021209 (BR23_TS8_TC11), TC-021210 (BR23_TS8_TC12), TC-021211 (BR23_TS8_TC13), TC-021212 (BR23_TS8_TC14), TC-021213 (BR23_TS8_TC15), TC-021215 (BR23_TS9_TC2), TC-021216 (BR23_TS9_TC3), TC-021217 (BR23_TS9_TC4), TC-021218 (BR23_TS9_TC5), TC-021219 (BR23_TS9_TC6), TC-021220 (BR23_TS9_TC7), TC-021221 (BR23_TS9_TC8), TC-021222 (BR23_TS9_TC9), TC-021223 (BR23_TS9_TC10), TC-021224 (BR23_TS9_TC11), TC-021225 (BR23_TS9_TC12), TC-021226 (BR23_TS9_TC13), TC-021231 (BR23_TS9_TC18), TC-021232 (BR23_TS9_TC19), TC-021233 (BR23_TS9_TC20), TC-021234 (BR23_TS9_TC21), TC-021235 (BR23_TS9_TC22), TC-021236 (BR23_TS9_TC23), TC-021237 (BR23_TS9_TC24), TC-021238 (BR23_TS9_TC25), TC-021239 (BR23_TS9_TC26), TC-021240 (BR23_TS9_TC27), TC-021242 (BR23_TS9_TC29), TC-021243 (BR23_TS9_TC30), TC-021244 (BR23_TS9_TC31), TC-021245 (BR23_TS9_TC32), TC-021246 (BR23_TS9_TC33), TC-021247 (BR23_TS9_TC34), TC-021248 (BR23_TS9_TC35), TC-021250 (BR23_TS9_TC37), TC-021251 (BR23_TS9_TC38), TC-021253 (BR23_TS9_TC39), TC-021254 (BR23_TS10_TC1), TC-021255 (BR23_TS10_TC2), TC-021256 (BR23_TS10_TC3), TC-021257 (BR23_TS10_TC4), TC-021258 (BR23_TS10_TC5), TC-021259 (BR23_TS10_TC6), TC-021260 (BR23_TS10_TC7), TC-021261 (BR23_TS10_TC8), TC-021262 (BR23_TS10_TC9), TC-021263 (BR23_TS10_TC10), TC-021264 (BR23_TS10_TC11), TC-021265 (BR23_TS10_TC12), TC-021270 (BR23_TS10_TC17), TC-021271 (BR23_TS10_TC18), TC-021272 (BR23_TS10_TC19), TC-021273 (BR23_TS10_TC20), TC-021274 (BR23_TS10_TC21), TC-021275 (BR23_TS10_TC22), TC-021276 (BR23_TS10_TC23), TC-021277 (BR23_TS10_TC24), TC-021278 (BR23_TS10_TC25), TC-021279 (BR23_TS10_TC26), TC-021280 (BR23_TS10_TC27), TC-021282 (BR23_TS10_TC29), TC-021283 (BR23_TS10_TC30), TC-021284 (BR23_TS10_TC31), TC-021285 (BR23_TS10_TC32), TC-021286 (BR23_TS10_TC33), TC-021288 (BR23_TS10_TC35), TC-021289 (BR23_TS10_TC36), TC-021291 (BR23_TS10_TC37), TC-021292 (BR23_TS11_TC1), TC-021293 (BR23_TS11_TC2), TC-021294 (BR23_TS11_TC3), TC-021296 (BR23_TS11_TC4), TC-021297 (BR23_TS11_TC5), TC-021298 (BR23_TS11_TC6), TC-021299 (BR23_TS11_TC7), TC-021301 (BR23_TS11_TC8), TC-021302 (BR23_TS11_TC9), TC-021303 (BR23_TS11_TC10), TC-021304 (BR23_TS11_TC11), TC-021309 (BR23_TS11_TC16), TC-021311 (BR23_TS11_TC17), TC-021312 (BR23_TS11_TC18), TC-021313 (BR23_TS11_TC19), TC-021314 (BR23_TS11_TC20), TC-021315 (BR23_TS11_TC21), TC-021316 (BR23_TS11_TC22), TC-021318 (BR23_TS11_TC24), TC-021319 (BR23_TS11_TC25), TC-021320 (BR23_TS11_TC26), TC-021321 (BR23_TS11_TC27), TC-021323 (BR23_TS11_TC29), TC-021324 (BR23_TS11_TC30), TC-021327 (BR23_TS11_TC31), TC-021328 (BR23_TS11_TC32), TC-021331 (BR23_TS11_TC35), TC-021332 (BR23_TS12_TC1), TC-021334 (BR23_TS12_TC2), TC-021335 (BR23_TS12_TC3), TC-021336 (BR23_TS12_TC4), TC-021337 (BR23_TS12_TC5), TC-021339 (BR23_TS12_TC6), TC-021340 (BR23_TS12_TC7), TC-021341 (BR23_TS12_TC8), TC-021342 (BR23_TS12_TC9), TC-021347 (BR23_TS12_TC14), TC-021349 (BR23_TS12_TC15), TC-021350 (BR23_TS12_TC16), TC-021351 (BR23_TS12_TC17), TC-021352 (BR23_TS12_TC18), TC-021353 (BR23_TS12_TC19), TC-021354 (BR23_TS12_TC20), TC-021356 (BR23_TS12_TC22), TC-021357 (BR23_TS12_TC23), TC-021358 (BR23_TS12_TC24), TC-021359 (BR23_TS12_TC25), TC-021361 (BR23_TS12_TC27), TC-021362 (BR23_TS12_TC28), TC-021365 (BR23_TS13_TC1), TC-021367 (BR23_TS13_TC2), TC-021368 (BR23_TS13_TC3), TC-021369 (BR23_TS13_TC4), TC-021370 (BR23_TS13_TC5), TC-021372 (BR23_TS13_TC6), TC-021373 (BR23_TS13_TC7), TC-021374 (BR23_TS13_TC8), TC-021375 (BR23_TS13_TC9), TC-021380 (BR23_TS13_TC14), TC-021382 (BR23_TS13_TC15), TC-021383 (BR23_TS13_TC16), TC-021384 (BR23_TS13_TC17), TC-021385 (BR23_TS13_TC18), TC-021386 (BR23_TS13_TC19), TC-021387 (BR23_TS13_TC20), TC-021389 (BR23_TS13_TC22), TC-021390 (BR23_TS13_TC23), TC-021391 (BR23_TS13_TC24), TC-021392 (BR23_TS13_TC25), TC-021394 (BR23_TS13_TC27), TC-021395 (BR23_TS13_TC28), TC-021398 (BR23_TS14_TC1), TC-021400 (BR23_TS14_TC2), TC-021401 (BR23_TS14_TC3), TC-021402 (BR23_TS14_TC4), TC-021403 (BR23_TS14_TC5), TC-021405 (BR23_TS14_TC6), TC-021406 (BR23_TS14_TC7), TC-021407 (BR23_TS14_TC8), TC-021408 (BR23_TS14_TC9), TC-021413 (BR23_TS14_TC14), TC-021415 (BR23_TS14_TC15), TC-021416 (BR23_TS14_TC16), TC-021417 (BR23_TS14_TC17), TC-021418 (BR23_TS14_TC18), TC-021419 (BR23_TS14_TC19), TC-021420 (BR23_TS14_TC20), TC-021422 (BR23_TS14_TC22), TC-021423 (BR23_TS14_TC23), TC-021424 (BR23_TS14_TC24), TC-021425 (BR23_TS14_TC25), TC-021427 (BR23_TS14_TC27), TC-021428 (BR23_TS14_TC28), TC-021431 (BR23_TS15_TC1), TC-021433 (BR23_TS15_TC2), TC-021434 (BR23_TS15_TC3), TC-021435 (BR23_TS15_TC4), TC-021436 (BR23_TS15_TC5), TC-021438 (BR23_TS15_TC6), TC-021439 (BR23_TS15_TC7), TC-021440 (BR23_TS15_TC8), TC-021441 (BR23_TS15_TC9), TC-021446 (BR23_TS15_TC14), TC-021447 (BR23_TS15_TC15), TC-021448 (BR23_TS15_TC16), TC-021449 (BR23_TS15_TC17), TC-021450 (BR23_TS15_TC18), TC-021451 (BR23_TS15_TC19), TC-021452 (BR23_TS15_TC20), TC-021454 (BR23_TS15_TC22), TC-021455 (BR23_TS15_TC23), TC-021456 (BR23_TS15_TC24), TC-021458 (BR23_TS15_TC26), TC-021459 (BR23_TS15_TC27), TC-021463 (BR23_TS15_TC28), TC-021464 (BR23_TS16_TC1), TC-021466 (BR23_TS16_TC2), TC-021467 (BR23_TS16_TC3), TC-021468 (BR23_TS16_TC4), TC-021469 (BR23_TS16_TC5), TC-021471 (BR23_TS16_TC6), TC-021472 (BR23_TS16_TC7), TC-021473 (BR23_TS16_TC8), TC-021474 (BR23_TS16_TC9), TC-021479 (BR23_TS16_TC14), TC-021481 (BR23_TS16_TC15), TC-021482 (BR23_TS16_TC16), TC-021483 (BR23_TS16_TC17), TC-021484 (BR23_TS16_TC18), TC-021485 (BR23_TS16_TC19), TC-021486 (BR23_TS16_TC20), TC-021488 (BR23_TS16_TC22), TC-021489 (BR23_TS16_TC23), TC-021490 (BR23_TS16_TC24), TC-021491 (BR23_TS16_TC25), TC-021493 (BR23_TS16_TC27), TC-021494 (BR23_TS16_TC28), TC-021497 (BR23_TS17_TC2), TC-021498 (BR23_TS17_TC3), TC-021499 (BR23_TS17_TC4), TC-021501 (BR23_TS18_TC2), TC-021502 (BR23_TS18_TC3), TC-021503 (BR23_TS18_TC4), TC-021505 (BR23_TS19_TC1), TC-021506 (BR23_TS19_TC2), TC-021508 (BR23_TS20_TC1), TC-021509 (BR23_TS20_TC2), TC-021511 (BR23_TS21_TC1), TC-021512 (BR23_TS21_TC2), TC-021514 (BR23_TS22_TC1), TC-021515 (BR23_TS22_TC2), TC-021517 (BR23_TS23_TC1), TC-021518 (BR23_TS23_TC2), TC-021520 (BR23_TS24_TC1), TC-021521 (BR23_TS24_TC2), TC-021523 (BR23_TS25_TC1), TC-021524 (BR23_TS25_TC2), TC-021525 (BR23_TS25_TC3), TC-021527 (BR23_TS26_TC3), TC-021528 (BR23_TS26_TC4), TC-021529 (BR23_TS26_TC5), TC-021531 (BR23_TS27_TC1), TC-021532 (BR23_TS27_TC2), TC-021534 (BR23_TS28_TC1), TC-021535 (BR23_TS28_TC2), TC-021537 (BR23_TS29_TC1), TC-021538 (BR23_TS29_TC2), TC-021540 (BR23_TS30_TC1), TC-021541 (BR23_TS30_TC2), TC-021543 (BR23_TS31_TC1), TC-021544 (BR23_TS31_TC2), TC-021546 (BR23_TS32_TC1), TC-021547 (BR23_TS32_TC2), TC-021549 (BR23_TS33_TC1), TC-021550 (BR23_TS33_TC2), TC-021554 (BR23_TS34_TC1), TC-021555 (BR23_TS34_TC2), TC-021557 (BR23_TS35_TC1), TC-021558 (BR23_TS35_TC2), TC-021560 (BR23_TS36_TC1), TC-021561 (BR23_TS36_TC2), TC-021563 (BR23_TS37_TC1), TC-021564 (BR23_TS37_TC2), TC-021566 (BR23_TS38_TC1), TC-021567 (BR23_TS38_TC2), TC-021569 (BR23_TS39_TC1), TC-021570 (BR23_TS39_TC2), TC-021574 (BR23_TS40_TC1), TC-021575 (BR23_TS40_TC2), TC-021577 (BR23_TS41_TC1), TC-021578 (BR23_TS41_TC2), TC-021580 (BR23_TS42_TC1), TC-021581 (BR23_TS42_TC2), TC-021583 (BR23_TS43_TC1), TC-021584 (BR23_TS43_TC2), TC-021586 (BR23_TS44_TC1), TC-021587 (BR23_TS44_TC2), TC-021589 (BR23_TS45_TC1), TC-021590 (BR23_TS45_TC2), TC-021594 (BR23_TS46_TC1), TC-021595 (BR23_TS46_TC2), TC-021597 (BR23_TS47_TC1), TC-021598 (BR23_TS47_TC2), TC-021600 (BR23_TS48_TC1), TC-021601 (BR23_TS48_TC2), TC-021603 (BR23_TS49_TC1), TC-021604 (BR23_TS49_TC2), TC-021606 (BR23_TS50_TC1), TC-021607 (BR23_TS50_TC2), TC-021609 (BR23_TS51_TC1), TC-021610 (BR23_TS51_TC2), TC-021614 (BR23_TS52_TC1), TC-021615 (BR23_TS52_TC2), TC-021617 (BR23_TS53_TC1), TC-021618 (BR23_TS53_TC2), TC-021620 (BR23_TS54_TC1), TC-021621 (BR23_TS54_TC2), TC-021623 (BR23_TS55_TC1), TC-021624 (BR23_TS55_TC2), TC-021626 (BR23_TS56_TC2), TC-021627 (BR23_TS56_TC3), TC-021629 (BR23_TS57_TC1), TC-021630 (BR23_TS57_TC2), TC-021634 (BR23_TS58_TC1), TC-021635 (BR23_TS58_TC2), TC-021637 (BR23_TS59_TC1), TC-021638 (BR23_TS59_TC2), TC-021640 (BR23_TS60_TC1), TC-021641 (BR23_TS60_TC2), TC-021643 (BR23_TS61_TC2), TC-021644 (BR23_TS61_TC3), TC-021646 (BR23_TS62_TC1), TC-021647 (BR23_TS62_TC2), TC-021649 (BR23_TS63_TC1), TC-021650 (BR23_TS64_TC1), TC-021651 (BR23_TS65_TC1), TC-021652 (BR23_TS66_TC1), TC-021653 (BR23_TS67_TC1), TC-021654 (BR23_TS68_TC1), TC-021655 (BR23_TS69_TC1), TC-021656 (BR23_TS70_TC1), TC-021657 (BR23_TS71_TC1), TC-021658 (BR23_TS72_TC1), TC-021659 (BR23_TS73_TC1), TC-021660 (BR23_TS74_TC1), TC-021661 (BR23_TS75_TC1), TC-021662 (BR23_TS76_TC1), TC-021663 (BR23_TS236_TC1), TC-021665 (BR23_TS237_TC2), TC-021667 (BR23_TS238_TC1), TC-021669 (BR23_TS239_TC1), TC-021671 (BR23_TS240_TC1), TC-021673 (BR23_TS241_TC1), TC-021675 (BR23_TS242_TC1), TC-021677 (BR23_TS243_TC1), TC-021678 (BR23_TS243_TC2), TC-021680 (BR23_TS244_TC2), TC-021681 (BR23_TS244_TC3), TC-021683 (BR23_TS245_TC1), TC-021685 (BR23_TS246_TC1), TC-021687 (BR23_TS247_TC1), TC-021689 (BR23_TS248_TC1), TC-021691 (BR23_TS249_TC1), TC-021693 (BR23_TS250_TC1), TC-021694 (BR23_TS251_TC1), TC-021695 (BR23_TS252_TC1), TC-021696 (BR23_TS253_TC1), TC-021697 (BR23_TS254_TC1), TC-021698 (BR23_TS255_TC1), TC-021699 (BR23_TS256_TC1), TC-021700 (BR23_TS257_TC1), TC-021701 (BR23_TS258_TC1), TC-021702 (BR23_TS259_TC1), TC-021703 (BR23_TS260_TC1), TC-021704 (BR23_TS261_TC1), TC-021705 (BR23_TS262_TC1), TC-021706 (BR23_TS263_TC1), TC-021719 (BR23_TS2_TC1)

</details>

<a id="p10"></a>

### 10. The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 44 · **Priority:** High · **Defect id:** D-11 / COF_INDICATORS_MISSING · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 6](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-021188** (BR23_TS7_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved ([test case line 99](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L99)) |
| **Test data** | **step 1: [TD-TC-021188.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021188.json)** |
| **Where is the issue** | step 1, [TD-TC-021188.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021188.json#L27) → Variable Information Data Segment (Segment 111) |
| **Actual** | `tables sent: 005, 031, 030, 032, 049, 082` |
| **Expected** | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| **What is the issue** | Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). |

**The test data lines - actual, then expected** (`TD-TC-021188.json`):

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

**Note:** the AI review checked this same validator finding on TC-021183 and rejected it (high confidence): Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-021183.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/CIT category, which ATL105 describes for the MasterCard card type only; this is a NetSpend Stored Value test. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 43 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-021189](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L100) | BR23_TS7_TC7 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved |
| [TC-021190](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L101) | BR23_TS7_TC8 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] |
| [TC-021193](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L104) | BR23_TS7_TC11 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved |
| [TC-021194](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L105) | BR23_TS7_TC12 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] |
| [TC-021195](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L106) | BR23_TS7_TC13 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved |
| [TC-021196](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L107) | BR23_TS7_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved |
| [TC-021197](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L108) | BR23_TS7_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021431](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L318) | BR23_TS15_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-021433](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L319) | BR23_TS15_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with Currency Code Information → approved |
| [TC-021434](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L320) | BR23_TS15_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with Market-Specific Data Indicator Information → approved |
| [TC-021435](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L321) | BR23_TS15_TC4 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with User Data Information → approved |
| [TC-021436](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L322) | BR23_TS15_TC5 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with Card Acceptor Terminal Identifier Information → approved |
| [TC-021438](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L323) | BR23_TS15_TC6 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with Country Subdivision → approved |
| [TC-021439](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L324) | BR23_TS15_TC7 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with Cardholder Language → approved |
| [TC-021440](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L325) | BR23_TS15_TC8 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with Experience Provider Value → approved |
| [TC-021441](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L326) | BR23_TS15_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with Real Time Account Updater Request Data → approved |
| [TC-021446](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L331) | BR23_TS15_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with avs = true → approved |
| [TC-021447](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L332) | BR23_TS15_TC15 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved |
| [TC-021448](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L333) | BR23_TS15_TC16 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved |
| [TC-021449](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L334) | BR23_TS15_TC17 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021450](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L335) | BR23_TS15_TC18 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved |
| [TC-021451](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L336) | BR23_TS15_TC19 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved |
| [TC-021452](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L337) | BR23_TS15_TC20 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved |
| [TC-021454](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L339) | BR23_TS15_TC22 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved |
| [TC-021455](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L340) | BR23_TS15_TC23 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved |
| [TC-021456](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L341) | BR23_TS15_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021458](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L343) | BR23_TS15_TC26 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only (Real Time Account Updater Response Segment returned) → approved |
| [TC-021459](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L344) | BR23_TS15_TC27 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only (Transaction Attributes Segment returned) → approved [about 'If Frequency of MIT is provided in initial'] |
| [TC-021463](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L345) | BR23_TS15_TC28 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with CVV Information (match), result returned → approved |
| [TC-021517](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L388) | BR23_TS23_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Merchandise Return → approved |
| [TC-021518](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L389) | BR23_TS23_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved |
| [TC-021543](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L406) | BR23_TS31_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Balance Inquiry → approved |
| [TC-021544](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L407) | BR23_TS31_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals include it) → approved |
| [TC-021563](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L420) | BR23_TS37_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Activate → approved |
| [TC-021564](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L421) | BR23_TS37_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Activate, then Totals Request (totals include it) → approved |
| [TC-021583](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L434) | BR23_TS43_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Deactivate → approved |
| [TC-021584](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L435) | BR23_TS43_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Deactivate, then Totals Request (totals include it) → approved |
| [TC-021603](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L448) | BR23_TS49_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Balance Merge → approved |
| [TC-021604](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L449) | BR23_TS49_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Balance Merge, then Totals Request (totals include it) → approved |
| [TC-021623](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L462) | BR23_TS55_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Replace Card → approved |
| [TC-021624](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L463) | BR23_TS55_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Replace Card, then Totals Request (totals include it) → approved |
| [TC-021643](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L476) | BR23_TS61_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Recharge Card → approved |
| [TC-021644](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L477) | BR23_TS61_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Recharge Card, then Totals Request (totals include it) → approved |

</details>

<a id="p11"></a>

### 11. Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 7 · **Priority:** High · **Defect id:** D-11 / FIELD_105_13 · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 6](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d6)

**In simple words:** A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.

| Example | |
|---|---|
| **Test case** | **TC-021284** (BR23_TS10_TC31) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved ([test case line 192](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L192)) |
| **Test data** | step 1: [TD-TC-021284.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021284.step1.auth-only.json) · **step 2: [TD-TC-021284.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021284.step2.totals.json)** |
| **Where is the issue** | step 2, [TD-TC-021284.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021284.step2.totals.json#L20) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105 |
| **Actual** | `AO  ` |
| **Expected** | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| **What is the issue** | 'AO  ' is not the CC bucket of a MasterCard Credit card. |

**The test data lines - actual, then expected** (`TD-TC-021284.step2.totals.json`):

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

**Note:** the AI review checked this same validator finding on TC-021244 and rejected it (high confidence): Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-021244.step1.auth-only.json, TD-TC-021244.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The validator expects the CC bucket of a MasterCard Credit card on every totals request, which does not apply here. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 6 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-021320](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L224) | BR23_TS11_TC26 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021358](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L257) | BR23_TS12_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021391](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L285) | BR23_TS13_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021424](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L313) | BR23_TS14_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021456](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L341) | BR23_TS15_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved |
| [TC-021490](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L369) | BR23_TS16_TC24 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved |

</details>

<a id="p12"></a>

### 12. Expected Response Code not stated for a step, or several codes accepted

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 208 · **Priority:** Medium · **Defect id:** C-04 / EXPECTED_RESPONSE_OPEN · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 12](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d12)

**In simple words:** The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several different codes, so the test cannot fail for the right reason.

| Example | |
|---|---|
| **Test case** | **TC-021090** (BR23_TS1_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved ([test case line 7](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L7)) |
| **Test data** | step 1: [TD-TC-021090.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021090.step1.purchase.json) · step 2: [TD-TC-021090.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021090.step2.reversal.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 7](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L7)) → `expected_response.response_code (step 2)` |
| **Actual** | `expected_response.response_code (step 2)` = `null` |
| **Expected** | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| **What is the issue** | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)
- **ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397)

**Note:** the AI review checked this same validator finding on TC-021097 and could not decide it from ATL105 (BUYPASS / SME to confirm) (medium confidence): Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-021097.step1.purchase.json, TD-TC-021097.step2.reversal.json, TD-TC-021097.step3.totals.json. The test cases of this defect were not reviewed one by one - check whether that reason applies to each of them.

<details><summary>The other 207 test cases with the same defect (ids only - click to open)</summary>

TC-021091 (BR23_TS1_TC9), TC-021092 (BR23_TS1_TC10), TC-021094 (BR23_TS1_TC12), TC-021095 (BR23_TS1_TC13), TC-021096 (BR23_TS1_TC14), TC-021107 (BR23_TS2_TC9), TC-021108 (BR23_TS2_TC10), TC-021109 (BR23_TS2_TC11), TC-021111 (BR23_TS2_TC13), TC-021112 (BR23_TS2_TC14), TC-021113 (BR23_TS2_TC15), TC-021114 (BR23_TS2_TC16), TC-021118 (BR23_TS3_TC1), TC-021125 (BR23_TS3_TC8), TC-021126 (BR23_TS3_TC9), TC-021127 (BR23_TS3_TC10), TC-021129 (BR23_TS3_TC12), TC-021130 (BR23_TS3_TC13), TC-021131 (BR23_TS3_TC14), TC-021132 (BR23_TS3_TC15), TC-021141 (BR23_TS4_TC7), TC-021142 (BR23_TS4_TC8), TC-021143 (BR23_TS4_TC9), TC-021145 (BR23_TS4_TC11), TC-021146 (BR23_TS4_TC12), TC-021147 (BR23_TS4_TC13), TC-021148 (BR23_TS4_TC14), TC-021157 (BR23_TS5_TC7), TC-021158 (BR23_TS5_TC8), TC-021159 (BR23_TS5_TC9), TC-021161 (BR23_TS5_TC11), TC-021162 (BR23_TS5_TC12), TC-021163 (BR23_TS5_TC13), TC-021164 (BR23_TS5_TC14), TC-021173 (BR23_TS6_TC7), TC-021174 (BR23_TS6_TC8), TC-021175 (BR23_TS6_TC9), TC-021177 (BR23_TS6_TC11), TC-021178 (BR23_TS6_TC12), TC-021179 (BR23_TS6_TC13), TC-021180 (BR23_TS6_TC14), TC-021189 (BR23_TS7_TC7), TC-021190 (BR23_TS7_TC8), TC-021191 (BR23_TS7_TC9), TC-021193 (BR23_TS7_TC11), TC-021194 (BR23_TS7_TC12), TC-021195 (BR23_TS7_TC13), TC-021196 (BR23_TS7_TC14), TC-021205 (BR23_TS8_TC7), TC-021206 (BR23_TS8_TC8), TC-021207 (BR23_TS8_TC9), TC-021209 (BR23_TS8_TC11), TC-021210 (BR23_TS8_TC12), TC-021211 (BR23_TS8_TC13), TC-021212 (BR23_TS8_TC14), TC-021233 (BR23_TS9_TC20), TC-021235 (BR23_TS9_TC22), TC-021236 (BR23_TS9_TC23), TC-021241 (BR23_TS9_TC28), TC-021242 (BR23_TS9_TC29), TC-021273 (BR23_TS10_TC20), TC-021275 (BR23_TS10_TC22), TC-021276 (BR23_TS10_TC23), TC-021281 (BR23_TS10_TC28), TC-021282 (BR23_TS10_TC29), TC-021292 (BR23_TS11_TC1), TC-021311 (BR23_TS11_TC17), TC-021313 (BR23_TS11_TC19), TC-021314 (BR23_TS11_TC20), TC-021317 (BR23_TS11_TC23), TC-021318 (BR23_TS11_TC24), TC-021331 (BR23_TS11_TC35), TC-021349 (BR23_TS12_TC15), TC-021351 (BR23_TS12_TC17), TC-021352 (BR23_TS12_TC18), TC-021355 (BR23_TS12_TC21), TC-021356 (BR23_TS12_TC22), TC-021382 (BR23_TS13_TC15), TC-021384 (BR23_TS13_TC17), TC-021385 (BR23_TS13_TC18), TC-021388 (BR23_TS13_TC21), TC-021389 (BR23_TS13_TC22), TC-021415 (BR23_TS14_TC15), TC-021417 (BR23_TS14_TC17), TC-021418 (BR23_TS14_TC18), TC-021421 (BR23_TS14_TC21), TC-021422 (BR23_TS14_TC22), TC-021447 (BR23_TS15_TC15), TC-021449 (BR23_TS15_TC17), TC-021450 (BR23_TS15_TC18), TC-021453 (BR23_TS15_TC21), TC-021454 (BR23_TS15_TC22), TC-021481 (BR23_TS16_TC15), TC-021483 (BR23_TS16_TC17), TC-021484 (BR23_TS16_TC18), TC-021487 (BR23_TS16_TC21), TC-021488 (BR23_TS16_TC22), TC-021497 (BR23_TS17_TC2), TC-021498 (BR23_TS17_TC3), TC-021499 (BR23_TS17_TC4), TC-021501 (BR23_TS18_TC2), TC-021502 (BR23_TS18_TC3), TC-021503 (BR23_TS18_TC4), TC-021505 (BR23_TS19_TC1), TC-021506 (BR23_TS19_TC2), TC-021508 (BR23_TS20_TC1), TC-021509 (BR23_TS20_TC2), TC-021511 (BR23_TS21_TC1), TC-021512 (BR23_TS21_TC2), TC-021514 (BR23_TS22_TC1), TC-021515 (BR23_TS22_TC2), TC-021517 (BR23_TS23_TC1), TC-021518 (BR23_TS23_TC2), TC-021520 (BR23_TS24_TC1), TC-021521 (BR23_TS24_TC2), TC-021523 (BR23_TS25_TC1), TC-021524 (BR23_TS25_TC2), TC-021525 (BR23_TS25_TC3), TC-021527 (BR23_TS26_TC3), TC-021528 (BR23_TS26_TC4), TC-021529 (BR23_TS26_TC5), TC-021531 (BR23_TS27_TC1), TC-021532 (BR23_TS27_TC2), TC-021534 (BR23_TS28_TC1), TC-021535 (BR23_TS28_TC2), TC-021537 (BR23_TS29_TC1), TC-021538 (BR23_TS29_TC2), TC-021540 (BR23_TS30_TC1), TC-021541 (BR23_TS30_TC2), TC-021543 (BR23_TS31_TC1), TC-021544 (BR23_TS31_TC2), TC-021546 (BR23_TS32_TC1), TC-021547 (BR23_TS32_TC2), TC-021549 (BR23_TS33_TC1), TC-021550 (BR23_TS33_TC2), TC-021554 (BR23_TS34_TC1), TC-021555 (BR23_TS34_TC2), TC-021557 (BR23_TS35_TC1), TC-021558 (BR23_TS35_TC2), TC-021560 (BR23_TS36_TC1), TC-021561 (BR23_TS36_TC2), TC-021563 (BR23_TS37_TC1), TC-021564 (BR23_TS37_TC2), TC-021566 (BR23_TS38_TC1), TC-021567 (BR23_TS38_TC2), TC-021569 (BR23_TS39_TC1), TC-021570 (BR23_TS39_TC2), TC-021574 (BR23_TS40_TC1), TC-021575 (BR23_TS40_TC2), TC-021577 (BR23_TS41_TC1), TC-021578 (BR23_TS41_TC2), TC-021580 (BR23_TS42_TC1), TC-021581 (BR23_TS42_TC2), TC-021583 (BR23_TS43_TC1), TC-021584 (BR23_TS43_TC2), TC-021586 (BR23_TS44_TC1), TC-021587 (BR23_TS44_TC2), TC-021589 (BR23_TS45_TC1), TC-021590 (BR23_TS45_TC2), TC-021594 (BR23_TS46_TC1), TC-021595 (BR23_TS46_TC2), TC-021597 (BR23_TS47_TC1), TC-021598 (BR23_TS47_TC2), TC-021600 (BR23_TS48_TC1), TC-021601 (BR23_TS48_TC2), TC-021603 (BR23_TS49_TC1), TC-021604 (BR23_TS49_TC2), TC-021606 (BR23_TS50_TC1), TC-021607 (BR23_TS50_TC2), TC-021609 (BR23_TS51_TC1), TC-021610 (BR23_TS51_TC2), TC-021614 (BR23_TS52_TC1), TC-021615 (BR23_TS52_TC2), TC-021617 (BR23_TS53_TC1), TC-021618 (BR23_TS53_TC2), TC-021620 (BR23_TS54_TC1), TC-021621 (BR23_TS54_TC2), TC-021623 (BR23_TS55_TC1), TC-021624 (BR23_TS55_TC2), TC-021626 (BR23_TS56_TC2), TC-021627 (BR23_TS56_TC3), TC-021629 (BR23_TS57_TC1), TC-021630 (BR23_TS57_TC2), TC-021634 (BR23_TS58_TC1), TC-021635 (BR23_TS58_TC2), TC-021637 (BR23_TS59_TC1), TC-021638 (BR23_TS59_TC2), TC-021640 (BR23_TS60_TC1), TC-021641 (BR23_TS60_TC2), TC-021643 (BR23_TS61_TC2), TC-021644 (BR23_TS61_TC3), TC-021646 (BR23_TS62_TC1), TC-021647 (BR23_TS62_TC2), TC-021664 (BR23_TS236_TC2), TC-021666 (BR23_TS237_TC3), TC-021668 (BR23_TS238_TC2), TC-021670 (BR23_TS239_TC2), TC-021672 (BR23_TS240_TC2), TC-021674 (BR23_TS241_TC2), TC-021676 (BR23_TS242_TC2), TC-021693 (BR23_TS250_TC1), TC-021694 (BR23_TS251_TC1), TC-021695 (BR23_TS252_TC1), TC-021696 (BR23_TS253_TC1), TC-021697 (BR23_TS254_TC1), TC-021698 (BR23_TS255_TC1), TC-021699 (BR23_TS256_TC1)

</details>

<a id="p13"></a>

### 13. The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 36 · **Priority:** Low · **Defect id:** Q-03 / QUOTE_PARAPHRASED · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 17](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d17)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-021216** (BR23_TS9_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved ([test case line 125](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L125)) |
| **Test data** | step 1: [TD-TC-021216.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021216.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 125](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L125)) → `spec_basis[1]` |
| **Actual** | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` |
| **Expected** | Quote the text exactly as it appears on the page. |
| **What is the issue** | The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. |

**Check it by hand:**

- No ATL105 sentence is attached to this finding - read the reason above.

<details><summary>The other 35 test cases with the same defect (names only - click to open)</summary>

| Test case | Scenario | Test name |
|---|---|---|
| [TC-021222](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L131) | BR23_TS9_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Final Amount Indicator → approved |
| [TC-021223](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L132) | BR23_TS9_TC10 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Country Subdivision → approved |
| [TC-021231](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L140) | BR23_TS9_TC18 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved |
| [TC-021255](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L163) | BR23_TS10_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Point-of-Service Entry Mode Information → approved |
| [TC-021261](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L169) | BR23_TS10_TC8 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Final Amount Indicator → approved |
| [TC-021262](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L170) | BR23_TS10_TC9 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with Country Subdivision → approved |
| [TC-021270](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L178) | BR23_TS10_TC17 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved |
| [TC-021294](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L201) | BR23_TS11_TC3 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved |
| [TC-021301](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L206) | BR23_TS11_TC8 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-021309](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L214) | BR23_TS11_TC16 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-021332](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L234) | BR23_TS12_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved |
| [TC-021339](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L239) | BR23_TS12_TC6 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Country Subdivision → approved |
| [TC-021347](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L247) | BR23_TS12_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved |
| [TC-021365](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L262) | BR23_TS13_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved |
| [TC-021372](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L267) | BR23_TS13_TC6 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Country Subdivision → approved |
| [TC-021380](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L275) | BR23_TS13_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved |
| [TC-021398](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L290) | BR23_TS14_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only → approved |
| [TC-021405](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L295) | BR23_TS14_TC6 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only with Country Subdivision → approved |
| [TC-021413](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L303) | BR23_TS14_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved |
| [TC-021431](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L318) | BR23_TS15_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only → approved |
| [TC-021438](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L323) | BR23_TS15_TC6 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with Country Subdivision → approved |
| [TC-021446](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L331) | BR23_TS15_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Authorization Only with avs = true → approved |
| [TC-021464](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L346) | BR23_TS16_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved |
| [TC-021471](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L351) | BR23_TS16_TC6 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Country Subdivision → approved |
| [TC-021479](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L359) | BR23_TS16_TC14 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved |
| [TC-021707](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L531) | BR23_TS56_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card Required field Sequence Number omitted → declined |
| [TC-021708](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L532) | BR23_TS26_TC2 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Sequence Number sent empty → declined |
| [TC-021709](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L533) | BR23_TS61_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined |
| [TC-021710](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L534) | BR23_TS18_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier sent empty → declined |
| [TC-021711](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L535) | BR23_TS9_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data Length one byte over its documented maximum length (3) → declined |
| [TC-021712](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L536) | BR23_TS17_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field EMV Chip Data Length omitted → declined |
| [TC-021714](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L537) | BR23_TS244_TC1 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Encrypted PIN Block Data contains a character outside its character type (AN) → declined |
| [TC-021715](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L538) | BR23_TS237_TC1 | BUYPASS ATL105 NetSpend Stored Value SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Encrypted PIN Block Data one byte over its documented maximum length (36) → declined |
| [TC-021718](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L541) | BR23_TS26_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined |
| [TC-021719](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L542) | BR23_TS2_TC1 | BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved |

</details>

<a id="p14"></a>

### 14. The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)

**Result:** ❌ Defect - fix needed - found by the validator - not reviewed by the AI · **Test cases with this defect:** 1 · **Priority:** Low · **Defect id:** Q-04 / X_BASIS_PAGE · technical details: [NetSpend_Stored_Value_Defect_Demo_Sheet.md - Defect 17](NetSpend_Stored_Value_Defect_Demo_Sheet.md#d17)

**In simple words:** Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule.

| Example | |
|---|---|
| **Test case** | **TC-021717** (BR23_TS1_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined ([test case line 540](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L540)) |
| **Test data** | step 1: [TD-TC-021717.json](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_data/TD-TC-021717.json) |
| **Where is the issue** | the test case record ([test_cases.jsonl line 540](../../../../../../../Downloads/65_BR_dump_27_11/netspend_stored_value/test_cases/test_cases.jsonl#L540)) → `test_objective` |
| **Actual** | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` |
| **Expected** | Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis. |
| **What is the issue** | Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but 2026-4 PDF p.77 (printed 9-13) does not say so. |

**Check it by hand:**

- **ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203)

Only this test case has this defect.

## About this sheet

- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key `netspend_stored_value:main:20261130-170612-b5bff0` (validated 2026-11-30T17:06, status `finalized`).
- Only defects are listed. Not listed here: 6 points to confirm with BUYPASS / SME (121 test cases), 6 kinds of value awaited from the client or at run time (541 test cases), 7 findings the AI review checked and rejected (7 test cases), 416 validator notes that are not defects (the one rule a negative test breaks on purpose, and information) - they are in [NetSpend_Stored_Value_Defect_Demo_Sheet.md](NetSpend_Stored_Value_Defect_Demo_Sheet.md) ('Defects in this sheet' and 'AI review').
- PDF pages are pages of the ATL105 2026-3 PDF (the page number the PDF viewer shows), located in the knowledge base by searching the exact sentence; a sentence that is only in a later release says so.
- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key netspend_stored_value:main:20261130-170612-b5bff0`
